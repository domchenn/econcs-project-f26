import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/econcs-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .equilibrium_efficiency import ROOT,read
P='results/season/valuation_robustness/'
def main():
 curves=read(P+'valuation_curves.csv');eq=read(P+'equilibria.csv')
 fig,axs=plt.subplots(1,2,figsize=(12,4.6))
 labels={'raw':'Full sample raw','isotonic':'Full sample monotone','early':'2000–2010','modern':'2011–2022'}
 for k,label in labels.items():
  s=[r for r in curves if r['valuation']==k];axs[0].plot([int(r['pick']) for r in s],[float(r['value_ws']) for r in s],label=label)
 axs[0].set_xlabel('First-round pick');axs[0].set_ylabel('Mean first-four-season player WS');axs[0].legend(fontsize=8);axs[0].grid(alpha=.2)
 table=[]
 for k in labels:
  row=[]
  for year in ('2019','2027'):
   r=next(r for r in eq if r['valuation']==k and r['mechanism']==year and r['environment']=='same' and r['strength_A']==r['strength_B']=='43' and r['tank_probability']=='0.2' and r['eta']=='0.15')
   row.append(r['pure_equilibria'])
  table.append(row)
 axs[1].axis('off');t=axs[1].table(cellText=table,rowLabels=list(labels.values()),colLabels=['2019','Modeled 2027'],loc='center',cellLoc='center');t.auto_set_font_size(False);t.set_fontsize(10);t.scale(.8,2)
 axs[1].set_title('Same-conference 43/43\npT=.20; team eta=.15')
 fig.suptitle('Draft valuation changes can alter the equilibrium conclusion')
 fig.tight_layout();fig.savefig(ROOT/'figures/season/valuation_robustness.pdf');plt.close(fig)
if __name__=='__main__':main()
