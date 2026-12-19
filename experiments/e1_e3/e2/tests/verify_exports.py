"""Independent E2 declared-export audit: math, reporting contract and CSVs.

Does not import primary modules or use the checksum manifest as an oracle.
All fields in stages.json, raw_scaling.json and negative_controls.json, and
all rows/columns of the three primary summary CSVs, are checked independently.
Plots, free-form reports, runtime logs, source hashes and the scientific truth
of the declared inputs are outside this semantic audit.
"""
import csv
import json
import math
import sys
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D
from e2_oracle import T, FLAT, COUNTS, field_from_records
from reporting_oracle import stage_record, assessment_reference, summary_row, SUMMARY_COLUMNS, TEXT_COLUMNS, case_records

TOLERANCE=D('1e-12')


def verify(directory, quiet=False):
    directory=Path(directory)
    errors=[];maximum=D(0);numeric_checks=0;reporting_checks=0
    def issue(path,message):
        errors.append(path+': '+message)
    def compare(actual,expected,path):
        nonlocal maximum,numeric_checks,reporting_checks
        if isinstance(expected,dict):
            if not isinstance(actual,dict):issue(path,'expected object');return
            if set(actual)!=set(expected):issue(path,'keys differ; missing='+str(sorted(set(expected)-set(actual)))+' extra='+str(sorted(set(actual)-set(expected))))
            for key in expected:
                if key in actual:compare(actual[key],expected[key],path+'.'+key)
        elif isinstance(expected,list):
            if not isinstance(actual,list):issue(path,'expected list');return
            if len(actual)!=len(expected):issue(path,'list length differs')
            for i,(a,e) in enumerate(zip(actual,expected)):compare(a,e,path+f'[{i}]')
        elif expected is None or isinstance(expected,(str,bool,int)):
            reporting_checks+=1
            if type(actual) is not type(expected) or actual!=expected:issue(path,'reporting value differs')
        else:
            numeric_checks+=1
            if type(actual) not in (int,float) or not math.isfinite(actual):issue(path,'expected finite number');return
            # Compare at the declared binary64 output precision. Exact support is
            # checked separately so an absolute tolerance cannot excuse zeros.
            a=D.from_float(float(actual));e=D.from_float(float(expected))
            error=abs(a-e);maximum=max(maximum,error)
            if error>TOLERANCE:issue(path,'numeric error '+str(error))
            if expected>0 and actual==0:issue(path,'positive value silently zeroed')
    def read(name):
        return json.loads((directory/name).read_text(),parse_constant=lambda v: (_ for _ in ()).throw(ValueError('Nonstandard JSON number '+v)))
    def audit_csv(name,expected_rows):
        nonlocal reporting_checks
        with (directory/name).open(newline='') as stream:
            reader=csv.DictReader(stream);actual=list(reader)
            if reader.fieldnames!=list(SUMMARY_COLUMNS):issue(name,'CSV columns or column order differ')
        if len(actual)!=len(expected_rows):issue(name,'CSV row count differs')
        for i,(a,e) in enumerate(zip(actual,expected_rows)):
            for key in SUMMARY_COLUMNS:
                path=f'{name}[{i}].{key}'
                if key not in a:issue(path,'missing CSV cell');continue
                if e[key] is None or key in TEXT_COLUMNS:
                    reporting_checks+=1
                    if a[key]!=('' if e[key] is None else e[key]):issue(path,'CSV text/null differs')
                elif key=='stage':
                    reporting_checks+=1
                    if a[key]!=str(e[key]):issue(path,'CSV stage differs')
                else:
                    try:converted=float(a[key])
                    except (ValueError,TypeError):issue(path,'invalid numeric CSV cell');continue
                    compare(converted,e[key],path)
    expected=[]
    try:
        inputs=read('inputs.json');actual=read('stages.json')
        cases=inputs['cases'];ids=[c['case_id'] for c in cases]
        if len(ids)!=len(set(ids)):raise ValueError('Duplicate input case IDs')
        if inputs['event_ids']!=sorted(T) or inputs['flat_event_ids']!=sorted(FLAT):raise ValueError('Event definition differs')
        if inputs['functions']!={'indicator':[float(i in T) for i in range(32)],'pathway_count':list(COUNTS)}:raise ValueError('Function definition differs')
        variables=('O_A','O_B','C_A','C_B','I')
        for i,h in enumerate(inputs['domain']):
            if h!={**{k:bool((i>>shift)&1) for k,shift in zip(variables,(4,3,2,1,0))},'interface_A':None}:raise ValueError('Domain definition differs')
        if len(inputs['domain'])!=32:raise ValueError('Domain must have 32 entries')
        for c in cases:
            if len({k['evidence_id'] for k in c['evidence']})!=len(c['evidence']):raise ValueError('Duplicate evidence identity')
            for k in c['evidence']:
                values=[F(v) for v in k['values_exact_binary']]
                if len(values)!=32 or any(v<0 or v>1 for v in values):raise ValueError('Invalid kernel domain')
                if k['kind'] not in ('graded','hard'):raise ValueError('Invalid kernel kind')
                if (k['kind']=='graded' and any(v==0 for v in values)) or (k['kind']=='hard' and any(v not in (0,1) for v in values)):raise ValueError('Invalid graded kernel or hard mask')
                if [F.from_float(float(v)) for v in k['values']]!=values:raise ValueError('Decimal and binary kernel declarations disagree')
                if k['excluded_ids']!=[i for i,v in enumerate(values) if v==0]:raise ValueError('Input exclusion declaration differs')
            expected.extend(case_records(json.dumps(c,sort_keys=True)))
        compare(actual,expected,'stages.json')
        summaries=[summary_row(r) for r in expected]
        audit_csv('stage_summary.csv',summaries)
        final=[r for c in cases for r in summaries if r['case_id']==c['case_id'] and r['stage']==len(c['evidence'])]
        audit_csv('boundary_outcomes.csv',[r for r in final if r['case_id'].startswith('B') or r['case_id'] in ('calibration_unavailable','incomplete_coverage','inconclusive_compatibility','near_zero','smallest_positive')])
        audit_csv('sensitivity.csv',[r for r in final if r['case_id'].startswith(('sensitivity_','uniform_cap_'))])
        a=next(c for c in cases if c['case_id']=='sequence_A')
        base=field_from_records(a['evidence'])
        scaling=[]
        for factor in inputs['raw_scaling_factors']:
            factor=float(factor);exact_factor=F.from_float(factor)
            # Exact uniform scaling leaves the normalized shape unchanged.
            scaling.append({'factor':F.from_float(factor),**assessment_reference([v*exact_factor for v in base],a['context'])})
        compare(read('raw_scaling.json'),scaling,'raw_scaling.json')
        compare(read('negative_controls.json'),{
            'warning':'Intentionally incorrect normalization; not production inference',
            'forward':[F(4,5),F(0),F(4,5)],'reverse':[F(1),F(3,8),F(5,8)]},'negative_controls.json')
        # Reference output is generated from the oracle, never copied from actual outputs.
        reference_rows=[{'case_id':r['case_id'],'stage':r['stage'],'peak_exact':str(r['raw_peak']) if r['raw_peak'] is not None else '',
            **{key+'_exact':str(r['event'][key]) if r['event'] else '' for key in ('possibility','necessity','width')}} for r in expected]
        with (directory/'independent_reference.csv').open('w',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(reference_rows[0]));writer.writeheader();writer.writerows(reference_rows)
    except Exception as exc:
        issue('audit','invalid, missing or malformed export: '+type(exc).__name__+': '+str(exc))
    report={'status':'failed' if errors else 'passed','audit_version':'E2-output-contract-1.0.1',
        'stage_records':len(expected),'scalar_checks':numeric_checks,'reporting_checks':reporting_checks,
        'maximum_absolute_error':float(maximum),'tolerance':float(TOLERANCE),'discrepancies':errors,
        'audited_files':['stages.json','stage_summary.csv','boundary_outcomes.csv','sensitivity.csv','raw_scaling.json','negative_controls.json'],
        'scope':'All fields/keys/list lengths in the three primary result JSONs; all rows/columns/nulls in the three primary result CSVs; expected status/reason/ledger values independently reconstructed from declared inputs.',
        'not_certified':['Scientific validity of declared inputs/calibration','Plot pixels and free-form prose','Execution logs/environment','Archive/source integrity (separate hash check)','Independent verifier own generated report/reference outputs'],
        'oracle':'Independent rational fields, sorted capacity-increment Choquet sums, Decimal logs; no primary imports'}
    (directory/'independent_verification.json').write_text(json.dumps(report,indent=2)+'\n')
    if not quiet:print(json.dumps(report,indent=2))
    return not errors

if __name__=='__main__':
    raise SystemExit(0 if verify(sys.argv[1] if len(sys.argv)>1 else 'results') else 1)
