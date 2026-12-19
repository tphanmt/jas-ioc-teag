"""Protocol anchors independently transcribed from the approved E3 work order."""
from fractions import Fraction as F
VAC=(F(1),F(0),F(1));POS=(F(1),F(4,5),F(1,5));NEG=(F(1,5),F(0),F(1,5));NO=(F(0),F(0),F(0))
TRIPLES={**{p:[VAC] for p in ('P1','P2','P3','P4','P5','ASSERT','D2','D4','D6','D8')},
 'P6':[None],'D7':[None],'D1':[VAC,VAC],'D3':[VAC,VAC], 'D5':[VAC,VAC,POS],
 'R1':[POS,VAC],'R2':[POS,VAC],'R2_ALT':[POS,VAC],'R3':[POS,NEG,VAC],'R4':[NO,VAC],
 'R5':[POS,VAC],'R6':[VAC,VAC,POS,VAC,POS,POS,VAC],'R6_RETRO':[POS,VAC],'R7':[POS,VAC],'R8':[VAC,VAC]}


def protocol_checks(cases,records):
    by_case={c['id']:c for c in cases};rows={k:[r for r in records if r['case_id']==k] for k in by_case}
    errors=[]
    if set(by_case)!=set(TRIPLES):errors.append('Required fixture set differs')
    for name,expected in TRIPLES.items():
        if name not in rows:continue
        if len(rows[name])!=len(expected):errors.append(name+': fixture stage count differs');continue
        for row,trip in zip(rows[name],expected):
            event=row['mathematics']['event']
            got=None if event is None else tuple(event[k] for k in ('possibility','necessity','width'))
            if got!=trip:errors.append(row['assessment_id']+': protocol reference values differ')
    for name,docs,roots,atomic in [('P1',1,1,1),('P2',3,1,3),('P3',1,2,2),('D2',3,1,3),('D3',2,2,2)]:
        c=by_case[name]
        if (len(c['sources']),len(c['roots']),len(c['evidence']))!=(docs,roots,atomic):errors.append(name+': source/root/atom identity differs')
    for name in ('P4','D4'):
        last=rows[name][-1]
        if last['numerical_constraint_ids']!=['constraint:O'] or 'constraint:limited_C' not in last['active_constraint_ids']:
            errors.append(name+': limited Capability confused with full C_A')
    for name in ('R2','R2_ALT'):
        r=rows[name][-1]
        if 'constraint:C' not in r['revision']['removed_numerical_constraints']:errors.append(name+': missing affected Capability branch')
    if 'constraint:O' not in rows['R2_ALT'][-1]['numerical_constraint_ids']:errors.append('R2_ALT: valid alternative derivation discarded')
    for r in rows['R6']:
        if r['frame']['absolute_interval_hours']!=[0,24]:errors.append('R6: advancing cutoff changed question')
    if rows['R7'][0]['eligibility']['eligible_evidence_ids']!=rows['R7'][1]['eligibility']['eligible_evidence_ids']:errors.append('R7: source snapshot changed')
    return errors
