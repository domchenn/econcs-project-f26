"""Four payoff matrices: bold individual best responses, outline pure Nash cells."""
import csv
import os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'results/season/.matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

def figure():
    with (ROOT/'results/season/two_team/payoff_examples.csv').open() as f: rows=list(csv.DictReader(f))
    fig,axes=plt.subplots(2,2,figsize=(12,7))
    for row,(sa,sb) in enumerate(((43,43),(35,43))):
        for col,env in enumerate(('same','different')):
            ax=axes[row,col];subset={r['profile']:r for r in rows if r['environment']==env and int(r['strength_A'])==sa and int(r['strength_B'])==sb}
            for i,a in enumerate('CT'):
                for j,b in enumerate('CT'):
                    r=subset[a+b];nash=r['pure_nash']=='True'
                    ax.add_patch(Rectangle((j,i),1,1,facecolor='#EBF4EE' if nash else '#F4F6F8',edgecolor='#23834D' if nash else '#C3CBD4',linewidth=2.5 if nash else 1))
                    ax.text(j+.29,i+.5,f"{float(r['utility_A']):.4f}",ha='center',va='center',fontsize=13,fontweight='bold' if r['best_response_A']=='True' else 'normal')
                    ax.text(j+.5,i+.5,',',ha='center',va='center',fontsize=13)
                    ax.text(j+.71,i+.5,f"{float(r['utility_B']):.4f}",ha='center',va='center',fontsize=13,fontweight='bold' if r['best_response_B']=='True' else 'normal')
                    if nash:ax.text(j+.95,i+.12,'NE',ha='right',va='center',fontsize=9,color='#176038')
            ax.set_xlim(0,2);ax.set_ylim(2,0)
            ax.set_xticks([.5,1.5],['B: C','B: T']);ax.xaxis.tick_top()
            ax.set_yticks([.5,1.5],['A: C','A: T']);ax.tick_params(length=0,pad=7)
            for spine in ax.spines.values():spine.set_visible(False)
            ax.set_title(f'{env.capitalize()} conference | A={sa}, B={sb}',pad=28,fontsize=12)
    fig.suptitle(r'Worked payoff matrices: $\eta_A=\eta_B=0.10$',fontsize=17,y=.98)
    fig.text(.5,.055,'Each cell lists (utility A, utility B). Bold payoff = best response; green outline and NE = pure Nash equilibrium.',ha='center',fontsize=10)
    fig.text(.5,.02,'C = compete; T = tank. Strength labels set background win probabilities. Utility = playoff probability + 0.10 × expected draft WS.',ha='center',fontsize=9)
    fig.subplots_adjust(left=.09,right=.98,top=.82,bottom=.14,hspace=.6,wspace=.28)
    return fig

def main():
    fig=figure();path=ROOT/'figures/season/two_team_payoff_examples.pdf';fig.savefig(path,bbox_inches='tight');print(path)
if __name__=='__main__':main()
