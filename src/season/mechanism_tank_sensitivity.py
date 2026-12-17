"""Tanking-probability sensitivity with paired lottery mechanisms."""
import csv
import hashlib
import json
from pathlib import Path
from .mechanism_comparison import PairedExposure,CATEGORIES
from .two_team import ACTIONS,joint_records,solve
from .dominant_strategies import classify
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/season/mechanism_tank_sensitivity'

def read(path):
    with (ROOT/path).open() as f:return list(csv.DictReader(f))

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    spec=json.loads((ROOT/'config/season/mechanism_tank_sensitivity.json').read_text())
    config=json.loads((ROOT/'config/season/two_team.json').read_text())
    forecast=json.loads((ROOT/'config/season/warriors_preseason.json').read_text())
    grid=[round(spec['eta_start']+i*spec['eta_step'],6) for i in range(round((spec['eta_stop']-spec['eta_start'])/spec['eta_step'])+1)]
    matrices={y:[[float(v) for v in row.values()] for row in read(f'results/lottery_{y}_exact.csv')] for y in ('2019','2027')}
    assert all(abs(sum(row)-1)<1e-7 for m in matrices.values() for row in m)
    for lo,hi in ((0,3),(3,10),(10,14),(14,16)):
        assert all(max(abs(a-b) for a,b in zip(matrices['2027'][lo],row))<1e-8 for row in matrices['2027'][lo:hi])
    val={int(r['pick']):float(r['d_p']) for r in read('data/processed/season/draft_pick_values.csv')};values=[val[p] for p in range(1,31)]
    reference={};reference_eq={}
    for folder in ('mechanism_robustness','mechanism_unequal'):
        for r in read(f'results/season/{folder}/action_outcomes.csv'):
            sa=int(r.get('strength_A',r.get('strength_wins',0)));sb=int(r.get('strength_B',r.get('strength_wins',0)))
            reference[r['environment'],sa,sb,r['mechanism'],r['profile'],r['team']]=r
        for r in read(f'results/season/{folder}/equilibria.csv'):
            sa=int(r.get('strength_A',r.get('strength_wins',0)));sb=int(r.get('strength_B',r.get('strength_wins',0)))
            reference_eq[r['environment'],sa,sb,r['mechanism'],float(r['eta'])]=r['pure_equilibria']
    outcomes=[];picks=[];categories=[];thresholds=[];equilibria=[];dominance=[];best=[];utilities=[]
    for env,definition in config['environments'].items():
        background=[(t,config['different_conference_relocation'].get(t,c) if env=='different' else c,w) for t,c,w in forecast['teams'] if t not in config['replace_slots']]
        engine=PairedExposure(background,{t:definition[t] for t in 'AB'},matrices['2019'],matrices['2027'])
        for sa,sb in spec['strength_pairs']:
            for pt in spec['tank_probabilities']:
                strength=f'{sa}/{sb}'
                identity={'strength_A':sa,'strength_B':sb,'tank_probability':pt}
                payoffs={y:{} for y in matrices}
                for profile in ACTIONS:
                    pa,pb=[s/82 if a=='C' else pt for s,a in zip((sa,sb),profile)]
                    joint,q=joint_records(pa,pb,definition['shared_games'])
                    pairs,cats,overlap=engine.evaluate_pair(joint,values)
                    for i,t in enumerate('AB'):
                        base={'environment':env,**identity,'profile':profile,'team':t}
                        categories.append(base|dict(zip(CATEGORIES,cats[i*5:(i+1)*5]))|{'playoff_and_lottery_probability':overlap[i]})
                    for year,pair in pairs.items():
                        payoffs[year][profile]=pair
                        for i,t in enumerate('AB'):
                            base={'environment':env,**identity,'mechanism':year,'profile':profile,'team':t}
                            r=pair[i]
                            outcomes.append(base|{'playoff_probability':r['playoff_probability'],'expected_draft_ws':r['draft_ws'],'expected_wins':(82-definition['shared_games'])*(pa if i==0 else pb)+definition['shared_games']*(q if i==0 else 1-q)})
                            picks.extend(base|{'pick':p+1,'probability':v} for p,v in enumerate(r['picks']))
                            if pt==.20:
                                ref=reference[env,sa,sb,year,profile,t]
                                assert abs(r['playoff_probability']-float(ref['playoff_probability']))<1e-10
                                assert abs(r['draft_ws']-float(ref['expected_draft_ws']))<1e-9
                for year,profiles in payoffs.items():
                    for i,t in enumerate('AB'):
                        for opponent in 'CT':
                            c='C'+opponent if i==0 else opponent+'C';tt='T'+opponent if i==0 else opponent+'T'
                            loss=profiles[c][i]['playoff_probability']-profiles[tt][i]['playoff_probability'];gain=profiles[tt][i]['draft_ws']-profiles[c][i]['draft_ws']
                            thresholds.append({'environment':env,**identity,'mechanism':year,'team':t,'opponent_action':opponent,'playoff_loss':loss,'draft_gain':gain,'break_even_eta':loss/gain if abs(gain)>1e-12 else None,'direction':'tank above' if gain>1e-12 else 'tank below' if gain< -1e-12 else 'no draft difference'})
                    for eta in grid:
                        u,br,pure,mix=solve(profiles,eta)
                        base={'environment':env,**identity,'mechanism':year,'eta':eta}
                        equilibria.append(base|{'pure_equilibria':';'.join(pure),'interior_mixed_A_competes':mix[0] if mix else None,'interior_mixed_B_competes':mix[1] if mix else None})
                        assert pure or mix is not None
                        if pt==.20:assert ';'.join(pure)==reference_eq[env,sa,sb,year,eta]
                        utilities.extend(base|{'profile':p,'utility_A':v[0],'utility_B':v[1]} for p,v in u.items())
                        best.extend(base|{'team':'AB'[i],'opponent_action':o,'best_response':a,'utility_T_minus_C':g} for i,o,a,g in br)
                        for i,t in enumerate('AB'):
                            gs={o:g for j,o,a,g in br if j==i};dominance.append(base|{'team':t,'classification':classify(gs['C'],gs['T'])})
                        # Verify saved Nash profiles by checking both unilateral deviations.
                        for profile in pure:
                            for i in range(2):
                                alt=list(profile);alt[i]='T' if profile[i]=='C' else 'C'
                                assert u[profile][i]>=u[''.join(alt)][i]-1e-10
                print(env,strength,'p_T',pt,'complete',flush=True)
    for name,rows in [('action_outcomes',outcomes),('pick_distributions',picks),('eligibility_2027',categories),('conditional_thresholds',thresholds),('equilibria',equilibria),('dominant_strategies',dominance),('best_responses',best),('payoff_matrices',utilities)]:
        with (OUT/f'{name}.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    # Export the mechanism effect for each fixed team/opponent comparison.
    key=lambda r:(r['environment'],r['strength_A'],r['strength_B'],r['tank_probability'],r['team'],r['opponent_action'])
    old={key(r):r for r in thresholds if r['mechanism']=='2019'}
    comparisons=[]
    for r in thresholds:
        if r['mechanism']!='2027':continue
        o=old[key(r)]
        assert abs(r['playoff_loss']-o['playoff_loss'])<1e-12
        comparisons.append({k:r[k] for k in ('environment','strength_A','strength_B','tank_probability','team','opponent_action')}|{'draft_gain_2019':o['draft_gain'],'draft_gain_2027':r['draft_gain'],'threshold_2019':o['break_even_eta'],'threshold_2027':r['break_even_eta'],'gain_reduced':r['draft_gain']<o['draft_gain'],'threshold_increased':r['break_even_eta']>o['break_even_eta'] if r['draft_gain']>0 and o['draft_gain']>0 else None})
    with (OUT/'paired_threshold_comparison.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(comparisons[0]),lineterminator='\n');w.writeheader();w.writerows(comparisons)
    inputs=['config/season/mechanism_tank_sensitivity.json','config/season/two_team.json','config/season/warriors_preseason.json','results/lottery_2019_exact.csv','results/lottery_2027_exact.csv','data/processed/season/draft_pick_values.csv']
    (OUT/'parameters.json').write_text(json.dumps(spec|{'eta_grid':grid,'environments':config['environments'],'historical_restrictions':'nonbinding','drawing_procedure':'existing modeled 2027 baseline'},indent=2)+'\n')
    (OUT/'provenance.json').write_text(json.dumps([{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in inputs],indent=2)+'\n')
    (OUT/'validation.json').write_text(json.dumps({'passed':True,'team_outcomes':len(outcomes),'equilibrium_cases':len(equilibria),'checks':['paired exposure normalization and eligibility checks','same physical outcomes across mechanisms','p_T=.20 outcomes and pure equilibria reproduce both prior strength studies','each pure equilibrium satisfies both unilateral deviation inequalities','positive and negative draft gains handled via direct utilities','joint expected wins and covariance checks','pure equilibrium deviations and interior mixed indifference']},indent=2)+'\n')
    lines=['# Tanking-probability sensitivity','', 'Both teams share each hypothetical p_T. Profiles ordered A,B; common eta grid 0-.30.', '', '| Conference | A/B strengths | p_T | eta | 2019 pure NE | Modeled 2027 pure NE |','|---|---|---:|---:|---|---|']
    for env in config['environments']:
        for sa,sb in spec['strength_pairs']:
            for pt in spec['tank_probabilities']:
                for eta in (.10,.15,.20,.25,.30):
                    rs={r['mechanism']:r['pure_equilibria'] for r in equilibria if r['environment']==env and r['strength_A']==sa and r['strength_B']==sb and r['tank_probability']==pt and r['eta']==eta}
                    lines.append(f"| {env} | {sa}/{sb} | {pt:.2f} | {eta:.2f} | {rs['2019']} | {rs['2027']} |")
    lines+=['',f"Smaller modeled 2027 draft gains in {sum(r['gain_reduced'] for r in comparisons)}/{len(comparisons)} paired conditional comparisons.",f"Higher positive-gain thresholds in {sum(r['threshold_increased'] is True for r in comparisons)}/{len(comparisons)} comparisons."]
    (OUT/'summary.md').write_text('\n'.join(lines)+'\n');print('\n'.join(lines),flush=True)
if __name__=='__main__':main()
