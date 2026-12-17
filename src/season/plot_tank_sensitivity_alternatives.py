"""Two simpler presentation views derived from existing sensitivity results."""
import csv
import os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'results/season/.matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

OUT=ROOT/'results/season/mechanism_tank_sensitivity'
def read(name):
    with (OUT/f'{name}.csv').open() as f:return list(csv.DictReader(f))

def figures():
    thresholds=read('conditional_thresholds');eq=read('equilibria')
    groups=[(sa,sb,env) for sa,sb in ((43,43),(35,43)) for env in ('same','different')]
    fig,axes=plt.subplots(2,2,figsize=(11.5,6.7),sharex=True,sharey=True)
    for ax,(sa,sb,env) in zip(axes.flat,groups):
        for j,pt in enumerate((.1,.2,.3)):
            limits=[]
            for year in ('2019','2027'):
                rows=[r for r in thresholds if int(r['strength_A'])==sa and int(r['strength_B'])==sb and r['environment']==env and float(r['tank_probability'])==pt and r['mechanism']==year]
                assert len(rows)==4 and all(float(r['draft_gain'])>0 and float(r['playoff_loss'])>0 for r in rows)
                limits.append(min(float(r['break_even_eta']) for r in rows))
            ax.plot(limits,[j,j],color='#AAB1BA',lw=3,zorder=1)
            for x,color in zip(limits,('#2878A5','#D2673A')):
                ax.scatter(x,j,color=color,s=90,zorder=2)
                ax.text(x,j-.15,f'{x:.3f}',ha='center',va='bottom',fontsize=10)
        ax.set_title(f'A={sa}, B={sb} | {env} conference',fontsize=12)
        ax.set_yticks(range(3),['10%','20%','30%']);ax.set_ylim(2.5,-.55)
        ax.set_xlim(0,.30);ax.set_xticks([0,.05,.1,.15,.2,.25,.3]);ax.grid(axis='x',alpha=.18)
        ax.spines[['top','right']].set_visible(False)
    for ax in axes[:,0]:ax.set_ylabel(r'Assumed tanking win probability $p_T$')
    for ax in axes[1]:ax.set_xlabel(r'Upper limit of $\eta$ where competing is dominant for both teams')
    fig.suptitle('Reform extends the range where both teams strictly prefer competing',fontsize=16,y=.99)
    fig.legend(handles=[Line2D([],[],marker='o',linestyle='',color=c,label=l,markersize=9) for c,l in [('#2878A5','2019'),('#D2673A','Modeled 2027')]],loc='lower center',bbox_to_anchor=(.5,.055),ncol=2,frameon=False)
    fig.text(.5,.025,'Below each dot: C is strictly better against either opponent action for both teams. At the dot: at least one comparison becomes indifferent.',ha='center',fontsize=9)
    fig.text(.5,.003,'Beyond a dot, this chart does not identify the equilibrium. Each limit is the minimum of four conditional payoff thresholds.',ha='center',fontsize=9)
    fig.subplots_adjust(left=.09,right=.98,bottom=.21,top=.88,wspace=.14,hspace=.38)
    yield 'mechanism_tank_sensitivity_dominance_limits',fig

    fig,ax=plt.subplots(figsize=(11.5,7.2));ax.axis('off')
    data=[]
    for sa,sb,env in groups:
        for pt in (.1,.2,.3):
            cells=[]
            for eta in (.15,.25,.30):
                vals={r['mechanism']:r['pure_equilibria'] for r in eq if int(r['strength_A'])==sa and int(r['strength_B'])==sb and r['environment']==env and float(r['tank_probability'])==pt and float(r['eta'])==eta}
                label=lambda v:'{'+v.replace(';',', ')+'}' if ';' in v else v
                cells.append(label(vals['2019'])+'  →  '+label(vals['2027']))
            data.append([f'{sa}/{sb}',env.capitalize(),f'{pt:.0%}']+cells)
    table=ax.table(cellText=data,colLabels=['A / B strength','Conference',r'$p_T$',r'$\eta=0.15$',r'$\eta=0.25$',r'$\eta=0.30$'],cellLoc='center',colWidths=[.14,.15,.08,.19,.23,.21],bbox=[0,.09,1,.83])
    table.auto_set_font_size(False);table.set_fontsize(11)
    for (row,col),cell in table.get_celld().items():
        cell.set_edgecolor('white');cell.set_linewidth(1.4)
        if row==0:cell.set_facecolor('#263B50');cell.set_text_props(color='white',weight='bold')
        else:
            cell.set_facecolor('#EDF2F6' if ((row-1)//3)%2==0 else '#F9FAFC')
            if col==3:cell.set_facecolor('#DEEEE3');cell.set_text_props(weight='bold')
    fig.suptitle('Selected Nash equilibria: 2019 → modeled 2027',fontsize=17,y=.98)
    fig.text(.5,.925,'At η = 0.15, every tested scenario changes from both tanking to both competing.',ha='center',fontsize=12)
    fig.text(.5,.055,'First letter = A; second = B. C = compete; T = tank. Braces list separate coexisting pure Nash equilibria.',ha='center',fontsize=10)
    fig.text(.5,.02,'Selected preference values only; the original detailed figure retains the full η grid.',ha='center',fontsize=10)
    fig.subplots_adjust(left=.03,right=.97,top=.9,bottom=.05)
    yield 'mechanism_tank_sensitivity_selected_equilibria',fig

def main():
    for name,fig in figures():
        path=ROOT/f'figures/season/{name}.pdf';fig.savefig(path,bbox_inches='tight');plt.close(fig);print(path)
if __name__=='__main__':main()
