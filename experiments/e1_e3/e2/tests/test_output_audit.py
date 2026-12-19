"""Adversarial output mutations must be rejected independently of hashes."""
import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path
import pytest
from verify_exports import verify
from e2_reference.run import execute

@pytest.fixture(scope='module')
def clean_exports(tmp_path_factory):
    root=tmp_path_factory.mktemp('audit-clean');execute(root)
    assert verify(root,quiet=True)
    return root


def mutate_json(path, action):
    value=json.loads(path.read_text());action(value)
    path.write_text(json.dumps(value,indent=2)+'\n')


def mutate_csv(path, action):
    with path.open(newline='') as f:
        reader=csv.DictReader(f);rows=list(reader);fields=reader.fieldnames
    action(rows)
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)

MUTATIONS=('invalid_status','missing_status','incorrect_valid_status','missing_ledger','empty_ledger',
 'wrong_excluded_ids','wrong_newly_excluded_ids','wrong_hard_authorization','missing_reasons','empty_reasons',
 'wrong_information_reason','wrong_mechanism_scope','wrong_accepted_ids','wrong_retained_ids','wrong_incoming_id',
 'missing_thresholds','wrong_threshold_set','wrong_threshold_capacity','wrong_field_null','extra_field','missing_stage',
 'summary_status','summary_number','summary_null_to_zero','boundary_status','boundary_missing_row','sensitivity_number',
 'sensitivity_duplicate_row','scaling_status','scaling_reasons','scaling_normalized','negative_control','missing_csv',
 'truncated_json','nonstandard_nan','combined_checker_probe')


def apply_mutation(root,name):
    stages=root/'stages.json'
    if name=='missing_csv':(root/'stage_summary.csv').unlink();return
    if name=='truncated_json':stages.write_text('[{"case_id":');return
    if name=='nonstandard_nan':stages.write_text(stages.read_text().replace('1.0','NaN',1));return
    if name.startswith(('summary_','boundary_','sensitivity_')):
        prefix=name.split('_')[0];file={'summary':'stage_summary.csv','boundary':'boundary_outcomes.csv','sensitivity':'sensitivity.csv'}[prefix]
        def change(rows):
            if name.endswith('missing_row'):rows.pop()
            elif name.endswith('duplicate_row'):rows.append(dict(rows[-1]))
            elif name.endswith('null_to_zero'):rows[0]['information_content']='0'
            elif name.endswith('number'):rows[0]['width']='0.123456'
            else:rows[0]['status']='INVALID'
        mutate_csv(root/file,change);return
    if name.startswith('scaling_'):
        def change(rows):
            if name=='scaling_status':rows[0]['status']='INVALID'
            elif name=='scaling_reasons':rows[0]['withheld_reasons']=['invented']
            else:rows[0]['normalized'][0]=.166666666666
        mutate_json(root/'raw_scaling.json',change);return
    if name=='negative_control':
        mutate_json(root/'negative_controls.json',lambda r:r.update(forward=[1,1,0]));return
    def change(rows):
        hard=next(r for r in rows if r['exclusion_ledger'])
        withheld=next(r for r in rows if r['withheld_reasons'])
        info=next(r for r in rows if r['information'] and r['information'].get('reason'))
        complete=next(r for r in rows if r['choquet'])
        if name=='invalid_status':
            for r in rows:r['status']='INVALID'
        elif name=='missing_status':rows[0].pop('status')
        elif name=='incorrect_valid_status':withheld['status']='consistent'
        elif name=='missing_ledger':
            for r in rows:r.pop('exclusion_ledger')
        elif name=='empty_ledger':
            for r in rows:r['exclusion_ledger']=[]
        elif name=='wrong_excluded_ids':hard['exclusion_ledger'][0]['excluded_ids']=[]
        elif name=='wrong_newly_excluded_ids':hard['exclusion_ledger'][0]['newly_excluded_ids']=[]
        elif name=='wrong_hard_authorization':hard['exclusion_ledger'][0]['authorization']='invented'
        elif name=='missing_reasons':
            for r in rows:r.pop('withheld_reasons')
        elif name=='empty_reasons':
            for r in rows:r['withheld_reasons']=[]
        elif name=='wrong_information_reason':info['information']['reason']='invented'
        elif name=='wrong_mechanism_scope':withheld['mechanism_wide_conclusion']='unqualified'
        elif name=='wrong_accepted_ids':rows[1]['accepted_evidence_ids']=[]
        elif name=='wrong_retained_ids':rows[1]['retained_evidence_ids']=[]
        elif name=='wrong_incoming_id':rows[1]['incoming_id']='other'
        elif name=='missing_thresholds':complete['choquet']['indicator']['thresholds']=[]
        elif name=='wrong_threshold_set':complete['choquet']['indicator']['thresholds'][0]['state_ids']=[]
        elif name=='wrong_threshold_capacity':complete['choquet']['indicator']['thresholds'][0]['possibility']=.3
        elif name=='wrong_field_null':withheld['flat_event']=0
        elif name=='extra_field':rows[0]['invented']=True
        elif name=='missing_stage':rows.pop()
        elif name=='combined_checker_probe':
            for r in rows:r['status']='INVALID';r['exclusion_ledger']=[];r['withheld_reasons']=[]
            (root/'stage_summary.csv').write_text('corrupted summary\n')
        else:raise AssertionError(name)
    mutate_json(stages,change)

@pytest.mark.parametrize('mutation',MUTATIONS)
def test_semantic_corruption_rejected_without_relying_on_hashes(clean_exports,tmp_path,mutation):
    root=tmp_path/'mutant';shutil.copytree(clean_exports,root)
    apply_mutation(root,mutation)
    assert not verify(root,quiet=True),mutation
    report=json.loads((root/'independent_verification.json').read_text())
    assert report['status']=='failed' and report['discrepancies']


def test_cli_returns_failure_for_checker_probe(clean_exports,tmp_path):
    root=tmp_path/'mutant';shutil.copytree(clean_exports,root);apply_mutation(root,'combined_checker_probe')
    script=Path(__file__).with_name('verify_exports.py')
    r=subprocess.run([sys.executable,str(script),str(root)],capture_output=True,text=True)
    assert r.returncode==1
    assert json.loads(r.stdout)['status']=='failed'
