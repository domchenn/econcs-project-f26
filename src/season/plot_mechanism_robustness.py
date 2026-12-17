"""Presentation-ready mechanism comparison across strengths and eta to .30."""
import csv
import os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'results/season/.matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
from matplotlib.patches import Patch

def read(name):
    with (ROOT/f'results/season/mechanism_robustness/{name}.csv').open() as f:return list(csv.DictReader(f))

def figures():
    eq=read('equilibria');thresholds=read('conditional_thresholds')
    palette={'CC':'#2878A5','CT':'#E8AF38','TC':'#B58AC0','TT':'#D2673A','CT;TC':'#75A56D','CC;TT':'#765A85','No pure':'#AAAAAA'}
    categories=sorted({r['pure_equilibria'] or 'No pure' for r in eq})
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,axes=plt.subplots(2,2,figsize=(12,7.2),sharex=True,sharey=True)
    for i,year in enumerate(('2019','2027')):
        for j,env in enumerate(('same','different')):
            grid=[[categories.index(r['pure_equilibria'] or 'No pure') for r in eq if r['mechanism']==year and r['environment']==env and int(r['strength_wins'])==s] for s in (25,35,43,50)]
            ax=axes[i,j]
            ax.imshow(grid,aspect='auto',origin='lower',extent=(-.0005,.3005,-.5,3.5),interpolation='nearest',cmap=ListedColormap([palette[c] for c in categories]),norm=BoundaryNorm([k-.5 for k in range(len(categories)+1)],len(categories)))
            ax.set_title(f'{"Modeled 2027" if year=="2027" else "2019"} | {env} conference')
            ax.set_yticks(range(4),[25,35,43,50]);ax.set_xticks([0,.05,.1,.15,.2,.25,.3])
    for ax in axes[:,0]:ax.set_ylabel('Matched competing strength level')
    for ax in axes[1]:ax.set_xlabel(r'Common draft-value weight $\eta$')
    fig.suptitle('Reform changes tanking incentives; it does not eliminate them in every case',fontsize=15)
    fig.legend(handles=[Patch(color=palette[c],label='{'+c.replace(';',', ')+'}' if ';' in c else c) for c in categories],loc='lower center',ncol=len(categories),bbox_to_anchor=(.5,.055),frameon=False)
    fig.text(.5,.02,'First letter = A; second = B. C = compete; T = tank. Braces list multiple pure Nash equilibria. Same physical outcomes across mechanisms.',ha='center',fontsize=9)
    fig.subplots_adjust(left=.08,right=.98,top=.88,bottom=.19,wspace=.12,hspace=.27)
    yield 'mechanism_robustness_equilibria',fig
    fig,axes=plt.subplots(1,2,figsize=(11,4.8),sharey=True)
    for ax,env in zip(axes,('same','different')):
        for offset,year,color in [(-.18,'2019','#2878A5'),(.18,'2027','#D2673A')]:
            gains=[float(next(r for r in thresholds if r['environment']==env and r['mechanism']==year and r['team']=='A' and r['opponent_action']=='C' and int(r['strength_wins'])==s)['draft_gain']) for s in (25,35,43,50)]
            bars=ax.bar([j+offset for j in range(4)],gains,width=.36,color=color,label='2019' if year=='2019' else 'Modeled 2027')
            for b in bars:
                v=b.get_height();ax.text(b.get_x()+b.get_width()/2,v+(.12 if v>=0 else -.12),f'{v:.2f}',ha='center',va='bottom' if v>=0 else 'top',fontsize=9)
        ax.axhline(0,color='#485463',linewidth=1)
        ax.set(title=env.capitalize()+' conference',xticks=range(4),xticklabels=[25,35,43,50],xlabel='Competing strength level',ylim=(-.8,9.1))
    axes[0].set_ylabel('Expected draft WS gained by A when tanking')
    axes[1].legend()
    fig.suptitle('Why choices change: the draft benefit from tanking becomes smaller',fontsize=15)
    fig.text(.5,.025,'A switches from C to T while B competes. Negative values mean tanking reduces expected draft production. Playoff sacrifices are also included in utility.',ha='center',fontsize=9)
    fig.subplots_adjust(top=.8,bottom=.18,left=.08,right=.98,wspace=.1)
    yield 'mechanism_robustness_draft_gains',fig

def main():
    for name,fig in figures():
        path=ROOT/f'figures/season/{name}.pdf';fig.savefig(path,bbox_inches='tight');plt.close(fig);print(path)
if __name__=='__main__':main()
