"""Atomic evidence and source-time eligibility; no source-truth classifier."""
from dataclasses import dataclass

@dataclass(frozen=True)
class AtomicEvidence:
    id_k: str
    d_k: str
    r_k: str
    t_event: tuple
    t_available: float
    mu_k: tuple
    y_k: str
    ell_k: tuple
    b_k: tuple
    P_k: tuple
    A_k: tuple

    @classmethod
    def parse(cls, record):
        r=dict(record)
        for name in ('t_event','mu_k','ell_k','b_k','P_k','A_k'):r[name]=tuple(r[name])
        return cls(**r)


def ingest(evidence,attempts):
    known={e['id_k'] for e in evidence};seen=set();roots=set();ledger=[]
    mapping={e['id_k']:e for e in evidence}
    for index,eid in enumerate(attempts):
        if eid not in known:raise ValueError('Unknown evidence ingestion '+eid)
        root=mapping[eid]['r_k']
        ledger.append({'attempt':index+1,'evidence_id':eid,'root_id':root,
                       'new_atomic_record':eid not in seen,'new_evidentiary_root':root not in roots,
                       'reason':'first_atomic_ingestion' if eid not in seen else 'duplicate_atomic_ingestion'})
        seen.add(eid);roots.add(root)
    return seen,ledger


def eligible_sources(sources,step):
    key={'public':'published','acquired':'acquired','processed':'processed'}[step['access_policy']]
    eligible=sorted(s['id'] for s in sources if s[key]<=step['cutoff'])
    replaced=set()
    if step.get('apply_supersession',True):
        for s in sources:
            if s['id'] in eligible:replaced.update(s.get('supersedes',[]))
    active=sorted(set(eligible)-replaced-set(step.get('withdraw_sources',[])))
    return eligible,active
