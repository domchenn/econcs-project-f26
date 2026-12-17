"""Matched-mechanism PDF summaries; physical playoff probabilities are unchanged."""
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
    with (ROOT/f'results/season/mechanism_comparison/{name}.csv').open() as f:return list(csv.DictReader(f))

def figures():
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    eq=read('equilibria');thresholds=read('conditional_thresholds');actions=read('action_outcomes')
    categories=sorted({r['pure_equilibria'] or 'No pure' for r in eq})
    palette={'CC':'#2878A5','CT':'#E8AF38','TC':'#9A70B8','TT':'#D2673A','CT;TC':'#75A56D','CC;TT':'#765A85','No pure':'#AAAAAA'}
    fig,axes=plt.subplots(1,2,figsize=(12,4.2),sharey=True)
    for ax,env in zip(axes,('same','different')):
        grid=[[categories.index(r['pure_equilibria'] or 'No pure') for r in eq if r['environment']==env and r['mechanism']==year] for year in ('2019','2027')]
        ax.imshow(grid,origin='lower',extent=(-.0005,.2005,-.5,1.5),aspect='auto',interpolation='nearest',cmap=ListedColormap([palette[c] for c in categories]),norm=BoundaryNorm([i-.5 for i in range(len(categories)+1)],len(categories)))
        ax.set(title=env.capitalize()+' conference',xlabel=r'Common draft-value weight $\eta$')
        ax.set_yticks([0,1],['2019','Modeled 2027'])
    fig.suptitle('Matched 43/43 teams: how the lottery changes Nash equilibria',fontsize=15)
    fig.legend(handles=[Patch(color=palette[c],label='{'+c.replace(';',', ')+'}' if ';' in c else c) for c in categories],loc='lower center',bbox_to_anchor=(.5,.09),ncol=len(categories),frameon=False)
    fig.text(.5,.045,'First letter = Team A; second = Team B. C = compete; T = tank. Braces list coexisting pure Nash equilibria.',ha='center',fontsize=9)
    fig.text(.5,.01,'Records, Play-In paths and preferences are matched. Modeled 2027 uses nonbinding history restrictions and the existing pick-floor procedure.',ha='center',fontsize=9)
    fig.subplots_adjust(left=.13,right=.98,top=.78,bottom=.32,wspace=.08)
    yield 'mechanism_comparison_equilibria',fig
    fig,axes=plt.subplots(1,2,figsize=(12,4.8),sharey=True)
    for ax,env in zip(axes,('same','different')):
        labels=[];series={y:[] for y in ('2019','2027')}
        for team in 'AB':
            for opponent in 'CT':
                labels.append(f'{team}, opponent {opponent}')
                for year in series:
                    r=next(r for r in thresholds if r['environment']==env and r['mechanism']==year and r['team']==team and r['opponent_action']==opponent)
                    series[year].append(float(r['break_even_eta']))
        for offset,(year,color) in zip((-.18,.18),(('2019','#2878A5'),('2027','#D2673A'))):
            bars=ax.bar([i+offset for i in range(4)],series[year],width=.36,color=color,label='2019' if year=='2019' else 'Modeled 2027')
            for b in bars:ax.text(b.get_x()+b.get_width()/2,b.get_height()+.004,f'{b.get_height():.3f}',ha='center',fontsize=8)
        ax.axhline(.20,color='gray',linestyle='--',linewidth=1,label='Upper end of tested eta grid')
        ax.set(title=env.capitalize()+' conference',xticks=range(4),xticklabels=labels,ylim=(0,.31))
        ax.tick_params(axis='x',labelsize=9);ax.grid(axis='y',alpha=.15)
    axes[0].set_ylabel(r'Conditional break-even $\eta_i$');axes[1].legend(fontsize=8)
    fig.suptitle('Tanking requires a larger draft-value weight in these matched cases',fontsize=15)
    fig.text(.5,.02,'All displayed draft gains are positive: tank above the threshold; compete below. Values above .20 are analytic thresholds, not additional grid experiments.',ha='center',fontsize=9)
    fig.subplots_adjust(left=.08,right=.98,top=.8,bottom=.19,wspace=.12)
    yield 'mechanism_comparison_thresholds',fig
    fig,axes=plt.subplots(2,2,figsize=(12,7),sharey=True)
    for col,env in enumerate(('same','different')):
        for i,team in enumerate('AB'):
            ax=axes[i,col]
            for offset,year,color in [(-.18,'2019','#2878A5'),(.18,'2027','#D2673A')]:
                vals=[float(next(r for r in actions if r['environment']==env and r['team']==team and r['profile']==p and r['mechanism']==year)['expected_draft_ws']) for p in ('CC','CT','TC','TT')]
                ax.bar([j+offset for j in range(4)],vals,width=.36,color=color,label='2019' if year=='2019' else 'Modeled 2027')
            ax.set(title=f'{env.capitalize()} conference, Team {team}',xticks=range(4),xticklabels=['CC','CT','TC','TT'],ylim=(0,16))
    for ax in axes[:,0]:ax.set_ylabel('Expected four-year draft player WS')
    axes[0,1].legend()
    fig.suptitle('The lottery changes draft rewards while playoff opportunities stay fixed',fontsize=15)
    fig.text(.5,.025,'Profile order is (A, B). Both teams have 43/82 competing strength and .20 tanking probability. All historical player values are unchanged.',ha='center',fontsize=9)
    fig.subplots_adjust(top=.87,bottom=.11,hspace=.32,wspace=.12)
    yield 'mechanism_comparison_draft_rewards',fig

def main():
    for name,fig in figures():
        p=ROOT/f'figures/season/{name}.pdf';fig.savefig(p,bbox_inches='tight');plt.close(fig);print(p)
if __name__=='__main__':main()
