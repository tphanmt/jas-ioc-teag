"""Execute E1; export inputs, fields, dual bounds and exhaustive certificates."""
import argparse
import csv
import hashlib
import json
import platform
from dataclasses import asdict
from pathlib import Path
from .hypotheses import VARIABLES, enumerate_hypotheses, Hypothesis
from .witnesses import fixtures, evaluate, candidate_checks, Candidate, HOURS, INTERFACES
from .events import MODELS, membership
from .inference import Evidence, contract, normalize, bounds, choquet_pair, surprisal

ASSIGNMENTS = {'S0': {},
 'S1': dict(zip(VARIABLES,(True,False,False,True,True))),
 'S2': dict(zip(VARIABLES,(True,False,True,False,True))),
 'S3': dict(zip(VARIABLES[:-1],(True,False,True,False)))}
FRAME = {'version':'E1-1.0.0','actor':'synthetic-actor','spacecraft':'synthetic-spacecraft',
 'target':'synthetic-target','information_cutoff':'synthetic-hour-0',
 'mechanism':'contact-based interference',
 'adverse_effect':'deliberate degradation of target attitude-pointing performance through mechanical contact',
 'horizon_hours':24,
 'pathways':{'A':'direct body-interface contact','B':'appendage capture/manipulation'},
 'pathway_coverage':'Two stipulated synthetic pathways only; not exhaustive real mechanism coverage',
 'normalization':'raw minimum first; divide by raw peak once; withhold at zero peak',
 'witness_domain':{'hours':list(HOURS),'interfaces':list(INTERFACES),'control_modes':['reference-control']},
 'interval_convention':'closed integer-hour grid; instantaneous interaction, no dwell requirement',
 'evidence_scale':'synthetic algebra fixtures; not empirically calibrated'}


def scenario(scenario_id,q=0.2,witness_id='K1'):
    domain = enumerate_hypotheses(witness_id == 'K5')
    assignment = (dict(zip(VARIABLES,(False,True,False,True,True)))
                  if witness_id == 'K6' else ASSIGNMENTS[scenario_id])
    evidence = tuple(Evidence(f'{scenario_id}:{v}',v,value,q) for v,value in assignment.items())
    raw = contract(domain,evidence)
    peak,field = normalize(raw)
    return domain,evidence,raw,peak,field,fixtures(witness_id)


def evaluate_models(scenario_id,q=0.2,witness_id='K1'):
    domain,evidence,raw,peak,field,specs = scenario(scenario_id,q,witness_id)
    records = []
    for model in MODELS:
        event = {h for h in domain if membership(h,model,specs)}
        p,n,width = bounds(field,event)
        lower,upper = choquet_pair(field,{h:float(h in event) for h in domain})
        certificates = {}
        for label,subset in [('threat',event),('non_threat',set(domain)-event)]:
            top = max((raw[h] for h in subset),default=0.0)
            certificates[label] = {'raw_peak':top,'maximizers':[
                {'hypothesis':h.record(),
                 'binding_evidence':[e.evidence_id for e in evidence if e.compatibility(h) == raw[h]],
                 'pathway_witnesses':{s.pathway:evaluate(s,h) for s in specs}}
                for h in domain if h in subset and raw[h] == top]}
        records.append({'scenario':scenario_id,'witness_fixture':witness_id,'q':q,
          'model':model,'domain_size':len(domain),'threat_count':len(event),'raw_peak':peak,
          'status':'normalized_consistent','possibility':p,'necessity':n,'width':width,
          'choquet_lower':lower,'choquet_upper':upper,'certificates':certificates})
    return records


def write_json(path,value):
    path.write_text(json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n')


def execute(output):
    output = Path(output)
    output.mkdir(parents=True,exist_ok=True)
    runs = [(s,.2,'K1') for s in ASSIGNMENTS]
    runs += [('S1',q,'K1') for q in (0.0,.5,1.0)]
    runs += [('S2',.2,k) for k in ('K2','K3','K4','K5')]
    runs += [('K6_B_favored',.2,'K6')]
    results = [r for s,q,k in runs for r in evaluate_models(s,q,k)]
    write_json(output/'results.json',results)
    keys = [key for key in results[0] if key != 'certificates']
    with (output/'model_comparisons.csv').open('w',newline='') as stream:
        writer = csv.DictWriter(stream,fieldnames=keys)
        writer.writeheader()
        writer.writerows({k:r[k] for k in keys} for r in results)
    fields,inputs = [],[]
    for s,q,k in runs:
        domain,evidence,raw,peak,field,specs = scenario(s,q,k)
        inputs.append({'scenario':s,'q':q,'witness_fixture':k,
          'evidence':[asdict(e) for e in evidence],'pathway_specs':[asdict(p) for p in specs]})
        for h in domain:
            fields.append({'scenario':s,'q':q,'witness_fixture':k,'hypothesis':h.record(),
             'raw':raw[h],'normalized':field[h],
             'evidence_compatibilities':{e.evidence_id:e.compatibility(h) for e in evidence},
             'surprisal':{e.evidence_id:('infinity' if e.compatibility(h) == 0 else surprisal(e.compatibility(h))) for e in evidence},
             'event_membership':{m:membership(h,m,specs) for m in MODELS}})
    write_json(output/'fields.json',fields)
    write_json(output/'inputs.json',{'frame':FRAME,'runs':inputs})
    audits = []
    h = Hypothesis(True,True,True,True,True)
    for k in ('K1','K2','K3','K4','K5','K6'):
        for spec in fixtures(k):
            result = evaluate(spec,h)
            for alt in result['alternatives']:
                alt['candidate_checks'] = [
                  {'candidate':asdict(c),**candidate_checks(c,spec,h,alt['interface_characteristic'])}
                  for hour in HOURS for interface in INTERFACES for c in (Candidate(spec.pathway,hour,interface),)]
            audits.append({'fixture':k,'pathway':spec.pathway,'spec':asdict(spec),'evaluation':result})
    write_json(output/'witness_audit.json',audits)
    package = Path(__file__).resolve().parents[1]
    sources = sorted(p for p in package.rglob('*.py') if '__pycache__' not in p.parts)
    sources += [package/'requirements-test.txt',package/'pytest.ini']
    hashes = {str(p.relative_to(package)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
    names = ('results.json','fields.json','inputs.json','model_comparisons.csv','witness_audit.json')
    artifacts = {name:hashlib.sha256((output/name).read_bytes()).hexdigest() for name in names}
    write_json(output/'manifest.json',{'experiment_version':FRAME['version'],'source_sha256':hashes,
      'artifact_sha256':artifacts,'randomness':'none','run_count':len(runs),'model_comparison_count':len(results)})
    write_json(output/'environment.json',{'python':platform.python_version(),'platform':platform.platform()})
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',default='results')
    args = parser.parse_args()
    print(f'Wrote {len(execute(args.output))} model comparisons to {args.output}')
