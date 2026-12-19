"""Independent reporting contract from declared inputs and rational/Decimal math.

No E1/E2 primary imports. Checks semantic reporting as well as quantities.
Exact strings below are the versioned E2 output contract, not authority for the
scientific definitions. Arrays, keys, status precedence and nulls are explicit.
"""
from fractions import Fraction as F
from functools import lru_cache
import json
from decimal import Decimal as D, localcontext
from e2_oracle import T, FLAT, COUNTS, stage_reference, normalized, event_values, capacity, choquet, logs, info, dec, field_from_records


def certificate(field, function):
    if any(isinstance(v,D) for v in function):
        order=sorted(range(32),key=lambda i:function[i])
        with localcontext() as ctx:
            ctx.prec=90
            pair=[]
            for necessity in (True,False):
                total=D(0)
                for j,i in enumerate(order):
                    difference=capacity(field,set(order[j:]),necessity)-capacity(field,set(order[j+1:]),necessity)
                    total+=function[i]*dec(difference)
                pair.append(total)
            lower,upper=pair
    else:
        lower,upper=choquet(field,function,True),choquet(field,function)
    previous=0
    thresholds=[]
    for level in sorted({v for v in function if v>0}):
        event={i for i,v in enumerate(function) if v>=level}
        thresholds.append({'threshold':level,'increment':level-previous,'state_ids':sorted(event),
                           'necessity':capacity(field,event,True),'possibility':capacity(field,event)})
        previous=level
    return {'lower':lower,'upper':upper,'gap':upper-lower,'thresholds':thresholds}


def assessment_reference(raw, context):
    base={'status':None,'raw':None,'raw_peak':None,'normalized':None,'event':None,
          'flat_event':None,'choquet':None,'certificates':None,'withheld_reasons':[],
          'mechanism_wide_conclusion':None}
    if not context['calibration_available']:
        base['status']='calibration_unavailable'
        base['withheld_reasons']=['Numerical compatibility calibration explicitly unavailable; no numerical kernels evaluated']
        return base
    peak,field=normalized(raw)
    base.update(status='consistent' if peak==1 else ('partial_conflict' if peak>0 else 'total_contradiction'),
                raw=raw,raw_peak=peak,normalized=field,
                mechanism_wide_conclusion='scoped_to_stipulated_synthetic_catalog')
    if peak==0:
        base['withheld_reasons']=['K=0: normalized possibility, necessity, width and posterior Choquet integrals undefined']
        base['mechanism_wide_conclusion']=None
        return base
    if context['compatibility']=='inconclusive':
        base['status']='compatibility_inconclusive'
        base['withheld_reasons']=['Full threat membership unresolved; do not convert incomplete witness evaluation to false']
        base['mechanism_wide_conclusion']=None
        return base
    if context['coverage']=='incomplete':
        base['status']='incomplete_pathway_coverage'
        base['withheld_reasons']=['Bounds apply only to modeled pathways; mechanism-wide exclusion withheld']
        base['mechanism_wide_conclusion']=None
    base['event']=event_values(field,T);base['flat_event']=event_values(field,FLAT)
    base['choquet']={'indicator':certificate(field,[F(int(i in T)) for i in range(32)]),
                     'pathway_count':certificate(field,list(map(F,COUNTS)))}
    certs={}
    for name,event in [('threat',T),('non_threat',set(range(32))-T)]:
        top=max(raw[i] for i in event)
        certs[name]={'raw_maximum':top,'state_ids':sorted(i for i in event if raw[i]==top)}
    base['certificates']=certs
    return base


def stage_record(case, stage):
    evidence=case['evidence'][:stage];context=case['context']
    prior=field_from_records(evidence[:-1]) if stage else [F(1)]*32
    raw=field_from_records(evidence)
    result=assessment_reference(raw,context)
    retained=[e['evidence_id'] for e in evidence]
    result.update(case_id=case['case_id'],stage=stage,
        accepted_evidence_ids=retained if context['calibration_available'] else [],
        retained_evidence_ids=retained,incoming_id=None if not stage else evidence[-1]['evidence_id'],
        incoming_kind=None if not stage else evidence[-1]['kind'],information=None,
        signed_width_reduction=None,local_surprisal=None,
        raw_impossibility=None if result['raw'] is None else [F(0)]*32,
        incremental_deformation=None,exclusion_ledger=[])
    if not stage:
        return result
    if not context['calibration_available']:
        result['information']={'aggregate_surprisal':None,'information_content':None,
            'reason':'Calibration unavailable','thresholds':None}
        return result
    kernel=evidence[-1]
    incoming=[F(v) for v in kernel['values_exact_binary']]
    with localcontext() as ctx:
        ctx.prec=90
        result['local_surprisal']=['positive_infinity' if v==0 else -dec(v).ln() for v in incoming]
        result['raw_impossibility']=['positive_infinity' if v==0 else -dec(v).ln() for v in raw]
        result['incremental_deformation']=[D(0) if old==0 or v>=old else
            ('positive_infinity' if v==0 else dec(old).ln()-dec(v).ln()) for old,v in zip(prior,incoming)]
        computed=info(prior,kernel)
        if kernel['kind']=='hard':
            result['information']={'aggregate_surprisal':None,'information_content':None,
                'reason':'Hard support restriction; positive-kernel information functional not applied','thresholds':None}
        elif max(prior)==0:
            result['information']={'aggregate_surprisal':None,'information_content':None,
                'reason':'Prior normalized capacity unavailable at K=0','thresholds':None}
        else:
            s,content,complement=computed
            result['information']={'aggregate_surprisal':s,'information_content':content,
                'information_content_complement':complement,
                'information_rounding':'rounded_to_one_finite_surprisal' if float(content)==1 else 'binary64',
                'reason':None,'capacity':'prior_max_normalized_possibility',
                'thresholds':certificate(normalized(prior)[1],logs(kernel))['thresholds']}
    prior_event=assessment_reference(prior,context)['event']
    if prior_event is not None and result['event'] is not None:
        result['signed_width_reduction']=prior_event['width']-result['event']['width']
    for index,k in enumerate(evidence):
        if k['kind']!='hard':continue
        before=field_from_records(evidence[:index]);values=[F(v) for v in k['values_exact_binary']]
        result['exclusion_ledger'].append({'evidence_id':k['evidence_id'],
            'excluded_ids':[i for i,v in enumerate(values) if v==0],
            'newly_excluded_ids':[i for i,v in enumerate(values) if v==0 and before[i]>0],
            'authorization':'Stipulated synthetic exact restriction; no empirical exclusion rule'})
    return result


SUMMARY_COLUMNS=('case_id','stage','incoming_id','status','raw_peak','possibility','necessity','width',
    'path_count_lower','path_count_upper','path_count_gap','aggregate_surprisal','information_content',
    'information_content_complement','information_rounding','signed_width_reduction','withheld_reasons')
TEXT_COLUMNS={'case_id','incoming_id','status','information_rounding','withheld_reasons'}


def summary_row(row):
    event=row['event'] or {};information=row['information'] or {}
    path=(row['choquet'] or {}).get('pathway_count',{})
    return {'case_id':row['case_id'],'stage':row['stage'],'incoming_id':row['incoming_id'],
        'status':row['status'],'raw_peak':row['raw_peak'],
        **{k:event.get(k) for k in ('possibility','necessity','width')},
        'path_count_lower':path.get('lower'),'path_count_upper':path.get('upper'),'path_count_gap':path.get('gap'),
        **{k:information.get(k) for k in ('aggregate_surprisal','information_content','information_content_complement','information_rounding')},
        'signed_width_reduction':row['signed_width_reduction'],'withheld_reasons':' | '.join(row['withheld_reasons'])}


@lru_cache(maxsize=128)
def case_records(serialized_case):
    """Cache only oracle calculations keyed by declared inputs, never actual outputs."""
    case=json.loads(serialized_case)
    return tuple(stage_record(case,s) for s in range(len(case['evidence'])+1))
