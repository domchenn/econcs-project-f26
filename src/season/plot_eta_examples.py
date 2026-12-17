"""Illustrative preference values, not estimated team types or decision thresholds."""
import os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'results/season/.matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch

EXAMPLES=[
    (.02,'Playoff-focused example','A veteran-heavy roster placing high\npriority on this season\'s playoffs.','#2878A5'),
    (.10,'Flexible-planning example','A team assigning substantial value\nto both playoff and draft opportunities.','#887C65'),
    (.15,'Rebuilding-focused example','A team placing greater weight\non future draft production.','#C86B36'),
]

def figure():
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
    fig=plt.figure(figsize=(12,5.1),facecolor='white')
    fig.text(.06,.95,r'Interpreting $\eta$: hypothetical team priorities',fontsize=18,weight='bold')
    fig.text(.06,.89,'Examples illustrate assumed preferences; they are not estimates for actual NBA franchises.',fontsize=11,color='#485463')
    for x,(eta,title,story,color) in zip((.06,.37,.68),EXAMPLES):
        ax=fig.add_axes([x,.43,.28,.39]);ax.axis('off')
        ax.add_patch(FancyBboxPatch((.01,.01),.98,.97,boxstyle='round,pad=0.0,rounding_size=.035',transform=ax.transAxes,facecolor='#F5F7F9',edgecolor='#D8DEE5'))
        ax.text(.06,.83,title,color=color,weight='bold',fontsize=11)
        ax.text(.06,.60,rf'$\eta={eta:.2f}$',color=color,fontsize=22)
        ax.text(.06,.34,story,fontsize=10,linespacing=1.5)
        ax.text(.06,.09,'Illustrative value',fontsize=9,color='#697582')
    ax=fig.add_axes([.08,.20,.84,.15])
    cmap=LinearSegmentedColormap.from_list('preference',['#2878A5','#7C99A7','#BCA882','#C86B36'])
    ax.imshow([list(range(201))],extent=(0,.20,.38,.62),aspect='auto',cmap=cmap)
    for eta,_,_,color in EXAMPLES:
        ax.plot(eta,.50,'o',color=color,markeredgecolor='white',markeredgewidth=2,markersize=11)
        ax.text(eta,.84,f'{eta:.2f}',ha='center',fontsize=10)
    ax.set_xlim(0,.20);ax.set_ylim(0,1);ax.axis('off')
    fig.text(.08,.185,'More emphasis on current\nplayoff qualification',va='top',fontsize=10)
    fig.text(.92,.185,'More emphasis on future\ndraft production',ha='right',va='top',fontsize=10)
    fig.text(.06,.055,r'Displayed range: $0\leq\eta\leq0.20$, as examined in our experiments. It is not a restriction on $\eta$ or a set of estimated categories.',fontsize=9,color='#485463')
    fig.text(.06,.018,'Strength determines playoff prospects; eta measures preferences. Neither a team label nor eta alone determines whether tanking is optimal.',fontsize=9,color='#485463')
    return fig

def main():
    path=ROOT/'figures/season/eta_hypothetical_examples.pdf'
    path.parent.mkdir(parents=True,exist_ok=True)
    figure().savefig(path,bbox_inches='tight')
    print(path)
if __name__=='__main__':main()
