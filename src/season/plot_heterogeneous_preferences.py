"""Two-dimensional Nash maps with the previous equal-weight diagonal marked."""
import csv,json,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'results/season/.matplotlib'))
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
from matplotlib.patches import Patch

def figures():
    folder=ROOT/'results/season/heterogeneous_preferences'
    with (folder/'equilibrium_regions.csv').open() as f:rows=list(csv.DictReader(f))
    spec=json.loads((folder/'parameters.json').read_text());grid=spec['grid'];step=spec['eta_step']
    palette={'CC':'#2878A5','TT':'#D2673A','CT':'#E8AF38','TC':'#B58AC0','CC;TT':'#765A85','CT;TC':'#75A56D','':'#AAAAAA'}
    cats=sorted({r['pure_equilibria'] for r in rows})
    for sa,sb in spec['strength_pairs']:
        fig,axes=plt.subplots(2,2,figsize=(10.3,9),sharex=True,sharey=True)
        for i,year in enumerate(('2019','2027')):
            for j,env in enumerate(('same','different')):
                data=[[-1]*len(grid) for _ in grid]
                for r in rows:
                    if (int(r['strength_A']),int(r['strength_B']))!=(sa,sb) or r['mechanism']!=year or r['environment']!=env:continue
                    y=round(float(r['eta_B'])/step);lo=round(float(r['eta_A_start'])/step);hi=round(float(r['eta_A_stop'])/step)
                    data[y][lo:hi+1]=[cats.index(r['pure_equilibria'])]*(hi-lo+1)
                assert all(v>=0 for row in data for v in row)
                ax=axes[i,j];ax.imshow(data,origin='lower',extent=(-step/2,.3+step/2,-step/2,.3+step/2),interpolation='nearest',aspect='equal',cmap=ListedColormap([palette[c] for c in cats]),norm=BoundaryNorm([k-.5 for k in range(len(cats)+1)],len(cats)))
                ax.plot([0,.3],[0,.3],color='black',ls='--',lw=1.2)
                ax.set_title(f'{year if year=="2019" else "Modeled 2027"}: {env} conference')
                ax.set_xticks([0,.1,.2,.3]);ax.set_yticks([0,.1,.2,.3])
        for ax in axes[:,0]:ax.set_ylabel(r"Team B's draft-value weight $\eta_B$")
        for ax in axes[1]:ax.set_xlabel(r"Team A's draft-value weight $\eta_A$")
        fig.suptitle(f'Different preferences: A strength {sa}, B strength {sb}',fontsize=16)
        fig.legend(handles=[Patch(color=palette[c],label='{'+c.replace(';',', ')+'}' if ';' in c else c or 'No pure NE') for c in cats],loc='lower center',ncol=len(cats),bbox_to_anchor=(.5,.065),frameon=False)
        fig.text(.5,.025,'First letter = A; second = B. C = compete; T = tank. Dashed line: equal preferences (the previous analysis).',ha='center',fontsize=9)
        fig.text(.5,.005,'Braces list separate pure Nash equilibria. Both teams have assumed tanking win probability 20%.',ha='center',fontsize=9)
        fig.subplots_adjust(left=.1,right=.97,top=.91,bottom=.19,wspace=.17,hspace=.20)
        yield f'heterogeneous_preferences_A{sa}_B{sb}',fig

def main():
    for name,fig in figures():
        p=ROOT/f'figures/season/{name}.pdf';fig.savefig(p,bbox_inches='tight');plt.close(fig);print(p)
if __name__=='__main__':main()
