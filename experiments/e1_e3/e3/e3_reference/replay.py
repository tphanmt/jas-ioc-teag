"""Immutable assessment history and full replay; minimum is never inverted."""
from dataclasses import dataclass
import hashlib
import json
from .authorization import qualify
from .graph import build_graph,canonical
from .fusion import evaluate,kernel
from .validation import validate_case

@dataclass(frozen=True)
class AssessmentRecord:
    assessment_id: str
    payload_json: str
    digest: str

    @classmethod
    def freeze(cls,value):
        text=canonical(value)
        return cls(value['assessment_id'],text,hashlib.sha256(text.encode()).hexdigest())

    def record(self):return {**json.loads(self.payload_json),'record_sha256':self.digest}


def classify_comparison(before_frame,after_frame,before_model,after_model):
    if before_frame!=after_frame:return 'changed_question'
    if before_model!=after_model:return 'changed_model_reanalysis'
    return 'fixed_event_replay'


def replay(case):
    validate_case(case)
    history=[];graphs=[]
    for step in case['steps']:
        q=qualify(case,step);decisions=q['constraints'];g=build_graph(case,step,decisions)
        math=evaluate(case,step,decisions)
        numerical=sorted(cid for cid,d in decisions.items() if d['numerical'])
        active=sorted(cid for cid,d in decisions.items() if d['active'])
        lineage={cid:{'ancestors':g.ancestors(cid),'roots':g.roots(cid),
            'active_roots':sorted({root for r in d['routes'] if r['valid'] for root in g.roots(r['route_id'])}),
            'descendants':g.descendants(cid)} for cid,d in decisions.items()}
        source_mapping=[{'source_id':s['id'],'root_ids':sorted({e['r_k'] for e in case['evidence'] if e['d_k']==s['id']})} for s in case['sources']]
        old=history[-1].record() if history else None
        affected=sorted({x for node in step['changed_upstream'] for graph in ([graphs[-1],g] if graphs else [g]) for x in graph.descendants(node)})
        increased=[]
        if old and old['mathematics']['raw'] is not None and math['raw'] is not None:
            increased=[i for i,(a,b) in enumerate(zip(old['mathematics']['raw'],math['raw'])) if b>a]
        revision={'previous_assessment_id':None if old is None else old['assessment_id'],
            'kind':step['comparison_kind'],'reason':step['reason'],'changed_upstream':step['changed_upstream'],
            'potentially_affected_descendants':affected,
            'removed_numerical_constraints':[] if old is None else sorted(set(old['numerical_constraint_ids'])-set(numerical)),
            'retained_numerical_constraints':[] if old is None else sorted(set(old['numerical_constraint_ids'])&set(numerical)),
            'new_numerical_constraints':numerical if old is None else sorted(set(numerical)-set(old['numerical_constraint_ids'])),
            'increased_raw_state_ids':increased,'recomputation':'full_replay_from_vacuous_initial_field',
            'frame_comparison':'initial' if old is None else classify_comparison(old['frame'],case['frame'],old['model_id'],step['model_id'])}
        record={'case_id':case['id'],'assessment_id':step['id'],'frame':case['frame'],
            'cutoff':step['cutoff'],'access_policy':step['access_policy'],'generated_at':step['generated_at'],
            'record_kind':step['record_kind'],'analytical_version':step['analytical_version'],'model_id':step['model_id'],
            'provenance_graph':g.record(),'lineage':lineage,'source_root_mapping':source_mapping,
            'dependencies':case['dependencies'],'eligibility':{k:v for k,v in q.items() if k!='constraints'},
            'constraint_decisions':[decisions[c['id']] for c in case['constraints']],
            'active_constraint_ids':active,'numerical_constraint_ids':numerical,
            'inactive_constraint_ids':sorted(set(decisions)-set(active)),
            'mathematics':math,'revision':revision,
            'source_to_result_explanations':[{'constraint_id':cid,'root_ids':lineage[cid]['active_roots'],
                'authorized_routes':[r['route_id'] for r in decisions[cid]['routes'] if r['valid']],
                'role':'numerical_contraction' if decisions[cid]['numerical'] else 'qualitative_only'} for cid in active]}
        if case['id']=='D8' and math['raw'] is not None:
            from e2_reference.model import DOMAIN
            marginal={var:[max(math['raw'][i] for i,h in enumerate(DOMAIN) if getattr(h,var)==v) for v in (False,True)] for var in ('O_A','C_A')}
            envelope=[min(marginal['O_A'][int(h.O_A)],marginal['C_A'][int(h.C_A)]) for h in DOMAIN]
            record['joint_factor_diagnostic']={'marginals':marginal,'reconstructed_min_envelope':envelope,
                'lost_restriction_state_ids':[i for i,(a,b) in enumerate(zip(math['raw'],envelope)) if b>a]}
        history.append(AssessmentRecord.freeze(record));graphs.append(g)
    return tuple(history)
