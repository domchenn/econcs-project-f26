"""Strength and preference robustness without overwriting the 43/43 comparison."""
import csv
import hashlib
import json
from pathlib import Path
from .mechanism_comparison import PairedExposure,CATEGORIES
from .two_team import ACTIONS,joint_records,solve
from .dominant_strategies import classify
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/season/mechanism_robustness'

def read(path):
    with (ROOT/path).open() as f:return list(csv.DictReader(f))

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    spec=json.loads((ROOT/'config/season/mechanism_robustness.json').read_text())
    config=json.loads((ROOT/'config/season/two_team.json').read_text())
    forecast=json.loads((ROOT/'config/season/warriors_preseason.json').read_text())
    grid=[round(spec['eta_start']+i*spec['eta_step'],6) for i in range(round((spec['eta_stop']-spec['eta_start'])/spec['eta_step'])+1)]
    matrices={y:[[float(v) for v in row.values()] for row in read(f'results/lottery_{y}_exact.csv')] for y in ('2019','2027')}
    assert all(abs(sum(row)-1)<1e-7 for m in matrices.values() for row in m)
    for lo,hi in ((0,3),(3,10),(10,14),(14,16)):
        assert all(max(abs(a-b) for a,b in zip(matrices['2027'][lo],row))<1e-8 for row in matrices['2027'][lo:hi])
    val={int(r['pick']):float(r['d_p']) for r in read('data/processed/season/draft_pick_values.csv')};values=[val[p] for p in range(1,31)]
    original={(r['environment'],int(r['strength_wins']),r['profile'],r['team']):r for r in read('results/season/two_team/action_outcomes.csv')}
    old43={(r['environment'],r['mechanism'],r['profile'],r['team']):r for r in read('results/season/mechanism_comparison/action_outcomes.csv')}
    oldeq={(r['environment'],r['mechanism'],float(r['eta'])):r['pure_equilibria'] for r in read('results/season/mechanism_comparison/equilibria.csv')}
    outcomes=[];picks=[];categories=[];thresholds=[];equilibria=[];dominance=[];best=[];utilities=[]
    for env,definition in config['environments'].items():
        background=[(t,config['different_conference_relocation'].get(t,c) if env=='different' else c,w) for t,c,w in forecast['teams'] if t not in config['replace_slots']]
        engine=PairedExposure(background,{t:definition[t] for t in 'AB'},matrices['2019'],matrices['2027'])
        for strength in spec['strength_wins']:
            payoffs={y:{} for y in matrices}
            for profile in ACTIONS:
                pa,pb=[strength/82 if a=='C' else spec['tank_probability'] for a in profile]
                joint,q=joint_records(pa,pb,definition['shared_games'])
                pairs,cats,overlap=engine.evaluate_pair(joint,values)
                for i,t in enumerate('AB'):
                    base={'environment':env,'strength_wins':strength,'profile':profile,'team':t}
                    categories.append(base|dict(zip(CATEGORIES,cats[i*5:(i+1)*5]))|{'playoff_and_lottery_probability':overlap[i]})
                for year,pair in pairs.items():
                    payoffs[year][profile]=pair
                    for i,t in enumerate('AB'):
                        base={'environment':env,'strength_wins':strength,'mechanism':year,'profile':profile,'team':t}
                        r=pair[i]
                        outcomes.append(base|{'playoff_probability':r['playoff_probability'],'expected_draft_ws':r['draft_ws'],'expected_wins':(82-definition['shared_games'])*(pa if i==0 else pb)+definition['shared_games']*(q if i==0 else 1-q)})
                        picks.extend(base|{'pick':p+1,'probability':v} for p,v in enumerate(r['picks']))
                        if year=='2019':
                            ref=original[env,strength,profile,t]
                            assert abs(r['playoff_probability']-float(ref['playoff_probability']))<1e-10
                            assert abs(r['draft_ws']-float(ref['expected_draft_ws']))<1e-9
                        if strength==43:
                            ref=old43[env,year,profile,t]
                            assert abs(r['playoff_probability']-float(ref['playoff_probability']))<1e-10
                            assert abs(r['draft_ws']-float(ref['expected_draft_ws']))<1e-9
            for year,profiles in payoffs.items():
                for i,t in enumerate('AB'):
                    for opponent in 'CT':
                        c='C'+opponent if i==0 else opponent+'C';tt='T'+opponent if i==0 else opponent+'T'
                        loss=profiles[c][i]['playoff_probability']-profiles[tt][i]['playoff_probability'];gain=profiles[tt][i]['draft_ws']-profiles[c][i]['draft_ws']
                        thresholds.append({'environment':env,'strength_wins':strength,'mechanism':year,'team':t,'opponent_action':opponent,'playoff_loss':loss,'draft_gain':gain,'break_even_eta':loss/gain if abs(gain)>1e-12 else None,'direction':'tank above' if gain>1e-12 else 'tank below' if gain< -1e-12 else 'no draft difference'})
                for eta in grid:
                    u,br,pure,mix=solve(profiles,eta)
                    base={'environment':env,'strength_wins':strength,'mechanism':year,'eta':eta}
                    equilibria.append(base|{'pure_equilibria':';'.join(pure),'interior_mixed_A_competes':mix[0] if mix else None,'interior_mixed_B_competes':mix[1] if mix else None})
                    assert pure or mix is not None
                    utilities.extend(base|{'profile':p,'utility_A':v[0],'utility_B':v[1]} for p,v in u.items())
                    best.extend(base|{'team':'AB'[i],'opponent_action':o,'best_response':a,'utility_T_minus_C':g} for i,o,a,g in br)
                    for i,t in enumerate('AB'):
                        gs={o:g for j,o,a,g in br if j==i};dominance.append(base|{'team':t,'classification':classify(gs['C'],gs['T'])})
                    if strength==43 and eta<=.2:assert ';'.join(pure)==oldeq[env,year,eta]
            print(env,strength,'complete',flush=True)
    for name,rows in [('action_outcomes',outcomes),('pick_distributions',picks),('eligibility_2027',categories),('conditional_thresholds',thresholds),('equilibria',equilibria),('dominant_strategies',dominance),('best_responses',best),('payoff_matrices',utilities)]:
        with (OUT/f'{name}.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    inputs=['config/season/mechanism_robustness.json','config/season/two_team.json','config/season/warriors_preseason.json','results/lottery_2019_exact.csv','results/lottery_2027_exact.csv','data/processed/season/draft_pick_values.csv']
    (OUT/'parameters.json').write_text(json.dumps(spec|{'eta_grid':grid,'environments':config['environments'],'historical_restrictions':'nonbinding','drawing_procedure':'existing modeled 2027 baseline'},indent=2)+'\n')
    (OUT/'provenance.json').write_text(json.dumps([{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in inputs],indent=2)+'\n')
    (OUT/'validation.json').write_text(json.dumps({'passed':True,'team_outcomes':len(outcomes),'equilibrium_cases':len(equilibria),'checks':['paired exposure normalization and eligibility checks','same physical outcomes across mechanisms','2019 outcomes reproduce all four original strengths','43/43 outcomes and eta<=.20 equilibria reproduce original matched comparison','positive and negative draft gains handled via direct utilities','joint expected wins and covariance checks','pure equilibrium deviations and interior mixed indifference']},indent=2)+'\n')
    lines=['# Mechanism robustness: strengths 25, 35, 43 and 50','', 'Common eta grid 0-.30; p_T=.20. Each cell is a separate hypothetical experiment. CC/CT/TC/TT are profiles ordered A,B.','', '| Conference | Strength | eta | 2019 pure NE | Modeled 2027 pure NE |','|---|---:|---:|---|---|']
    for env in config['environments']:
        for strength in spec['strength_wins']:
            for eta in (.05,.1,.15,.25,.3):
                rs={r['mechanism']:r['pure_equilibria'] for r in equilibria if r['environment']==env and r['strength_wins']==strength and r['eta']==eta}
                lines.append(f"| {env} | {strength} | {eta:.2f} | {rs['2019']} | {rs['2027']} |")
    lines+=['','Negative draft gains:']
    lines+=[str(r) for r in thresholds if r['draft_gain']<0]
    (OUT/'summary.md').write_text('\n'.join(lines)+'\n');print('\n'.join(lines),flush=True)
if __name__=='__main__':main()
