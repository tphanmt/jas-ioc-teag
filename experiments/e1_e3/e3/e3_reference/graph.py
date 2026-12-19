"""Typed immutable acyclic provenance with deterministic upstream/downstream queries."""
from dataclasses import dataclass
import json
import hashlib


def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)

@dataclass(frozen=True,order=True)
class Node:
    id: str
    kind: str
    attributes_json: str

    def record(self):return {'id':self.id,'kind':self.kind,'attributes':json.loads(self.attributes_json)}

@dataclass(frozen=True,order=True)
class Edge:
    source: str
    target: str
    relation: str

    def record(self):return {'source':self.source,'target':self.target,'relation':self.relation}

@dataclass(frozen=True)
class ProvenanceGraph:
    version: str
    nodes: tuple
    edges: tuple

    def __post_init__(self):
        ids={n.id for n in self.nodes}
        if len(ids)!=len(self.nodes):raise ValueError('Duplicate graph identity')
        if any(e.source not in ids or e.target not in ids for e in self.edges):raise ValueError('Dangling provenance edge')
        remaining=set(ids)
        while remaining:
            ready={i for i in remaining if not any(e.target==i and e.source in remaining for e in self.edges)}
            if not ready:raise ValueError('Cyclic provenance derivation')
            remaining-=ready

    def _traverse(self,node,reverse=False):
        if node not in {n.id for n in self.nodes}:return []
        found=set();frontier=[node]
        while frontier:
            x=frontier.pop()
            adjacent=[e.source if reverse else e.target for e in self.edges if (e.target if reverse else e.source)==x]
            for item in adjacent:
                if item not in found:found.add(item);frontier.append(item)
        return sorted(found)

    def ancestors(self,node):return self._traverse(node,True)
    def descendants(self,node):return self._traverse(node)
    def roots(self,node):
        roots={n.id for n in self.nodes if n.kind=='observation_root'}
        return sorted(roots.intersection(self.ancestors(node)))
    def record(self):
        value={'analytical_version':self.version,'nodes':[n.record() for n in sorted(self.nodes)],
               'edges':[e.record() for e in sorted(set(self.edges))]}
        value['graph_id']=hashlib.sha256(canonical(value).encode()).hexdigest()
        return value


def build_graph(case,step,decisions):
    nodes={};edges=set()
    def node(i,k,a):
        candidate=Node(i,k,canonical(a))
        if i in nodes and nodes[i]!=candidate:raise ValueError('Conflicting provenance identity '+i)
        nodes[i]=candidate
    def edge(a,b,r):edges.add(Edge(a,b,r))
    for kind,key in [('source_version','sources'),('observation_root','roots'),('analytical_model','models'),
                     ('inference_rule','rules'),('assumption','assumptions'),('scoped_proposition','propositions')]:
        for r in case[key]:
            if key=='models' and r['id'] not in {step['model_id']}|{p['model'] for p in case['products']}:continue
            if key=='rules' and r['id'] not in {step.get('rule_replacements',{}).get(rt['id'],rt['rule']) for c in case['constraints'] for rt in c['routes']}:continue
            node(r['id'],kind,r)
    node('actor:synthetic','attribution',{'actor':'synthetic-actor','status':'stipulated'})
    for s in case['sources']:
        edge('actor:synthetic',s['id'],'attribution')
        for old in s.get('supersedes',[]):edge(old,s['id'],'explicit_source_revision')
    for r in case['evidence']:
        node(r['id_k'],'atomic_evidence',r)
        edge(r['d_k'],r['id_k'],'source_record');edge(r['r_k'],r['id_k'],'observation_origin')
    for p in case['products']:
        node(p['id'],'derived_product',p)
        for e in p['inputs']:edge(e,p['id'],'derivation')
        edge(p['model'],p['id'],'shared_analytical_dependency')
    for d in case['dependencies']:
        node(d['id'],'dependency_assessment',d)
        for root in (d['left'],d['right']):edge(root,d['id'],'dependency_qualification')
    for c in case['constraints']:
        node(c['id'],'constraint',{**c,
            'routes':[{**rt,'rule':step.get('rule_replacements',{}).get(rt['id'],rt['rule'])} for rt in c['routes']],
            'effective_status':decisions[c['id']]['status']})
        for route in c['routes']:
            rid=step.get('rule_replacements',{}).get(route['id'],route['rule'])
            node(route['id'],'transformation_activity',{'rule':rid,'model':step['model_id'],'version':step['analytical_version']})
            product='product:'+route['id'];node(product,'derived_product',{'route':route['id'],'target':c['target']})
            for eid in route['evidence']:edge(eid,route['id'],'transformation_input')
            for pid in route.get('products',[]):edge(pid,route['id'],'shared_product_dependency')
            for aid in c['assumptions']:edge(aid,route['id'],'assumption_dependency')
            for did in c.get('dependencies',[]):edge(did,route['id'],'dependency_authorization')
            edge(rid,route['id'],'inference_rule');edge(step['model_id'],route['id'],'analytical_model')
            edge(route['id'],product,'generation');edge(product,c['target'],'proposition_support')
            # Qualified route-to-constraint edges avoid confusing alternative
            # derivations with a requirement that every source remain valid.
            edge(product,c['id'],'qualified_derivation')
        edge(c['target'],c['id'],'hypothesis_targeting')
    assessment=step['id'];node(assessment,'assessment_output',{'case_id':case['id'],'analytical_version':step['analytical_version']})
    for c in case['constraints']:
        edge(c['id'],assessment,'active_in' if decisions[c['id']]['active'] else 'reviewed_in')
    return ProvenanceGraph(step['analytical_version'],tuple(sorted(nodes.values())),tuple(sorted(edges)))
