"""Dominance compares both unilateral payoff differences, not equilibrium labels."""
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/season/two_team'

def classify(gap_c,gap_t,tolerance=1e-10):
    """Inputs are U(T)-U(C) against opponent C and T, respectively."""
    signs=[0 if abs(g)<=tolerance else 1 if g>0 else -1 for g in (gap_c,gap_t)]
    if signs==[-1,-1]: return 'strict_C'
    if signs==[1,1]: return 'strict_T'
    if signs==[0,0]: return 'indifferent'
    if all(s<=0 for s in signs): return 'weak_C'
    if all(s>=0 for s in signs): return 'weak_T'
    return 'opponent_dependent'

def main():
    with (OUT/'payoff_matrices.csv').open() as f: raw=list(csv.DictReader(f))
    groups=defaultdict(dict)
    for r in raw:
        key=(r['environment'],int(r['strength_wins']),float(r['eta_A']),float(r['eta_B']))
        groups[key][r['profile']]=(float(r['utility_A']),float(r['utility_B']))
    with (OUT/'best_responses.csv').open() as f:
        reference={(r['environment'],int(r['strength_wins']),float(r['eta_A']),r['team'],r['opponent_action']):r for r in csv.DictReader(f)}
    with (OUT/'equilibria.csv').open() as f:
        equilibria={(r['environment'],int(r['strength_wins']),float(r['eta_A'])):r['pure_equilibria'].split(';') for r in csv.DictReader(f)}
    rows=[]
    for (env,strength,eta_a,eta_b),u in groups.items():
        assert set(u)=={'CC','CT','TC','TT'}
        for team in 'AB':
            if team=='A': gaps=(u['TC'][0]-u['CC'][0],u['TT'][0]-u['CT'][0])
            else: gaps=(u['CT'][1]-u['CC'][1],u['TT'][1]-u['TC'][1])
            label=classify(*gaps)
            for opponent,gap in zip('CT',gaps):
                old=reference[(env,strength,eta_a,team,opponent)]
                assert abs(float(old['utility_T_minus_C'])-gap)<1e-12
                best='CT' if abs(gap)<=1e-10 else 'T' if gap>0 else 'C'
                assert old['best_response']==best
            if label in ('strict_C','strict_T'):
                action=label[-1]
                for profile in equilibria[(env,strength,eta_a)]:
                    if profile: assert profile[0 if team=='A' else 1]==action
            rows.append({'environment':env,'strength_wins':strength,'eta_A':eta_a,'eta_B':eta_b,'team':team,
                         'gap_against_C':gaps[0],'gap_against_T':gaps[1],'classification':label})
    with (OUT/'dominant_strategies.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    with (OUT/'conditional_thresholds.csv').open() as f: thresholds=list(csv.DictReader(f))
    ranges=[]
    for env in ('same','different'):
        for strength in (25,35,43,50):
            for team in 'AB':
                t={r['opponent_action']:float(r['break_even_eta']) for r in thresholds if r['environment']==env and int(r['strength_wins'])==strength and r['team']==team}
                assert all(float(r['draft_gain'])>0 for r in thresholds if r['environment']==env and int(r['strength_wins'])==strength and r['team']==team)
                lo,hi=min(t.values()),max(t.values())
                ranges.append({'environment':env,'strength_wins':strength,'team':team,'threshold_opponent_C':t['C'],'threshold_opponent_T':t['T'],
                               'strict_C_below':lo,'strict_T_above':hi,
                               'between_thresholds':'T against C; C against T' if t['C']<t['T'] else 'C against C; T against T'})
    with (OUT/'dominance_ranges.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(ranges[0]));w.writeheader();w.writerows(ranges)
    lines=['# Dominant strategies in the two-team season model','',
           'Strict C: competing pays more against both opponent actions. Strict T: tanking pays more against both.',
           'Between the two conditional thresholds, the best action depends on the opponent.',
           'At a single threshold, an action may be weakly dominant: better against one action and tied against the other.',
           'Both payoff gaps zero means complete indifference; the output distinguishes it from strict dominance.','',
           '| Conference | Strength | Team | Strict C below eta | Strict T above eta | Between thresholds |',
           '|---|---:|---|---:|---:|---|']
    lines += [f"| {r['environment']} | {r['strength_wins']} | {r['team']} | {r['strict_C_below']:.6f} | {r['strict_T_above']:.6f} | {r['between_thresholds']} |" for r in ranges]
    lines+=['','The bounds are excluded from strict dominance. Use actual payoff ties at the boundaries; do not round thresholds before classifying.',
            'These are individual-team classifications, not equilibrium labels. A Nash profile need only be a best response to the action actually chosen, not to every action.',
            'The exported grid moves eta_A=eta_B together. Each team\'s own dominance depends on its own weight, with fixed physical outcomes.',
            'No new seasons are sampled or reestimated; these results are derived from the existing payoff matrices.']
    (OUT/'dominance_summary.md').write_text('\n'.join(lines)+'\n')
    (OUT/'dominance_validation.json').write_text(json.dumps({'passed':True,'team_grid_cases':len(rows),'threshold_ranges':len(ranges),
          'checks':['payoff differences match saved best responses','strictly dominant actions appear in every saved pure equilibrium','range formulas restricted to positive draft gains'],
          'payoff_source_sha256':hashlib.sha256((OUT/'payoff_matrices.csv').read_bytes()).hexdigest(),'tolerance':1e-10},indent=2)+'\n')
    print('Saved',len(rows),'dominance classifications and',len(ranges),'threshold ranges')
if __name__=='__main__': main()
