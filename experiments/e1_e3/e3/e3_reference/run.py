"""Execute all E3 fixtures without modifying sibling E1/E2 outputs."""
import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import platform
from .fixtures import cases,FRAME
from .evidence import AtomicEvidence
from .replay import replay
from .reporting import export,write_json


def execute(output):
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    catalog=cases()
    for c in catalog:
        if c['frame']!=FRAME:raise ValueError('Fixed reference frame changed')
        for e in c['evidence']:AtomicEvidence.parse(e)
    write_json(output/'inputs.json',{'experiment_version':'E3-1.0.0','frame':FRAME,'cases':catalog,
        'authorization_policy':'Fixture-stipulated operation-specific authorization; no empirical classifier',
        'graph_scope':'Versioned audit registry of sources including ineligible/inactive objects; only selected rule/model versions; eligible snapshots govern actual inference',
        'root_identity_policy':'Distinct identifiers are not proof of independent observations or calibration',
        'protocol_expectations':json.loads((Path(__file__).resolve().parents[1]/'REFERENCE_EXPECTATIONS.json').read_text())})
    records=[record.record() for c in catalog for record in replay(c)]
    export(output,catalog,records)
    package=Path(__file__).resolve().parents[1]
    code=sorted(p for p in package.rglob('*.py') if '__pycache__' not in p.parts)
    code+=[package/'requirements-test.txt',package/'pytest.ini',package/'REFERENCE_EXPECTATIONS.json']
    artifacts=('inputs.json','assessments.json','evidence_manifest.json','graphs.json','authorization.json','revisions.json',
               'numerical_comparisons.csv','historical_eligibility.csv','constraint_routing.csv')
    baseline={}
    for sibling in ('e1','e2'):
        root=package.parent/sibling
        baseline[sibling]={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob('*')) if p.is_file() and not {'__pycache__','.pytest_cache'} & set(p.parts)}
    write_json(output/'manifest.json',{'version':'E3-1.0.0','case_count':len(catalog),'assessment_count':len(records),
        'e3_source_sha256':{str(p.relative_to(package)):hashlib.sha256(p.read_bytes()).hexdigest() for p in code},
        'artifacts_sha256':{n:hashlib.sha256((output/n).read_bytes()).hexdigest() for n in artifacts},
        'preserved_baseline_sha256':baseline,'randomness':'none'})
    write_json(output/'environment.json',{'python':platform.python_version(),'platform':platform.platform()})
    return records

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',default='results');args=parser.parse_args()
    print(f'Wrote {len(execute(args.output))} immutable assessment snapshots to {args.output}')
