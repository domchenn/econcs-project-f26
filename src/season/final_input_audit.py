"""Independent raw-data reconstruction and pickwise incentive decomposition."""
import csv,json,hashlib,os
from collections import defaultdict,Counter
from .equilibrium_efficiency import ROOT,read
OUT=ROOT/'results/season/final_input_audit'
def write(name,rows):
 with (OUT/(name+'.csv')).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 OUT.mkdir(exist_ok=True)
 draft=read('level1/data/raw/draft_history.csv');stats=read('level1/data/raw/player_advanced.csv');saved=read('level1/data/processed/historical_draft_values.csv')
 seasons=defaultdict(list)
 for r in stats:
  if r['lg']=='NBA':seasons[r['player_id'],int(r['season'])].append(r)
 selected=[r for r in draft if r['lg']=='NBA' and 2000<=int(r['season'])<=2022 and 1<=int(r['overall_pick'])<=30]
 assert len({(r['season'],r['overall_pick']) for r in selected})==len(selected)
 lookup={(int(r['year']),int(r['pick'])):r for r in saved};recon=[];missing=[];aggregate=0;fallback=0;zero=0
 for r in selected:
  year=int(r['season']);pick=int(r['overall_pick']);pid=r['player_id'];total=0
  for y in range(year+1,year+5):
   rows=seasons.get((pid,y),[])
   if not rows:zero+=1;missing.append(dict(draft_year=year,pick=pick,player_id=pid,season=y));continue
   ag=[q for q in rows if q['team']=='TOT' or (q['team'].endswith('TM') and q['team'][:-2].isdigit())]
   assert len(ag)<=1
   if ag:total+=float(ag[0]['ws']);aggregate+=1
   else:
    assert len({q['team'] for q in rows})==len(rows)
    total+=sum(float(q['ws']) for q in rows);fallback+=int(len(rows)>1)
  original=float(lookup[year,pick]['player_ws']);assert abs(total-original)<1e-10
  recon.append(dict(year=year,pick=pick,player_id=pid,reconstructed_ws=total,saved_ws=original,error=total-original))
 assert len(recon)==len(saved)
 absent=[dict(year=y,pick=p) for y in range(2000,2023) for p in range(1,31) if (y,p) not in lookup]
 write('reconstructed_players',recon)
 if absent:write('absent_draft_positions',absent)
 if missing:write('zero_appearance_seasons',missing)
 counts=[dict(season=y,raw_nba_player_seasons=sum(yy==y for _,yy in seasons)) for y in range(2001,2027)];write('season_coverage',counts)
 curves=defaultdict(dict)
 for r in read('results/season/valuation_robustness/valuation_curves.csv'):curves[r['valuation']][int(r['pick'])]=float(r['value_ws'])
 picks={}
 for study in ('mechanism_robustness','mechanism_tank_sensitivity'):
  for r in read(f'results/season/{study}/pick_distributions.csv'):
   sa=int(r.get('strength_A',r.get('strength_wins')));sb=int(r.get('strength_B',r.get('strength_wins')))
   if r['environment']=='same' and sa==sb and sa in (25,43) and float(r.get('tank_probability',.2))==.2 and r['team']=='A':picks[sa,r['mechanism'],r['profile'],int(r['pick'])]=float(r['probability'])
 detailed=[];bands=[]
 for strength in (25,43):
  for year in ('2019','2027'):
   for opp in 'CT':
    for curve in ('raw','modern','modern_mean_matched'):
     rows=[]
     for p in range(1,31):
      change=picks[strength,year,'T'+opp,p]-picks[strength,year,'C'+opp,p]
      rows.append(dict(strength=strength,mechanism=year,opponent=opp,valuation=curve,pick=p,probability_change=change,value_ws=curves[curve][p],draft_gain_contribution=change*curves[curve][p],change_vs_baseline=change*(curves[curve][p]-curves['raw'][p])))
     assert abs(sum(r['probability_change'] for r in rows))<1e-7
     detailed+=rows
     for a,b in ((1,4),(5,10),(11,16),(17,30)):
      band=[r for r in rows if a<=r['pick']<=b];bands.append(dict(strength=strength,mechanism=year,opponent=opp,valuation=curve,pick_band=f'{a}-{b}',draft_gain_contribution=sum(r['draft_gain_contribution'] for r in band),change_vs_baseline=sum(r['change_vs_baseline'] for r in band)))
 write('pickwise_draft_gain',detailed);write('band_draft_gain',bands)
 # Independently match each decomposition sum to saved reward differences.
 outcomes=read('results/season/valuation_robustness/action_outcomes.csv')
 for strength in (25,43):
  for year in ('2019','2027'):
   for opp in 'CT':
    for curve in ('raw','modern','modern_mean_matched'):
     sel={r['profile']:float(r['expected_draft_ws']) for r in outcomes if r['environment']=='same' and int(r['strength_A'])==int(r['strength_B'])==strength and float(r['tank_probability'])==.2 and r['mechanism']==year and r['team']=='A' and r['valuation']==curve}
     total=sum(r['draft_gain_contribution'] for r in detailed if r['strength']==strength and r['mechanism']==year and r['opponent']==opp and r['valuation']==curve)
     assert abs(total-(sel['T'+opp]-sel['C'+opp]))<1e-9
 os.environ.setdefault('MPLCONFIGDIR','/tmp/econcs-matplotlib')
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 fig,axs=plt.subplots(1,2,figsize=(11,4))
 for ax,strength in zip(axs,(25,43)):
  for j,(year,curve,label) in enumerate([('2019','raw','2019 baseline'),('2019','modern','2019 modern'),('2027','raw','2027 baseline'),('2027','modern','2027 modern')]):
   s=[r for r in bands if r['strength']==strength and r['mechanism']==year and r['valuation']==curve and r['opponent']=='C'];ax.bar([i+(j-1.5)*.19 for i in range(4)],[r['draft_gain_contribution'] for r in s],width=.19,label=label)
  ax.axhline(0,color='black',lw=.8);ax.set_xticks(range(4),['1–4','5–10','11–16','17–30']);ax.set_title(f'Same-conference {strength}/{strength}');ax.set_xlabel('Pick band');ax.grid(axis='y',alpha=.2)
 axs[0].set_ylabel('Contribution to tanking draft gain (WS)');axs[0].legend(fontsize=8)
 fig.suptitle('Which picks change the incentive? A switches C to T while B competes')
 fig.tight_layout();fig.savefig(ROOT/'figures/season/valuation_gain_decomposition.pdf');plt.close(fig)
 summary=dict(passed=True,reconstructed_observations=len(recon),expected_rectangular_positions=690,absent_positions=absent,zero_appearance_player_seasons=zero,aggregate_rows_used=aggregate,multi_team_sum_fallbacks=fallback,max_reconstruction_error=max(abs(r['error']) for r in recon),decomposition_checks=24,scope='Internal reconstruction from saved raw data; absent appearance is zero by assumption, not externally verified nonappearance; season coverage does not prove source completeness')
 paths=['level1/data/raw/draft_history.csv','level1/data/raw/player_advanced.csv','level1/data/processed/historical_draft_values.csv','src/season/final_input_audit.py'];summary['provenance']=[dict(path=p,sha256=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()) for p in paths]
 (OUT/'validation.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps({k:v for k,v in summary.items() if k!='provenance'},indent=2))
if __name__=='__main__':main()
