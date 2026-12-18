"""Level-shape diagnostic on a common 30-pick mean."""
import os,csv
os.environ.setdefault('MPLCONFIGDIR','/tmp/econcs-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .equilibrium_efficiency import ROOT,read
P='results/season/valuation_robustness/'
def main():
 curves=read(P+'valuation_curves.csv');eq=read(P+'equilibria.csv')
 keys=('raw','modern','modern_mean_matched','raw_modern_level')
 labels=('Baseline','Modern','Modern, baseline mean','Baseline, modern mean')
 table=[];summary=[]
 for k,label in zip(keys,labels):
  pairs={}
  for r in eq:
   if r['valuation']==k and r['eta']=='0.15' and r['tank_probability']=='0.2':pairs.setdefault((r['environment'],r['strength_A'],r['strength_B']),{})[r['mechanism']]=r['pure_equilibria']
  for (env,a,b),years in sorted(pairs.items()):summary.append(dict(valuation=k,environment=env,strength_A=a,strength_B=b,eta=.15,tank_probability=.2,pure_2019=years['2019'],pure_2027=years['2027']))
  base=pairs['same','43','43'];n=sum(r['2019']=='TT' and r['2027']=='CC' for r in pairs.values());table.append([base['2019'],base['2027'],f'{n}/12'])
 with (ROOT/P/'level_shape_selected_equilibria.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
 fig,axs=plt.subplots(2,1,figsize=(10,8))
 for k,label in zip(keys,labels):
  rows=[r for r in curves if r['valuation']==k];axs[0].plot([int(r['pick']) for r in rows],[float(r['value_ws']) for r in rows],label=label,linestyle='--' if k in keys[2:] else '-')
 axs[0].set_xlabel('First-round pick');axs[0].set_ylabel('Expected first-four-season player WS');axs[0].legend(fontsize=9);axs[0].grid(alpha=.2)
 axs[1].axis('off');t=axs[1].table(cellText=table,rowLabels=labels,colLabels=['43/43 same: 2019','Modeled 2027','TT to CC: all pairs'],loc='center',cellLoc='center');t.auto_set_font_size(False);t.set_fontsize(9);t.scale(.8,1.8)
 axs[1].set_title('Common team eta=.15 and pT=.20; 12 pair/conference comparisons',fontsize=11)
 fig.suptitle('Matching average draft value does not restore the baseline result')
 fig.text(.5,.015,'Multiplicative mean matching over all30 picks. Diagnostic of valuation shape and level, not a causal historical-era estimate.',ha='center',fontsize=9)
 fig.tight_layout(rect=(.12,.04,1,.96));fig.savefig(ROOT/'figures/season/valuation_level_shape.pdf');plt.close(fig)
if __name__=='__main__':main()
