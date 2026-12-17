"""Plot individual dominance separately from Nash equilibria."""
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

def figure():
    with (ROOT/'results/season/two_team/dominant_strategies.csv').open() as f: rows=list(csv.DictReader(f))
    settings=[('strict_C','C strictly dominant','#2878A5'),('opponent_dependent','Depends on opponent','#B8BEC5'),('strict_T','T strictly dominant','#D2673A'),('weak_C','C weakly dominant','#8BC5E6'),('weak_T','T weakly dominant','#E9B193'),('indifferent','Indifferent against both','#EEE8B2')]
    present={r['classification'] for r in rows};settings=[s for s in settings if s[0] in present]
    ids={s[0]:i for i,s in enumerate(settings)}
    fig,axes=plt.subplots(2,2,figsize=(12,7),sharex=True,sharey=True)
    for col,env in enumerate(('same','different')):
        for row,team in enumerate('AB'):
            grid=[[ids[r['classification']] for r in rows if r['environment']==env and r['team']==team and int(r['strength_wins'])==strength] for strength in (25,35,43,50)]
            ax=axes[row,col]
            ax.imshow(grid,aspect='auto',origin='lower',extent=(-.0005,.2005,-.5,3.5),interpolation='nearest',cmap=ListedColormap([s[2] for s in settings]),norm=BoundaryNorm([i-.5 for i in range(len(settings)+1)],len(settings)))
            ax.set_title(f'{env.capitalize()} conference, Team {team}')
            ax.set_yticks(range(4),[25,35,43,50])
    for ax in axes[:,0]: ax.set_ylabel('Competing strength level')
    for ax in axes[1]: ax.set_xlabel(r'Own draft-value weight $\eta_i$')
    fig.suptitle('Dominant strategies: compare payoffs against BOTH opponent actions',fontsize=15)
    fig.legend(handles=[Patch(color=c,label=label) for _,label,c in settings],loc='lower center',bbox_to_anchor=(.5,.05),ncol=3,frameon=False)
    fig.text(.5,.02,'C = compete; T = tank. Gray: neither action dominates. Grid uses equal preference weights; exact boundary cases are documented separately.',ha='center',fontsize=9)
    fig.subplots_adjust(top=.88,bottom=.19,hspace=.28,wspace=.12)
    return fig

def main():
    fig=figure();out=ROOT/'figures/season/two_team_dominant_strategies.pdf';fig.savefig(out,bbox_inches='tight');print(out)
if __name__=='__main__':main()
