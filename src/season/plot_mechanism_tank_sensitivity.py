"""Compare pure equilibria across tanking probabilities without changing old plots."""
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

PALETTE={'CC':'#2878A5','CT':'#E8AF38','TC':'#B58AC0','TT':'#D2673A','CT;TC':'#75A56D','CC;TT':'#765A85','No pure':'#AAAAAA'}

def figure():
    with (ROOT/'results/season/mechanism_tank_sensitivity/equilibria.csv').open() as f:rows=list(csv.DictReader(f))
    categories=sorted({r['pure_equilibria'] or 'No pure' for r in rows})
    lookup={(r['environment'],int(r['strength_A']),int(r['strength_B']),float(r['tank_probability']),r['mechanism'],float(r['eta'])):r['pure_equilibria'] or 'No pure' for r in rows}
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,axes=plt.subplots(2,2,figsize=(12,7.8),sharex=True,sharey=True)
    ordering=[(pt,year) for pt in (.1,.2,.3) for year in ('2019','2027')]
    for i,(sa,sb) in enumerate(((43,43),(35,43))):
        for j,env in enumerate(('same','different')):
            ax=axes[i,j]
            grid=[[categories.index(lookup[env,sa,sb,pt,year,k/1000]) for k in range(301)] for pt,year in ordering]
            ax.imshow(grid,aspect='auto',origin='upper',extent=(-.0005,.3005,5.5,-.5),interpolation='nearest',cmap=ListedColormap([PALETTE[c] for c in categories]),norm=BoundaryNorm([k-.5 for k in range(len(categories)+1)],len(categories)))
            ax.set_yticks(range(6),[f'{pt:.0%} | {year}' for pt,year in ordering])
            ax.set_xticks([0,.05,.1,.15,.2,.25,.3])
            ax.set_title(f'A={sa}, B={sb} | {env} conference')
            for y in (1.5,3.5):ax.axhline(y,color='white',linewidth=2)
    for ax in axes[:,0]:ax.set_ylabel('Tanking win probability | lottery mechanism')
    for ax in axes[1]:ax.set_xlabel(r'Common draft-value weight $\eta$')
    fig.suptitle('Does the reform finding survive different assumed tanking effects?',fontsize=15)
    fig.legend(handles=[Patch(color=PALETTE[c],label='{'+c.replace(';',', ')+'}' if ';' in c else c) for c in categories],loc='lower center',ncol=len(categories),bbox_to_anchor=(.5,.045),frameon=False)
    fig.text(.5,.015,'First letter = A; second = B. C = compete; T = tank. Braces list multiple pure Nash equilibria. Both teams share the stated p_T.',ha='center',fontsize=9)
    fig.subplots_adjust(left=.14,right=.98,top=.89,bottom=.18,wspace=.13,hspace=.28)
    return fig

def main():
    fig=figure();path=ROOT/'figures/season/mechanism_tank_sensitivity_equilibria.pdf'
    fig.savefig(path,bbox_inches='tight');plt.close(fig);print(path)
if __name__=='__main__':main()
