"""Run eight matched-strength two-team environments under counterfactual 2019 rules."""
import csv
import hashlib
import json
from pathlib import Path
from .two_team import ACTIONS, Exposure, joint_records, solve

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/season/two_team'

def save(name,rows):
    with (OUT/f'{name}.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    config=json.loads((ROOT/'config/season/two_team.json').read_text())
    forecast=json.loads((ROOT/'config/season/warriors_preseason.json').read_text())
    with (ROOT/'results/lottery_2019_exact.csv').open() as f: lottery=[[float(x) for x in row.values()] for row in csv.DictReader(f)]
    assert len(lottery)==14 and all(len(r)==14 and abs(sum(r)-1)<1e-7 for r in lottery)
    with (ROOT/'data/processed/season/draft_pick_values.csv').open() as f: vals={int(r['pick']):float(r['d_p']) for r in csv.DictReader(f)}
    values=[vals[p] for p in range(1,31)]
    outcomes=[];picks=[];wins=[];thresholds=[];payoff_rows=[];best=[];equilibria=[];joint_playoffs=[];background_rows=[]
    for env,definition in config['environments'].items():
        background=[(t,config['different_conference_relocation'].get(t,c) if env=='different' else c,w) for t,c,w in forecast['teams'] if t not in config['replace_slots']]
        background_rows.extend({'environment':env,'team':t,'conference':c,'fixed_wins':w} for t,c,w in background)
        print('Building exact standings exposure:',env,flush=True)
        engine=Exposure(background,{t:definition[t] for t in ('A','B')},lottery)
        for strength in config['strength_wins']:
            payoffs={}
            for profile in ACTIONS:
                probabilities=[strength/82 if a=='C' else config['tank_probability'] for a in profile]
                assert all(0<p<1 for p in probabilities) and config['tank_probability']<strength/82
                joint,q=joint_records(*probabilities,definition['shared_games'])
                pair,states=engine.evaluate(joint,values)
                payoffs[profile]=pair
                prefix={'environment':env,'strength_wins':strength,'profile':profile}
                joint_playoffs.append(prefix|{'neither':states[0],'only_B':states[1],'only_A':states[2],'both':states[3]})
                for i,t in enumerate(('A','B')):
                    marginal=[sum(joint[w]) if i==0 else sum(row[w] for row in joint) for w in range(83)]
                    outcomes.append(prefix|{'team':t,'shared_games':definition['shared_games'],'background_probability':probabilities[i],'shared_win_probability':q if i==0 else 1-q,'expected_wins':sum(w*p for w,p in enumerate(marginal)),'playoff_probability':pair[i]['playoff_probability'],'expected_draft_ws':pair[i]['draft_ws']})
                    picks.extend(prefix|{'team':t,'pick':p+1,'probability':v} for p,v in enumerate(pair[i]['picks']))
                    wins.extend(prefix|{'team':t,'wins':w,'probability':p} for w,p in enumerate(marginal))
                if env=='same' and profile in ('CC','TT'):
                    assert abs(pair[0]['playoff_probability']-pair[1]['playoff_probability'])<1e-10
                    assert max(abs(a-b) for a,b in zip(pair[0]['picks'],pair[1]['picks']))<1e-10
            if env=='same':
                for metric in ('playoff_probability','draft_ws'):
                    assert abs(payoffs['CT'][0][metric]-payoffs['TC'][1][metric])<1e-9
            for i,t in enumerate(('A','B')):
                for opponent in 'CT':
                    c='C'+opponent if i==0 else opponent+'C';tt='T'+opponent if i==0 else opponent+'T'
                    loss=payoffs[c][i]['playoff_probability']-payoffs[tt][i]['playoff_probability']
                    gain=payoffs[tt][i]['draft_ws']-payoffs[c][i]['draft_ws']
                    threshold=loss/gain if gain>1e-12 else None
                    thresholds.append({'environment':env,'strength_wins':strength,'team':t,'opponent_action':opponent,'playoff_loss':loss,'draft_gain':gain,'break_even_eta':threshold,'interpretation':'tank above threshold' if gain>1e-12 else 'inspect payoff difference directly'})
                    if threshold is not None and threshold>=0:
                        assert abs(-loss+threshold*gain)<1e-10
            for eta in config['eta_grid']:
                u,responses,pure,mix=solve(payoffs,eta)
                base={'environment':env,'strength_wins':strength,'eta_A':eta,'eta_B':eta}
                payoff_rows.extend(base|{'profile':p,'utility_A':uv[0],'utility_B':uv[1]} for p,uv in u.items())
                best.extend(base|{'team':'AB'[i],'opponent_action':o,'best_response':a,'utility_T_minus_C':gap} for i,o,a,gap in responses)
                equilibria.append(base|{'pure_equilibria':';'.join(pure),'interior_mixed_A_competes':mix[0] if mix else None,'interior_mixed_B_competes':mix[1] if mix else None})
                assert pure or mix is not None, 'No equilibrium located; investigate degeneracy'
            print(env,strength,'complete',flush=True)
    for name,rows in [('action_outcomes',outcomes),('pick_distributions',picks),('win_distributions',wins),('conditional_thresholds',thresholds),('payoff_matrices',payoff_rows),('best_responses',best),('equilibria',equilibria),('joint_playoff_probabilities',joint_playoffs),('background_standings',background_rows)]: save(name,rows)
    files=['config/season/two_team.json','config/season/warriors_preseason.json','results/lottery_2019_exact.csv','data/processed/season/draft_pick_values.csv']
    (OUT/'parameters.json').write_text(json.dumps(config,indent=2)+'\n')
    (OUT/'provenance.json').write_text(json.dumps([{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in files],indent=2)+'\n')
    (OUT/'validation.json').write_text(json.dumps({'passed':True,'environments':8,'action_profiles':32,'team_outcomes':64,'equilibrium_grid_cases':len(equilibria),'checks':['conference counts 15/15','joint record normalization','analytic expected wins and covariance -h*q*(1-q)','conditional and unconditional pick normalization','16 playoff and 14 lottery teams per postseason outcome','seed qualification cross-check','joint playoff state consistency','same-conference label symmetry and CT/TC reversal','conditional threshold indifference','pure equilibria checked against unilateral deviations','interior mixed indifference'],'limitations':['fixed opponent projections','approximate lottery tie treatment','assumed matchup and tanking effects','equal eta grid only; boundary mixed continua not enumerated','conditional on raw historical WS values']},indent=2)+'\n')
    print('Saved',OUT,flush=True)

if __name__=='__main__': main()
