"""Sanity checks for SDA MEC v1.0 design-registry integrity.

Does not execute doctrinal inference, semantic predicates, epistemic gates,
or calibrated κ mappings. Provides deterministic regression checks for
IDs, outputs, and raw TEAG min-contraction algebra.
"""
from pathlib import Path
import json
from collections import Counter

root=Path(__file__).resolve().parent
x=json.loads((root/'SDA_Master_Evidence_Rule_Registry_v1.0_draft.json').read_text())
fam=x['families']
assert {f['id'] for f in fam}=={f'E{i}' for i in range(1,10)}
subs=[s['id'] for f in fam for s in f['subtypes']]
rules=[r for f in fam for r in f['rules']]
assert len(subs)==83 and len(set(subs))==83
assert len(rules)==99 and len({r['rule_id'] for r in rules})==99
assert set(r['outcome'] for r in rules)<= {'NEUTRAL','RECORD','REVIEW','CANDIDATE','REPLAY'}
for f in fam:
 for s in f['subtypes']:
  assert s['id'].startswith(f['id']+'.')
 for r in f['rules']:
  assert r['rule_id'].startswith(f['id']+'-R')
  assert r['condition'] and r['output_contract'] and r['review_trigger']
  assert r['uncertainty_behavior'] and r['rule_version']
  assert r['required_inputs'] and r['conditional_context_inputs']
  assert r['validation_gates'] == (['G1','G2','G3','G4','G5','G6'] if r['outcome']=='CANDIDATE' else [])

# Toy field test: for a fixed set of distinct acts min-contraction must be
# idempotent and independent of order; no interpretation of scores is implied.
def field(*caps):
    return tuple(min(1.0, *(v[i] for v in caps)) for i in range(2))
k1=(0.4,0.8)
k2=(0.9,0.5)
assert field(k1,k2)==(0.4,0.5)
assert field(k2,k1)==field(k1,k2)
assert field(k1,k2,k1)==field(k1,k2)
raw=field(k1,k2)
K=max(raw)
assert K==0.5 and tuple(v/K for v in raw)==(0.8,1.0)
# Corrected evidentiary act removal requires recomputation from active set.
assert field(k2)==(0.9,0.5)

print('PASS: 9 families, 83 unique subtypes, 99 unique rules; G1–G6 contracts; raw min order/idempotence/replay toy tests')
