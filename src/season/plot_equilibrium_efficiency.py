"""PDF-only summaries of efficiency and separate league objectives."""
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/econcs-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .equilibrium_efficiency import ROOT,read
OUT=ROOT/'figures/season'
def main():
 rows=read('results/season/equilibrium_efficiency/equilibria.csv')
 colors={'2019':'#d16536','2027':'#277da8'}
 fig,axes=plt.subplots(2,2,figsize=(11,7),sharex=True)
 for j,year in enumerate(('2019','2027')):
  rs=[r for r in rows if r['environment']=='same' and r['strength_A']==r['strength_B']=='43' and r['tank_probability']=='0.2' and r['mechanism']==year and r['eta_A']==r['eta_B']]
  for mixed,marker in ((False,'o'),(True,'x')):
   sel=[r for r in rs if (r['equilibrium']=='interior_mixed')==mixed]
   for i,field in enumerate(('team_sum_gap','expected_competing_teams')):
    axes[i,j].scatter([float(r['eta_A']) for r in sel],[float(r[field]) for r in sel],s=9,marker=marker,color=colors[year],alpha=.75,label='Interior mixed Nash' if mixed else 'Pure Nash (all)')
  axes[0,j].set_title('2019' if year=='2019' else 'Modeled 2027')
  axes[1,j].set_xlabel('Common draft-value weight eta')
  for ax in axes[:,j]:ax.grid(alpha=.2);ax.set_axisbelow(True)
 axes[0,0].set_ylabel('Best team sum minus Nash team sum\n(utility units)')
 axes[1,0].set_ylabel('Expected number competing\n(out of two strategic teams)')
 axes[0,0].legend(fontsize=8)
 fig.suptitle('Team efficiency and competition answer different questions\nSame-conference 43/43; tanking win probability 20%')
 fig.text(.5,.015,'Each marker is a Nash outcome; multiple equilibria are retained. Boundary mixed continua are omitted.',ha='center',fontsize=9)
 fig.tight_layout(rect=(0,.04,1,.92));fig.savefig(OUT/'equilibrium_efficiency.pdf');plt.close(fig)
 allocation=read('results/season/equilibrium_efficiency/conditional_allocations.csv')
 fig,axes=plt.subplots(1,2,figsize=(10,4))
 for j,field in enumerate(('expected_draft_ws','first_pick_probability')):
  vals=[sum(float(r[field]) for r in allocation if r['mechanism']==year and r['bottom_three']=='True')/3 for year in ('2019','2027')]
  if j:vals=[v*100 for v in vals]
  axes[j].bar(['2019','Modeled 2027'],vals,color=list(colors.values()),width=.6)
  for x,y in enumerate(vals):axes[j].text(x,y,f'{y:.2f}'+('%' if j else ''),ha='center',va='bottom')
  axes[j].set_ylim(0,max(vals)*1.2);axes[j].set_ylabel('Expected draft player WS' if not j else 'First-pick probability (%)')
 fig.suptitle('Less draft assistance to bottom-three record positions')
 fig.text(.5,.015,'Conditional lottery rows, not equilibrium outcomes or future competitive balance. Raw 30-pick valuation baseline.',ha='center',fontsize=8)
 fig.tight_layout(rect=(0,.05,1,.92));fig.savefig(OUT/'league_draft_assistance.pdf');plt.close(fig)
if __name__=='__main__':main()
