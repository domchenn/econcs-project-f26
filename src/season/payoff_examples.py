"""Four worked payoff matrices; exact enumeration using the existing joint engine."""
import csv
import hashlib
import json
from pathlib import Path
from .two_team import ACTIONS,Exposure,joint_records,solve

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/season/two_team'

def main():
    spec=json.loads((ROOT/'config/season/payoff_examples.json').read_text())
    config=json.loads((ROOT/'config/season/two_team.json').read_text())
    forecast=json.loads((ROOT/'config/season/warriors_preseason.json').read_text())
    with (ROOT/'results/lottery_2019_exact.csv').open() as f: lottery=[[float(v) for v in row.values()] for row in csv.DictReader(f)]
    with (ROOT/'data/processed/season/draft_pick_values.csv').open() as f: vals={int(r['pick']):float(r['d_p']) for r in csv.DictReader(f)}
    values=[vals[i] for i in range(1,31)]
    outcomes=[];picks=[];responses=[];eq_rows=[]
    for env,definition in config['environments'].items():
        background=[(t,config['different_conference_relocation'].get(t,c) if env=='different' else c,w) for t,c,w in forecast['teams'] if t not in config['replace_slots']]
        engine=Exposure(background,{t:definition[t] for t in 'AB'},lottery)
        for sa,sb in spec['strength_pairs']:
            payoffs={};case=f'{env}_A{sa}_B{sb}'
            rows=[]
            for profile in ACTIONS:
                pa=sa/82 if profile[0]=='C' else config['tank_probability']
                pb=sb/82 if profile[1]=='C' else config['tank_probability']
                joint,q=joint_records(pa,pb,definition['shared_games'])
                pair,states=engine.evaluate(joint,values);payoffs[profile]=pair
                row={'case':case,'environment':env,'strength_A':sa,'strength_B':sb,'eta_A':spec['eta'],'eta_B':spec['eta'],'profile':profile,'shared_games':definition['shared_games'],'shared_A_win_probability':q}
                for i,team in enumerate('AB'):
                    h=definition['shared_games'];p=pa if i==0 else pb;match=q if i==0 else 1-q
                    row.update({f'expected_wins_{team}':(82-h)*p+h*match,f'playoff_probability_{team}':pair[i]['playoff_probability'],f'draft_ws_{team}':pair[i]['draft_ws'],f'weighted_draft_{team}':spec['eta']*pair[i]['draft_ws']})
                    picks.extend({'case':case,'profile':profile,'team':team,'pick':i+1,'probability':v} for i,v in enumerate(pair[i]['picks']))
                rows.append(row)
            u,br,pure,mix=solve(payoffs,spec['eta'])
            for row in rows:
                profile=row['profile'];row['utility_A'],row['utility_B']=u[profile]
                for i,team in enumerate('AB'):
                    opponent=profile[1-i]
                    response=next(a for t,o,a,_ in br if t==i and o==opponent)
                    row[f'best_response_{team}']=profile[i] in response
                    assert abs(row[f'utility_{team}']-row[f'playoff_probability_{team}']-row[f'weighted_draft_{team}'])<1e-12
                row['pure_nash']=profile in pure
                assert row['pure_nash']==(row['best_response_A'] and row['best_response_B'])
                outcomes.append(row)
            responses.extend({'case':case,'team':'AB'[i],'opponent_action':o,'best_response':a,'utility_T_minus_C':gap} for i,o,a,gap in br)
            eq_rows.append({'case':case,'pure_equilibria':';'.join(pure),'interior_mixed_A_competes':mix[0] if mix else None,'interior_mixed_B_competes':mix[1] if mix else None})
            print(case,'pure equilibria:',pure,flush=True)
    # Regression check: matched 43 cases must match the original completed grid.
    with (OUT/'payoff_matrices.csv').open() as f: reference={(r['environment'],r['profile']):(float(r['utility_A']),float(r['utility_B'])) for r in csv.DictReader(f) if int(r['strength_wins'])==43 and abs(float(r['eta_A'])-spec['eta'])<1e-12}
    for row in outcomes:
        if row['strength_A']==row['strength_B']==43:
            for i,t in enumerate('AB'): assert abs(row[f'utility_{t}']-reference[row['environment'],row['profile']][i])<1e-12
    for name,rows in [('payoff_examples',outcomes),('payoff_example_picks',picks),('payoff_example_best_responses',responses),('payoff_example_equilibria',eq_rows)]:
        with (OUT/f'{name}.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    inputs=['config/season/payoff_examples.json','config/season/two_team.json','config/season/warriors_preseason.json','results/lottery_2019_exact.csv','data/processed/season/draft_pick_values.csv']
    (OUT/'payoff_example_validation.json').write_text(json.dumps({'passed':True,'cases':4,'profiles':len(outcomes),'checks':['joint engine probability and record moment checks','utility equals playoff plus weighted draft value','Nash iff both actions are best responses','equal-strength examples reproduce original grid'],'inputs':[{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in inputs]},indent=2)+'\n')
    lines=['# Worked two-team payoff matrices','',f"Common eta = {spec['eta']}; p_T = {config['tank_probability']}. Cells list (U_A, U_B).",'','Strengths are background probabilities labelled 82*p_C; unequal case A=35, B=43. Both backgrounds and shared-game rules match note 08.','']
    for er in eq_rows:
        lines += ['## '+er['case'],'','| A / B | B competes | B tanks |','|---|---|---|']
        case_rows={r['profile']:r for r in outcomes if r['case']==er['case']}
        for a in 'CT':
            cells=[]
            for b in 'CT':
                r=case_rows[a+b];cells.append(f"({r['utility_A']:.6f}, {r['utility_B']:.6f})"+(' **Nash**' if r['pure_nash'] else ''))
            lines.append('| A '+('competes' if a=='C' else 'tanks')+' | '+' | '.join(cells)+' |')
        lines+=['','Pure Nash profiles: '+er['pure_equilibria']+'.','']
    (OUT/'payoff_examples_summary.md').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':main()
