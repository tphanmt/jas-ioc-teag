"""Export E2 stage ledgers and all verification function definitions."""
import argparse
import csv
import hashlib
import json
import platform
from pathlib import Path
from math import isfinite
from .model import DOMAIN, THREAT, FLAT, PATH_COUNT, INDICATOR, FRAME, Context
from .engine import run_sequence, assessment, scale_raw
from .fixtures import cases, inputs, compatible, event_kernel
from .negative_controls import wrong_reinflated_update


def safe(value):
    if isinstance(value, float) and not isfinite(value):
        if value != value:
            raise ValueError('NaN is not a research result')
        return 'positive_infinity' if value > 0 else 'negative_infinity'
    if isinstance(value,dict):
        return {k:safe(v) for k,v in value.items()}
    if isinstance(value,(tuple,list)):
        return [safe(v) for v in value]
    return value


def write_json(path, value):
    path.write_text(json.dumps(safe(value),indent=2,sort_keys=True,allow_nan=False)+'\n')


def execute(directory):
    directory = Path(directory)
    directory.mkdir(parents=True,exist_ok=True)
    manifest_input = {'experiment_version':'E2-1.0.1','assessment_frame':FRAME,
        'domain':[h.record() for h in DOMAIN], 'event_ids':[i for i,h in enumerate(DOMAIN) if h in THREAT],
        'flat_event_ids':[i for i,h in enumerate(DOMAIN) if h in FLAT],
        'functions':{'indicator':[INDICATOR[h] for h in DOMAIN],
                     'pathway_count':[PATH_COUNT[h] for h in DOMAIN]},
        'function_units':{'indicator':'dimensionless event indicator','pathway_count':'modeled threat-pathway count; verification only'},
        'cases':inputs(), 'raw_scaling_factors':['0.01','0.1','0.5','1.0','1e-300']}
    write_json(directory/'inputs.json',manifest_input)
    stages = []
    for name,kernels,context in cases():
        for row in run_sequence(kernels,context):
            stages.append({'case_id':name,**row})
    write_json(directory/'stages.json',stages)
    summary = []
    for r in stages:
        event = r['event'] or {}
        info = r['information'] or {}
        paths = (r['choquet'] or {}).get('pathway_count',{})
        summary.append({'case_id':r['case_id'],'stage':r['stage'],'incoming_id':r['incoming_id'],
          'status':r['status'],'raw_peak':r['raw_peak'],**{k:event.get(k) for k in ('possibility','necessity','width')},
          'path_count_lower':paths.get('lower'),'path_count_upper':paths.get('upper'),
          'path_count_gap':paths.get('gap'),'aggregate_surprisal':info.get('aggregate_surprisal'),
          'information_content':info.get('information_content'),
          'information_content_complement':info.get('information_content_complement'),
          'information_rounding':info.get('information_rounding'),'signed_width_reduction':r['signed_width_reduction'],
          'withheld_reasons':' | '.join(r['withheld_reasons'])})
    with (directory/'stage_summary.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(summary[0]))
        writer.writeheader();writer.writerows(summary)
    final=[r for r in summary if r['stage']==max(t['stage'] for t in summary if t['case_id']==r['case_id'])]
    for filename,predicate in [('boundary_outcomes.csv',lambda r:r['case_id'].startswith('B') or r['case_id'] in ('calibration_unavailable','incomplete_coverage','inconclusive_compatibility','near_zero','smallest_positive')),
                               ('sensitivity.csv',lambda r:r['case_id'].startswith(('sensitivity_','uniform_cap_')))]:
        with (directory/filename).open('w',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(summary[0]));writer.writeheader()
            writer.writerows(r for r in final if predicate(r))
    a_complete = next(r for r in stages if r['case_id']=='sequence_A' and r['stage']==3)
    raw = {h:a_complete['raw'][i] for i,h in enumerate(DOMAIN)}
    scalings=[]
    for factor in (.01,.1,.5,1.0,1e-300):
        scalings.append({'factor':factor,**assessment(scale_raw(raw,factor),Context())})
    write_json(directory/'raw_scaling.json',scalings)
    k1,k2=event_kernel('R:k1',.5,.25),event_kernel('R:k2',.4,1.)
    write_json(directory/'negative_controls.json',{
        'warning':'Intentionally incorrect normalization; not production inference',
        'forward':wrong_reinflated_update((k1,k2)), 'reverse':wrong_reinflated_update((k2,k1))})
    package=Path(__file__).resolve().parents[1]
    files=sorted(p for p in package.rglob('*.py') if '__pycache__' not in p.parts)
    files += [package/'requirements-test.txt',package/'pytest.ini']
    hashes={str(p.relative_to(package)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    e1=package.parent/'e1'
    e1hashes={str(p.relative_to(e1)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((e1/'e1_reference').glob('*.py'))}
    names=('inputs.json','stages.json','stage_summary.csv','boundary_outcomes.csv','sensitivity.csv','raw_scaling.json','negative_controls.json')
    write_json(directory/'manifest.json',{'experiment_version':'E2-1.0.1','e2_source_sha256':hashes,
         'e1_source_sha256':e1hashes,'artifact_sha256':{n:hashlib.sha256((directory/n).read_bytes()).hexdigest() for n in names},
         'cases':len(cases()),'stage_count':len(stages),'randomness':'none'})
    write_json(directory/'environment.json',{'python':platform.python_version(),'platform':platform.platform()})
    return safe(stages)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',default='results');args=parser.parse_args()
    print(f'Exported {len(execute(args.output))} stage records to {args.output}')
