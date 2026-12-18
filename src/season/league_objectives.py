"""Matched-scenario league policy scores, with equilibrium-selection bounds."""
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/econcs-matplotlib')
import csv,json
from collections import defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .equilibrium_efficiency import ROOT,read
OUT=ROOT/'results/season/league_objectives'
KEY=('environment','strength_A','strength_B','tank_probability','eta_A','eta_B')
def main():
 OUT.mkdir(exist_ok=True)
 groups=defaultdict(lambda:defaultdict(list)); scales=defaultdict(float)
 for r in read('results/season/equilibrium_efficiency/profiles.csv'):
  k=tuple(r[x] for x in KEY);scales[k]=max(scales[k],float(r['weak_target_mean_draft_ws']))
 for r in read('results/season/equilibrium_efficiency/equilibria.csv'):
  groups[tuple(r[x] for x in KEY)][r['mechanism']].append(r)
 rows=[]
 for k,years in sorted(groups.items()):
  assert set(years)=={'2019','2027'}
  # Selected priorities keep outputs manageable; all physical scenarios retained.
  if (float(k[-2]),float(k[-1])) not in ((.05,.05),(.115,.115),(.15,.15),(.25,.25),(.05,.15),(.15,.05),(.1,.25),(.25,.1)):continue
  for j in range(101):
   weight=j/100;bounds={}
   for year,eq in years.items():
    scores=[weight*float(r['expected_competing_teams'])/2+(1-weight)*float(r['weak_target_mean_draft_ws'])/scales[k] for r in eq]
    bounds[year]=(min(scores),max(scores))
   a,b=bounds['2019'],bounds['2027'];lo=b[0]-a[1];hi=b[1]-a[0]
   ranking='2027 robustly higher' if lo>1e-9 else '2019 robustly higher' if hi< -1e-9 else 'equal' if abs(lo)<1e-9 and abs(hi)<1e-9 else 'selection dependent or tied'
   rows.append(dict(zip(KEY,k))|dict(competition_weight=weight,assistance_scale_ws=scales[k],score_2019_min=a[0],score_2019_max=a[1],score_2027_min=b[0],score_2027_max=b[1],difference_min=lo,difference_max=hi,ranking=ranking))
 with (OUT/'matched_scores.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 fig,axs=plt.subplots(1,2,figsize=(11,4),sharey=True)
 for ax,eta in zip(axs,(.15,.25)):
  sel=[r for r in rows if r['environment']=='same' and r['strength_A']==r['strength_B']=='43' and float(r['tank_probability'])==.2 and float(r['eta_A'])==float(r['eta_B'])==eta]
  x=[r['competition_weight'] for r in sel]
  for year,c in (('2019','#d16536'),('2027','#277da8')):
   low=[r[f'score_{year}_min'] for r in sel];high=[r[f'score_{year}_max'] for r in sel]
   ax.plot(x,low,color=c,label=year if year=='2019' else 'Modeled 2027');ax.plot(x,high,color=c);ax.fill_between(x,low,high,color=c,alpha=.2)
  ax.set_title(f'Team preferences eta A = eta B = {eta}');ax.set_xlabel('League weight on competition (lambda)');ax.grid(alpha=.2)
 axs[0].set_ylabel('Illustrative league policy score');axs[0].legend()
 fig.suptitle('Matched competition versus draft assistance: same-conference 43/43')
 fig.text(.5,.01,'Bands retain all returned pure and interior mixed Nash. Assistance uses equal-pair mean WS; scores are assumed policy criteria.',ha='center',fontsize=8)
 fig.tight_layout(rect=(0,.06,1,.92));fig.savefig(ROOT/'figures/season/league_objective_weights.pdf');plt.close(fig)
 (OUT/'validation.json').write_text(json.dumps(dict(passed=True,score_rows=len(rows),definition='lambda*C/2+(1-lambda)*D/S; S=max assistance across both rules and all four profiles in the same physical scenario',scope='Selected team preferences, all 40 saved mechanism-specific physical games. All returned pure and strict interior mixed Nash; boundary mixed continua omitted.'),indent=2)+'\n')
 for eta in (.15,.25):
  sel=[r for r in rows if r['environment']=='same' and r['strength_A']==r['strength_B']=='43' and float(r['tank_probability'])==.2 and float(r['eta_A'])==float(r['eta_B'])==eta]
  print(eta,{label:[r['competition_weight'] for r in sel if r['ranking']==label][:1] for label in set(r['ranking'] for r in sel)})
if __name__=='__main__':main()
