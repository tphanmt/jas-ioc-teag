"""Corrupted provenance/reporting outputs must fail without relying on a seal."""
import csv
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path
import pytest
from e3_reference.run import execute
from verify_exports import verify

MUTATIONS=('duplicate_as_independent','unsupported_capability_authorized','drop_shared_dependency',
 'retained_withdrawn_constraint','superseded_versions_combined','report_admitted_before_cutoff',
 'historical_version_rewritten','missed_capability_revision_branch','erased_original_history',
 'unresolved_dependency_called_independent','joint_relation_lost','source_count_multiplier',
 'limited_capability_promoted','assertion_promoted_to_actual_intent','invalid_status','erased_exclusions',
 'erased_withholding','wrong_roots','wrong_ancestors','wrong_descendants','source_manifest_version',
 'atomic_availability','authorization_projection','revision_projection','graph_projection',
 'numerical_csv','historical_csv','routing_csv','wrong_information','wrong_active_source',
 'bad_record_digest','missing_artifact','truncated_json','extra_record_field','missing_atomic_limitation',
 'changed_absolute_horizon','changed_rule_version','removed_assumption','hidden_raw_conflict','binding_certificate')

@pytest.fixture(scope='module')
def clean(tmp_path_factory):
    root=tmp_path_factory.mktemp('e3-clean');execute(root)
    assert verify(root,quiet=True)
    return root


def load(path):return json.loads(path.read_text())
def save(path,value):path.write_text(json.dumps(value,sort_keys=True,indent=2)+'\n')


def corrupt(root,name):
    path=root/'assessments.json';rows=load(path)
    get=lambda identifier:next(r for r in rows if r['assessment_id']==identifier)
    if name=='missing_artifact':(root/'constraint_routing.csv').unlink();return
    if name=='truncated_json':path.write_text('[{');return
    projection={'source_manifest_version':'evidence_manifest.json','atomic_availability':'evidence_manifest.json',
        'missing_atomic_limitation':'evidence_manifest.json','authorization_projection':'authorization.json',
        'revision_projection':'revisions.json','graph_projection':'graphs.json'}
    if name in projection:
        p=root/projection[name];data=load(p)
        if name=='source_manifest_version':data[0]['sources'][0]['version']='invented'
        elif name=='atomic_availability':data[0]['atomic_evidence'][0]['t_available']=999
        elif name=='missing_atomic_limitation':data[0]['atomic_evidence'][0].pop('A_k')
        elif name=='authorization_projection':data[0]['decisions'][0]['status']='withheld'
        elif name=='revision_projection':data[0]['kind']='ordinary_accumulation'
        else:data[0]['edges'].pop()
        save(p,data);return
    if name.endswith('_csv'):
        p=root/{'numerical_csv':'numerical_comparisons.csv','historical_csv':'historical_eligibility.csv','routing_csv':'constraint_routing.csv'}[name]
        with p.open(newline='') as f:
            reader=csv.DictReader(f);data=list(reader);fields=reader.fieldnames
        key={'numerical_csv':'necessity','historical_csv':'cutoff','routing_csv':'roots'}[name]
        data[0][key]={'numerical_csv':'0.99','historical_csv':'8','routing_csv':'root:invented'}[name]
        with p.open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(data)
        return
    if name=='duplicate_as_independent':get('D1:repeated')['eligibility']['ingestion_ledger'][1].update(new_atomic_record=True,new_evidentiary_root=True)
    elif name=='unsupported_capability_authorized':
        r=get('D5:authorized_only');r['mathematics']=get('D5:invalid_capability')['mathematics']
        r['numerical_constraint_ids'].append('constraint:unsupported_C')
        next(d for d in r['constraint_decisions'] if d['constraint_id']=='constraint:unsupported_C').update(status='authorized',active=True,numerical=True)
    elif name=='drop_shared_dependency':
        g=get('P5:shared_solution')['provenance_graph']
        g['edges']=[e for e in g['edges'] if not (e['source']=='product:state_solution' and e['target']=='route:O_one:1')]
    elif name=='retained_withdrawn_constraint':
        r=get('R2:withdraw_shared');r['numerical_constraint_ids'].append('constraint:C');r['mathematics']=get('R2:original')['mathematics']
    elif name=='superseded_versions_combined':
        r=get('R3:corrected');r['eligibility']['active_source_ids'].append('source:I:v1');r['mathematics']=get('R3:invalid_concurrent')['mathematics']
    elif name=='report_admitted_before_cutoff':
        r=get('R6:public12');r['eligibility']['eligible_evidence_ids'].append('evidence:I');r['mathematics']=get('R6:public17')['mathematics']
    elif name=='historical_version_rewritten':
        r=get('R7:historical_v1');r['analytical_version']='v2';r['mathematics']=get('R7:retrospective_v2')['mathematics']
    elif name=='missed_capability_revision_branch':
        r=get('R2:withdraw_shared');r['revision']['potentially_affected_descendants']=[x for x in r['revision']['potentially_affected_descendants'] if 'constraint:C'!=x]
    elif name=='erased_original_history':rows=[r for r in rows if r['assessment_id']!='R1:original']
    elif name=='unresolved_dependency_called_independent':get('D7:unresolved')['dependencies'][0]['status']='independent'
    elif name=='joint_relation_lost':
        r=get('D8:joint_relation');r['mathematics']['raw']=[1.]*32;r['joint_factor_diagnostic']['lost_restriction_state_ids']=[]
    elif name=='source_count_multiplier':
        r=get('D3:both');r['mathematics']['raw']=[v*v for v in r['mathematics']['raw']]
    elif name=='limited_capability_promoted':get('D4:qualified')['numerical_constraint_ids'].append('constraint:limited_C')
    elif name=='assertion_promoted_to_actual_intent':get('ASSERT:assertion_semantics')['active_constraint_ids'].append('constraint:actual_nonharmful_intent')
    elif name=='invalid_status':
        for r in rows:r['mathematics']['status']='INVALID'
    elif name=='erased_exclusions':
        for r in rows:r['mathematics']['exclusion_ledger']=[]
    elif name=='erased_withholding':
        for r in rows:r['mathematics']['withholding_reasons']=[]
    elif name in ('wrong_roots','wrong_ancestors','wrong_descendants'):
        key=name.removeprefix('wrong_');rows[0]['lineage']['constraint:O'][key]=[]
    elif name=='hidden_raw_conflict':get('R8:conflict')['mathematics']['conflict_ledger']['raw_peak']=1.
    elif name=='binding_certificate':get('D8:joint_relation')['mathematics']['binding_constraints'][16]['constraint_ids']=[]
    elif name=='wrong_information':get('D3:both')['mathematics']['information_diagnostics'][1]['information_content']=.99
    elif name=='wrong_active_source':rows[0]['eligibility']['active_source_ids']=[]
    elif name=='bad_record_digest':rows[0]['record_sha256']='invented'
    elif name=='extra_record_field':rows[0]['extra']='invented'
    elif name=='changed_absolute_horizon':get('R6:public12')['frame']['absolute_interval_hours']=[12,36]
    elif name=='changed_rule_version':
        next(n for n in get('R7:historical_v1')['provenance_graph']['nodes'] if n['id']=='rule:bad:v1')['attributes']['version']='v2'
    elif name=='removed_assumption':
        g=rows[0]['provenance_graph'];g['edges']=[e for e in g['edges'] if e['relation']!='assumption_dependency']
    else:raise AssertionError(name)
    # Reseal mutated graphs and records. All semantic probes therefore remain
    # detectable even if a producer consistently rehashes its incorrect output.
    if name!='bad_record_digest':
        for r in rows:
            g=r['provenance_graph'];body={k:v for k,v in g.items() if k!='graph_id'}
            g['graph_id']=hashlib.sha256(json.dumps(body,sort_keys=True,separators=(',',':')).encode()).hexdigest()
            body={k:v for k,v in r.items() if k!='record_sha256'}
            r['record_sha256']=hashlib.sha256(json.dumps(body,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    save(path,rows)

@pytest.mark.parametrize('mutation',MUTATIONS)
def test_negative_control_or_corrupted_reporting_is_detected(clean,tmp_path,mutation):
    root=tmp_path/'mutant';shutil.copytree(clean,root);corrupt(root,mutation)
    assert not verify(root,quiet=True),mutation
    report=load(root/'independent_verification.json')
    assert report['status']=='failed' and report['discrepancies']
    if mutation!='bad_record_digest':assert any('record_sha256 mismatch' not in e for e in report['discrepancies'])


def test_corrupted_output_cli_returns_nonzero(clean,tmp_path):
    root=tmp_path/'mutant';shutil.copytree(clean,root);corrupt(root,'historical_version_rewritten')
    r=subprocess.run([sys.executable,str(Path(__file__).with_name('verify_exports.py')),str(root)],capture_output=True,text=True)
    assert r.returncode==1 and json.loads(r.stdout)['status']=='failed'
