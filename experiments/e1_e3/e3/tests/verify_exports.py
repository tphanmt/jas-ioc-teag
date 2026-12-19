"""Independent E3 semantic/numerical audit. No primary experiment imports.

Audits every field of five result JSONs and every row/column of three CSVs.
The manifest/prose/plots and empirical validity of stipulated inputs are outside
this bounded semantic audit. Archive integrity is a separate check.
"""
import csv
import hashlib
import json
import math
import sys
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
from oracle import case_reference,canonical
from reference_checks import protocol_checks,TRIPLES


COLUMNS=('case_id','assessment_id','analytical_version','record_kind','cutoff','access_policy','status','raw_peak',
 'possibility','necessity','width','numerical_constraint_ids','inactive_constraint_ids','withholding_reasons','revision_kind','graph_id')


def projections(cases,rows):
    evidence=[{'case_id':c['id'],'sources':c['sources'],'roots':c['roots'],'atomic_evidence':c['evidence'],'assumptions':c['scientific_assumptions']} for c in cases]
    graphs=[{'case_id':r['case_id'],'assessment_id':r['assessment_id'],**r['provenance_graph']} for r in rows]
    authorization=[{'assessment_id':r['assessment_id'],'decisions':r['constraint_decisions'],'lineage':r['lineage'],
        'dependencies':r['dependencies'],'eligibility':r['eligibility'],'source_to_result_explanations':r['source_to_result_explanations']} for r in rows]
    revisions=[{'assessment_id':r['assessment_id'],**r['revision']} for r in rows]
    summaries=[];routing=[]
    for r in rows:
        m=r['mathematics'];e=m['event'] or {}
        summaries.append({'case_id':r['case_id'],'assessment_id':r['assessment_id'],'analytical_version':r['analytical_version'],
            'record_kind':r['record_kind'],'cutoff':r['cutoff'],'access_policy':r['access_policy'],'status':m['status'],
            'raw_peak':m['raw_peak'],**{k:e.get(k) for k in ('possibility','necessity','width')},
            'numerical_constraint_ids':' | '.join(r['numerical_constraint_ids']),'inactive_constraint_ids':' | '.join(r['inactive_constraint_ids']),
            'withholding_reasons':' | '.join(m['withholding_reasons']),'revision_kind':r['revision']['kind'],'graph_id':r['provenance_graph']['graph_id']})
        for d in r['constraint_decisions']:
            l=r['lineage'][d['constraint_id']]
            routing.append({'case_id':r['case_id'],'assessment_id':r['assessment_id'],'constraint_id':d['constraint_id'],
                'status':d['status'],'numerical':d['numerical'],'target':d['target'],'roots':' | '.join(l['roots']),
                'active_roots':' | '.join(l['active_roots']),'authorization_reason':d['authorization_reason']})
    return {'evidence_manifest.json':evidence,'graphs.json':graphs,'authorization.json':authorization,'revisions.json':revisions,
        'numerical_comparisons.csv':summaries,'historical_eligibility.csv':[r for r in summaries if r['case_id'] in ('R6','R6_RETRO','R7')],
        'constraint_routing.csv':routing}


def verify(directory,quiet=False):
    root=Path(directory);errors=[];maxerror=D(0);numeric=semantic=0;records=[]
    def issue(path,text):errors.append(path+': '+text)
    def compare(a,e,path):
        nonlocal numeric,semantic,maxerror
        if isinstance(e,dict):
            if not isinstance(a,dict):issue(path,'expected object');return
            if set(a)!=set(e):issue(path,'keys differ: missing='+str(sorted(set(e)-set(a)))+' extra='+str(sorted(set(a)-set(e))))
            for k in e:
                if k in a:compare(a[k],e[k],path+'.'+k)
        elif isinstance(e,list):
            if not isinstance(a,list):issue(path,'expected array');return
            if len(a)!=len(e):issue(path,'array length differs')
            for i,(x,y) in enumerate(zip(a,e)):compare(x,y,path+f'[{i}]')
        elif isinstance(e,(F,D,float)):
            numeric+=1
            if type(a) not in (int,float) or not math.isfinite(a):issue(path,'expected finite number');return
            error=abs(D.from_float(float(a))-D.from_float(float(e)));maxerror=max(error,maxerror)
            if error>D('1e-12'):issue(path,'numerical error '+str(error))
            if e>0 and a==0:issue(path,'positive value lost')
        else:
            semantic+=1
            if type(a)!=type(e) or a!=e:issue(path,'semantic value differs')
    def read(name):
        return json.loads((root/name).read_text(),parse_constant=lambda s:(_ for _ in ()).throw(ValueError('Nonfinite JSON '+s)))
    try:
        inputs=read('inputs.json');cases=inputs['cases']
        if len({c['id'] for c in cases})!=len(cases):raise ValueError('Duplicate fixture identity')
        expected_frame={'id':'E1-fixed-frame','definition_version':'E1-1.0.0','actor':'synthetic-actor','spacecraft':'synthetic-spacecraft',
            'target':'synthetic-target','mechanism':'contact-based interference',
            'adverse_effect':'deliberate degradation of target attitude-pointing performance through mechanical contact',
            'absolute_interval_hours':[0,24],'pathways':['A:direct body-interface contact','B:appendage capture/manipulation'],
            'witness_fixture':'K1','event':'I AND ((O_A AND C_A) OR (O_B AND C_B))'}
        compare(inputs['frame'],expected_frame,'inputs.frame')
        for c in cases:
            compare(c['frame'],expected_frame,c['id']+'.frame')
            records.extend(case_reference(json.dumps(c,sort_keys=True)))
        errors.extend(protocol_checks(cases,records))
        for name,triples in TRIPLES.items():
            compare(inputs['protocol_expectations'][name]['event_triples'],
                [None if t is None else list(t) for t in triples],'protocol_expectations.'+name)
        for r in records:
            case_records0=[x for x in records if x['case_id']==r['case_id']]
            index=case_records0.index(r)
            compare(inputs['protocol_expectations'][r['case_id']]['raw_peaks'][index],
                r['mathematics']['raw_peak'],'protocol_peak.'+r['assessment_id'])
        actual=read('assessments.json')
        bodies=[]
        for r in actual:
            body={k:v for k,v in r.items() if k!='record_sha256'}
            if r.get('record_sha256')!=hashlib.sha256(canonical(body).encode()).hexdigest():issue(r.get('assessment_id','record'),'record_sha256 mismatch')
            bodies.append(body)
        compare(bodies,records,'assessments.json')
        projected=projections(cases,records)
        for name,value in projected.items():
            if name.endswith('.json'):compare(read(name),value,name);continue
            with (root/name).open(newline='') as f:
                reader=csv.DictReader(f);observed=list(reader)
                columns=list(value[0])
                if reader.fieldnames!=columns:issue(name,'CSV header differs')
            if len(observed)!=len(value):issue(name,'CSV row count differs')
            for i,(a,e) in enumerate(zip(observed,value)):
                converted={}
                for k,v in e.items():
                    cell=a.get(k)
                    if v is None:converted[k]=None if cell=='' else cell
                    elif isinstance(v,(F,D,float)):
                        try:converted[k]=float(cell)
                        except (TypeError,ValueError):converted[k]=cell
                    elif isinstance(v,bool):converted[k]=(cell=='True') if cell in ('True','False') else cell
                    elif isinstance(v,int):
                        try:converted[k]=int(cell) if str(int(cell))==cell else cell
                        except (TypeError,ValueError):converted[k]=cell
                    else:converted[k]=cell
                compare(converted,e,name+f'[{i}]')
        # Independent exact reference table is produced by this audit, not read back as proof.
        table=[]
        for r in records:
            e=r['mathematics']['event'] or {}
            table.append({'assessment_id':r['assessment_id'],'raw_peak_exact':str(r['mathematics']['raw_peak']),
                **{k+'_exact':str(e[k]) if k in e else '' for k in ('possibility','necessity','width')}})
        with (root/'independent_reference.csv').open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(table[0]));writer.writeheader();writer.writerows(table)
    except Exception as exc:issue('audit','invalid/missing export: '+type(exc).__name__+': '+str(exc))
    report={'status':'failed' if errors else 'passed','audit_version':'E3-semantic-1.0.0','assessment_count':len(records),
        'numerical_comparisons':numeric,'semantic_checks':semantic,'maximum_absolute_error':float(maxerror),'tolerance':1e-12,
        'discrepancies':errors,'audited_files':['assessments.json','evidence_manifest.json','graphs.json','authorization.json',
            'revisions.json','numerical_comparisons.csv','historical_eligibility.csv','constraint_routing.csv'],
        'scope':'Every field in listed result JSONs; every row/column/null in listed CSVs, against declared source inputs and independently reconstructed provenance, qualification, replay, and finite arithmetic.',
        'not_certified':['Empirical truth, calibration or scientific authorization of stipulated inputs','Free-form prose and rendered figures',
            'Source/archive integrity and runtime logs (separate checks)','This verifier own generated reports/reference table'],
        'oracle':'No primary imports; relational fixed-point graph closure; rational raw fields and Decimal information diagnostics'}
    (root/'independent_verification.json').write_text(json.dumps(report,indent=2)+'\n')
    if not quiet:print(json.dumps(report,indent=2))
    return not errors

if __name__=='__main__':raise SystemExit(0 if verify(sys.argv[1] if len(sys.argv)>1 else 'results') else 1)
