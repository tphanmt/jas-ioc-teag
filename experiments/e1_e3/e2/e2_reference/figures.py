"""Journal-development figures from executed exports only; no new inference."""
import argparse
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

COLORS={'possibility':'#166a95','necessity':'#bf5b26','width':'#7157a6'}


def generate(directory):
    directory=Path(directory);output=directory/'figures';output.mkdir(exist_ok=True)
    rows=json.loads((directory/'stages.json').read_text())
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,
                         'axes.spines.right':False,'pdf.fonttype':42,'svg.fonttype':'none'})
    def save(fig,name):
        for ext in ('png','pdf','svg'):
            fig.savefig(output/f'{name}.{ext}',dpi=220,bbox_inches='tight')
        plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(10,3.5),layout='constrained')
    for ax,name,title,labels in zip(axes,('sequence_A','sequence_B'),
             ('A. Compatible IOC evidence','B. Pathway mismatch'),
             (['Vacuous','O_A = 1','C_A = 1','I = 1'],['Vacuous','O_A = 1','C_B = 1','I = 1','C_A = 0','O_B = 0'])):
        data=[r for r in rows if r['case_id']==name];x=list(range(len(data)))
        for key in COLORS:
            ax.plot(x,[r['event'][key] for r in data],marker={'possibility':'o','necessity':'s','width':'x'}[key],
                    linestyle='--' if key=='width' else '-',color=COLORS[key],label=key.capitalize(),linewidth=1.6)
        ax.set(ylim=(-.05,1.08),title=title,ylabel='Normalized event value',xticks=x)
        ax.set_xticklabels(labels,rotation=35,ha='right');ax.grid(axis='y',alpha=.2)
    axes[0].legend(loc='center left',frameon=False)
    save(fig,'fig01_sequential_event_bounds')
    # Incoming aggregate surprisal, information content and width reduction are distinct.
    keys=[('A:O','O evidence'),('A:C','C evidence'),('A:I','I evidence'),('nonbinding:O','Nonbinding'),('uniform:0.2','Uniform cap')]
    data=[]
    for incoming,label in keys:
        case='sequence_A' if incoming.startswith('A:') else ('nonbinding' if incoming.startswith('nonbinding') else 'uniform_after_A')
        data.append(next(r for r in rows if r['case_id']==case and r['incoming_id']==incoming))
    info_rows = list(data)
    fig,axes=plt.subplots(1,2,figsize=(10,3.6),layout='constrained')
    x=list(range(len(data)));labels=[label for _,label in keys]
    axes[0].bar(x,[r['information']['aggregate_surprisal'] for r in data],color='#166a95',width=.58)
    axes[0].set(title='A. Incoming aggregate surprisal',ylabel='Nats',ylim=(0,1.85),xticks=x)
    axes[1].bar([v-.18 for v in x],[r['information']['information_content'] for r in data],width=.36,color='#166a95',label='Information content')
    axes[1].bar([v+.18 for v in x],[r['signed_width_reduction'] for r in data],width=.36,color='#bf5b26',label='Signed width reduction')
    axes[1].axhline(0,color='#555555',linewidth=.7)
    axes[1].set(title='B. Information and event resolution',ylabel='Dimensionless',ylim=(-1,1.1),xticks=x)
    axes[1].legend(loc='lower left',frameon=False,fontsize=8)
    for ax in axes:
        ax.set_xticklabels(labels,rotation=30,ha='right');ax.grid(axis='y',alpha=.15)
    save(fig,'fig02_information_and_resolution')
    fig,axes=plt.subplots(1,2,figsize=(10,3.5),layout='constrained')
    for ax,prefix,title in zip(axes,('sensitivity_A_q','sensitivity_B_q'),('A. Compatible pathway A','B. Complete pathway mismatch')):
        data=[r for r in rows if r['case_id'].startswith(prefix)]
        data=[r for r in data if r['stage']==max(s['stage'] for s in data if s['case_id']==r['case_id'])]
        data.sort(key=lambda r:float(r['case_id'].split('_q')[-1]));x=[float(r['case_id'].split('_q')[-1]) for r in data]
        for key in COLORS:
            ax.plot(x,[r['event'][key] for r in data],marker={'possibility':'o','necessity':'s','width':'x'}[key],
              linestyle='--' if key=='width' else '-',color=COLORS[key],label=key.capitalize(),linewidth=1.6)
        ax.set(title=title,xlabel='Synthetic disagreement grade q',ylabel='Normalized event value',ylim=(-.05,1.08));ax.grid(alpha=.2)
    axes[0].legend(loc='center left',frameon=False)
    save(fig,'fig03_compatibility_sensitivity')
    figuredata=[]
    for r,(_,label) in zip(info_rows,keys):
        figuredata.append({'label':label,'aggregate_surprisal':r['information']['aggregate_surprisal'],
                           'information_content':r['information']['information_content'],'signed_width_reduction':r['signed_width_reduction']})
    with (output/'information_plot_data.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(figuredata[0]));writer.writeheader();writer.writerows(figuredata)
    print(f'Wrote 3 figures in PNG/PDF/SVG to {output}')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--results',default='results');args=parser.parse_args();generate(args.results)
