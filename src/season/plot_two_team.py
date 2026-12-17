"""PDF figures for joint-season outcomes and the equal-preference equilibrium grid."""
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
    with (ROOT/f'results/season/two_team/{name}.csv').open() as f: return list(csv.DictReader(f))

def figures():
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    eq=read('equilibria'); thresholds=read('conditional_thresholds');picks=read('pick_distributions')
    strengths=[25,35,43,50]; envs=['same','different']
    categories=sorted({r['pure_equilibria'] or 'No pure' for r in eq})
    palette={'CC':'#2878A5','CT':'#E8AF38','TC':'#9A70B8','TT':'#D2673A','CT;TC':'#75A56D','CC;TT':'#765A85','No pure':'#AAAAAA'}
    colors=[palette[c] for c in categories]
    labels={c:('{' + c.replace(';', ', ') + '}') if ';' in c else c for c in categories}
    fig,axes=plt.subplots(1,2,figsize=(12,4.9),sharey=True)
    for ax,env in zip(axes,envs):
        grid=[[categories.index(r['pure_equilibria'] or 'No pure') for r in eq if r['environment']==env and int(r['strength_wins'])==s] for s in strengths]
        ax.imshow(grid,aspect='auto',origin='lower',extent=(-.0005,.2005,-.5,3.5),cmap=ListedColormap(colors),norm=BoundaryNorm([i-.5 for i in range(len(categories)+1)],len(categories)),interpolation='nearest')
        ax.set(title=f'{env.capitalize()} conference: {4 if env=="same" else 2} shared games',xlabel=r'Draft-value weight $\eta$ (same for both teams)')
        ax.set_yticks(range(4),strengths)
    axes[0].set_ylabel('Matched competing strength level\n(background win probability = level/82)')
    fig.suptitle('Two-team pure-strategy Nash equilibria',fontsize=16)
    fig.legend(handles=[Patch(color=palette[c],label=labels[c]) for c in categories],loc='lower center',ncol=len(categories),bbox_to_anchor=(.5,.095),frameon=False)
    fig.text(.5,.065,'First letter = Team A; second letter = Team B. C = compete; T = tank.',ha='center',fontsize=10)
    fig.text(.5,.02,'Braces list coexisting pure Nash equilibria. Interior mixed equilibria are reported separately.',ha='center',fontsize=9)
    fig.subplots_adjust(left=.09,right=.98,bottom=.31,top=.80,wspace=.1)
    yield 'two_team_equilibria',fig
    fig,axes=plt.subplots(1,2,figsize=(12,4.7),sharey=True)
    for ax,env in zip(axes,envs):
        for team,color in [('A','#2878A5'),('B','#D2673A')]:
            for opp,style in [('C','-'),('T','--')]:
                rows=[r for r in thresholds if r['environment']==env and r['team']==team and r['opponent_action']==opp]
                ax.plot([int(r['strength_wins']) for r in rows],[float(r['break_even_eta']) for r in rows],marker='o',linestyle=style,color=color,label=f'{team}, opponent {opp}')
        ax.set(title=env.capitalize()+' conference',xlabel='Competing strength label',xticks=strengths)
        ax.grid(alpha=.2)
    axes[0].set_ylabel(r'Conditional break-even $\eta_i$')
    axes[1].legend(fontsize=9)
    fig.suptitle('When does tanking become a best response?',fontsize=16)
    fig.text(.07,.02,'Positive draft gains in all tested cells: tank above each threshold, compete below. Same-conference team curves coincide.',fontsize=9)
    fig.subplots_adjust(bottom=.18,top=.8)
    yield 'two_team_thresholds',fig
    fig,axes=plt.subplots(2,2,figsize=(12,7),sharex=True,sharey=True)
    colors=['#2878A5','#58A88E','#E8AF38','#D2673A']
    for col,env in enumerate(envs):
        for row,team in enumerate('AB'):
            ax=axes[row,col]
            for j,(profile,color) in enumerate(zip(('CC','CT','TC','TT'),colors)):
                rs=[r for r in picks if r['environment']==env and int(r['strength_wins'])==43 and r['team']==team and r['profile']==profile]
                ax.bar([int(r['pick'])+(j-1.5)*.20 for r in rs],[100*float(r['probability']) for r in rs],width=.20,color=color,label=profile)
            ax.set_title(f'{env.capitalize()} conference, team {team}')
            ax.axvline(14.5,color='gray',linestyle='--',linewidth=.7)
            ax.set_xticks([1,5,10,14,20,25,30]);ax.set_ylim(0,50)
    axes[0,0].set_ylabel('Pick probability (%)');axes[1,0].set_ylabel('Pick probability (%)')
    for ax in axes[1]: ax.set_xlabel('First-round pick')
    axes[0,1].legend(ncol=4,fontsize=9)
    fig.suptitle('Joint strategic choices change draft exposure: 43-win strength',fontsize=15)
    fig.text(.07,.02,'Each profile is ordered (A, B). Both teams have p_T=20%. Distributions average over joint records and consistent Play-In outcomes.',fontsize=9)
    fig.subplots_adjust(bottom=.12,top=.87,hspace=.3)
    yield 'two_team_pick_distributions',fig

def main():
    out=ROOT/'figures/season';out.mkdir(parents=True,exist_ok=True)
    for name,fig in figures():
        fig.savefig(out/f'{name}.pdf',bbox_inches='tight')
        plt.close(fig)
        print(out/f'{name}.pdf')
if __name__=='__main__': main()
