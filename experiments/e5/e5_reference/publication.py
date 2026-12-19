"""Journal candidate tables and figures from executed source-grounded exports."""
import argparse,csv,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .run import load_data,table
COLORS={'eligible':'#3d716d','excluded_post_cutoff':'#d2d7db','unresolved_historical_availability':'#bc9256','withheld_missing_independent_historical_capture':'#bc9256'}
def write_csv(p,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def generate(results):
 root=Path(results);out=root/'journal_tables';out.mkdir(exist_ok=True);figdir=root/'figures';figdir.mkdir(exist_ok=True)
 data=load_data();rows=json.loads((root/'configurations.json').read_text());main=[r for r in rows if r['variant']=='baseline' and r['configuration_id'].endswith('__integrated')];refs=json.loads((root/'retrospective_reference.json').read_text())
 write_csv(out/'main_assessments.csv',table(main));write_csv(out/'qualified_evidence.csv',[dict(proposition_id=p['proposition_id'],source_id=next(e['d_k'] for e in data['atomic_evidence'] if e['id_k']==p['evidence_ids'][0]),semantic_type=p['semantic_type'],meaning=p['meaning'],substantiation=p['substantiation'],scope=p['qualification_scope'],review_status=p['scientific_review_status'],historical_IOC_constraint_authorized=p['historical_IOC_constraint_authorized']) for p in data['propositions']]);write_csv(out/'retrospective.csv',refs)
 md='| Snapshot | Eligible sources | Retained propositions | Logical result | Numerical bounds |\n| --- | ---: | ---: | --- | --- |\n'
 md+=''.join(f"| {r['cutoff_id']} | {len(r['eligible_source_ids'])} | {len(r['retained_proposition_ids'])} | {r['logical']['status'] or 'not evaluable'} | withheld |\n" for r in main)
 (out/'main_assessments.md').write_text(md)
 plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':220,'pdf.fonttype':42,'svg.fonttype':'none'})
 def save(fig,name):
  fig.tight_layout()
  for ext in ('pdf','svg','png'):fig.savefig(figdir/(name+'.'+ext),bbox_inches='tight')
  plt.close(fig)
 av=[];fig,axes=plt.subplots(1,2,figsize=(11,5.6))
 import numpy as np
 from matplotlib.colors import ListedColormap
 for ax,case in zip(axes,('H1','H2')):
  ss=[s for s in data['sources'] if s['case_id']==case];rr=[r for r in main if r['case_id']==case];matrix=[]
  for s in ss:
   vals=[]
   for r in rr:
    a=next(a for a in r['availability_ledger'] if a['source_id']==s['source_id']);status=a['status'];vals.append(2 if status=='eligible' else 1 if status=='unresolved_historical_availability' else 0);av.append(dict(source_id=s['source_id'],cutoff_id=r['cutoff_id'],availability_status=status,available_by=s['historical_available_by']))
   matrix.append(vals)
  ax.imshow(matrix,aspect='auto',cmap=ListedColormap(['#d2d7db','#bc9256','#3d716d']),vmin=0,vmax=2);ax.set_yticks(range(len(ss)),[s['source_id']+' '+s['source_kind'].replace('_',' ') for s in ss],fontsize=8);ax.set_xticks(range(len(rr)),[r['cutoff_id'].split('_',1)[1] for r in rr],rotation=35,ha='right');ax.set_title(case+' dated-document eligibility')
 fig.suptitle('Teal: eligible under declared policy; ochre: availability unresolved; gray: post-cutoff',fontsize=10)
 save(fig,'01_historical_availability');write_csv(figdir/'01_historical_availability_data.csv',av)
 fig,ax=plt.subplots(figsize=(10,4.7));statusdata=[]
 for j,r in enumerate(main):
  executed=r['execution_status']=='executed';ax.barh(j,len(r['retained_proposition_ids']),color='#3d716d' if executed else '#d2d7db');ax.text(len(r['retained_proposition_ids'])+.15,j,'unresolved; numerical fusion withheld' if executed else 'not executed: eligible packet missing',va='center',fontsize=8)
  statusdata.append(dict(configuration_id=r['configuration_id'],retained_proposition_count=len(r['retained_proposition_ids']),logical_status=r['logical']['status'],execution_status=r['execution_status'],numerical_status=r['numerical']['status']))
 ax.set_yticks(range(len(main)),[r['cutoff_id'] for r in main]);ax.invert_yaxis();ax.set_xlim(0,17);ax.set_xlabel('Retained source-level propositions (count is not evidential strength)');ax.set_title('Historical information states: source context increases without authorized threat bounds')
 save(fig,'02_assessment_limits');write_csv(figdir/'02_assessment_limits_data.csv',statusdata)
 labels=['supported','contradicted','unresolved','scope_mismatch','not_evaluable'];counts=[sum(r['provisional_reference_state']==s for r in refs) for s in labels]
 fig,ax=plt.subplots(figsize=(8.5,3.6));ax.barh(range(5),counts,color=['#3d716d','#9f5554','#bc9256','#737e88','#bcc2c8']);ax.set_yticks(range(5),[s.replace('_',' ') for s in labels]);ax.invert_yaxis();ax.set_xticks(range(max(counts)+1));ax.set_xlabel('Provisional proposition-level literature determinations');ax.set_title('All ten reference proposals await independent scientific adjudication')
 save(fig,'03_retrospective_limits');write_csv(figdir/'03_retrospective_limits_data.csv',[dict(provisional_state=s,count=n,independently_adjudicated_count=0) for s,n in zip(labels,counts)])
 (figdir/'CAPTIONS.md').write_text('''# Candidate journal captions

1. Historical availability. Each cell is a source/cutoff decision under the explicit dated-publisher-copy policy, not proof of an independent historical web capture. CNES production metadata is not speech-day online availability. The later AMOS paper cannot be admitted merely because its observations predate docking. Gray denotes post-cutoff; ochre unresolved; teal conditionally eligible. Source IDs resolve to original URLs, excerpt locations and limitations.

2. Historical assessment limits. Counts describe retained source assertions, not independent corroboration or threat strength. All complete contact-threat evaluations remain unresolved; numerical bounds are withheld. The2017 and pre-allegation Luch snapshots lack eligible recovered packets and were not executed. Each successive cutoff changes the future absolute24-hour window. This is not a warning-performance curve.

3. Retrospective proposition-level proposals. Supported refers to provisional scoped literature assessments of completed docking and the existence of a public allegation. It does not validate harmful Intent or establish a hostile/benign reference. Scope mismatches and unevaluable propositions are retained. No reference has independent scientific expert adjudication. Counts are not accuracy or confusion-matrix metrics.

The qualified-evidence and retrospective tables supply the other two result categories: source-grounded qualification/restraint and reference limits. No fabricated orbit, contact thresholds, historical compatibility grades or empirical threat scores appear in these figures.
''')
 return root
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--results',required=True);a=p.parse_args();print(generate(a.results))
