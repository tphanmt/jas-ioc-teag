"""Stable machine-readable projections of the immutable assessment records."""
import csv
import json
from pathlib import Path


def write_json(path,value):path.write_text(json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n')


def summaries(records):
    result=[]
    for row in records:
        math=row['mathematics'];event=math['event'] or {}
        result.append({'case_id':row['case_id'],'assessment_id':row['assessment_id'],
            'analytical_version':row['analytical_version'],'record_kind':row['record_kind'],'cutoff':row['cutoff'],
            'access_policy':row['access_policy'],'status':math['status'],'raw_peak':math['raw_peak'],
            **{k:event.get(k) for k in ('possibility','necessity','width')},
            'numerical_constraint_ids':' | '.join(row['numerical_constraint_ids']),
            'inactive_constraint_ids':' | '.join(row['inactive_constraint_ids']),
            'withholding_reasons':' | '.join(math['withholding_reasons']),
            'revision_kind':row['revision']['kind'],'graph_id':row['provenance_graph']['graph_id']})
    return result


def emit_csv(path,rows,fields=None):
    fields=list(rows[0]) if fields is None else fields
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)


def export(directory,cases,records):
    directory=Path(directory)
    write_json(directory/'assessments.json',records)
    write_json(directory/'evidence_manifest.json',[{'case_id':c['id'],'sources':c['sources'],'roots':c['roots'],
        'atomic_evidence':c['evidence'],'assumptions':c['scientific_assumptions']} for c in cases])
    write_json(directory/'graphs.json',[{'case_id':r['case_id'],'assessment_id':r['assessment_id'],**r['provenance_graph']} for r in records])
    write_json(directory/'authorization.json',[{'assessment_id':r['assessment_id'],'decisions':r['constraint_decisions'],
        'lineage':r['lineage'],'dependencies':r['dependencies'],'eligibility':r['eligibility'],
        'source_to_result_explanations':r['source_to_result_explanations']} for r in records])
    write_json(directory/'revisions.json',[{'assessment_id':r['assessment_id'],**r['revision']} for r in records])
    rows=summaries(records);emit_csv(directory/'numerical_comparisons.csv',rows)
    emit_csv(directory/'historical_eligibility.csv',[r for r in rows if r['case_id'] in ('R6','R6_RETRO','R7')],list(rows[0]))
    lineage=[]
    for row in records:
        for decision in row['constraint_decisions']:
            l=row['lineage'][decision['constraint_id']]
            lineage.append({'case_id':row['case_id'],'assessment_id':row['assessment_id'],'constraint_id':decision['constraint_id'],
                'status':decision['status'],'numerical':decision['numerical'],'target':decision['target'],
                'roots':' | '.join(l['roots']),'active_roots':' | '.join(l['active_roots']),
                'authorization_reason':decision['authorization_reason']})
    emit_csv(directory/'constraint_routing.csv',lineage)
