"""Extend the existing conditional-outcome engine across team strengths."""
import csv
import json
from pathlib import Path
from .run_warriors import conditional_outcomes, evaluate
from .utility import utility

ROOT = Path(__file__).resolve().parents[2]


def main():
    (ROOT/'results/season').mkdir(parents=True, exist_ok=True)
    environment = json.loads((ROOT/'config/season/warriors_preseason.json').read_text())
    config = json.loads((ROOT/'config/season/strength_sensitivity.json').read_text())
    with (ROOT/'results/lottery_2019_exact.csv').open() as f:
        lottery = [[float(x) for x in row.values()] for row in csv.DictReader(f)]
    with (ROOT/'data/processed/season/draft_pick_values.csv').open() as f:
        valuations = {int(r['pick']): float(r['d_p']) for r in csv.DictReader(f)}
    values = [valuations[p] for p in range(1, 31)]
    conditional = [conditional_outcomes(w, environment, lottery) for w in range(83)]
    tank_outcomes = {p: evaluate(p, conditional, values)
                     for p in config['tank_win_probabilities']}
    rows, exposures = [], []
    for expected_wins in config['compete_expected_wins']:
        pc = expected_wins/82
        c = evaluate(pc, conditional, values)
        for pt, t in tank_outcomes.items():
            assert pt < pc
            loss = c['playoff_probability']-t['playoff_probability']
            gain = t['expected_draft_ws']-c['expected_draft_ws']
            assert gain > 0 and loss >= 0
            threshold = loss/gain
            for scale in (.5, 1, 2):
                eta = scale*threshold
                difference = utility(t['playoff_probability'],t['expected_draft_ws'],eta)-utility(c['playoff_probability'],c['expected_draft_ws'],eta)
                if scale == 1:
                    assert abs(difference) < 1e-10
                else:
                    assert (difference > 0) == (scale > 1)
            rows.append({'compete_expected_wins': expected_wins,
                         'compete_win_probability': pc, 'tank_win_probability': pt,
                         'implied_tau': 1-pt/pc, 'tank_expected_wins': 82*pt,
                         'compete_playoff_probability': c['playoff_probability'],
                         'tank_playoff_probability': t['playoff_probability'],
                         'compete_draft_ws': c['expected_draft_ws'],
                         'tank_draft_ws': t['expected_draft_ws'],
                         'playoff_probability_lost': loss,
                         'draft_ws_gained': gain, 'break_even_eta': threshold,
                         'choice_at_eta_0_10': 'tank' if .1>threshold else 'compete',
                         'choice_at_eta_0_20': 'tank' if .2>threshold else 'compete'})
            for action, outcome in [('compete',c),('tank',t)]:
                assert abs(sum(outcome['pick_distribution'])-1)<1e-7
                assert abs(sum(outcome['pick_distribution'][14:])-outcome['playoff_probability'])<1e-7
                exposures.extend({'compete_expected_wins':expected_wins,'tank_win_probability':pt,
                                  'action':action,'pick':i+1,'probability':prob}
                                 for i,prob in enumerate(outcome['pick_distribution']))
    with (ROOT/'results/season/preseason_comparison.csv').open() as f:
        reference = {float(r['tank_win_probability']):r for r in csv.DictReader(f)}
    for r in rows:
        if r['compete_expected_wins']==43:
            old = reference[r['tank_win_probability']]
            assert abs(r['break_even_eta']-float(old['break_even_eta']))<1e-12
            assert abs(r['compete_draft_ws']-float(old['compete_expected_draft_ws']))<1e-12
    for name, data in [('strength_sensitivity',rows),('strength_pick_distributions',exposures)]:
        with (ROOT/f'results/season/{name}.csv').open('w',newline='') as f:
            writer = csv.DictWriter(f,fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(data)
    (ROOT/'results/season/strength_validation.json').write_text(json.dumps({
        'passed':True,'comparisons':len(rows),
        'checks':['all probabilities integrate to one','playoff mass matches picks 15-30',
                  'positive draft gains and nonnegative playoff sacrifices',
                  'indifference at each threshold and correct choices above/below',
                  '43-win results reproduce the earlier Warriors benchmark'],
        'scope':'Conditional on the existing environment and simplifications'
    },indent=2)+'\n')
    lines = ['# One-team sensitivity to competitive strength','',
             'All cases use the same Western Conference slot and other 29 fixed projections.',
             'Only 43 expected competing wins corresponds to the calibrated Warriors example.',
             'Tanking probabilities are assumed; each cell is a separate binary comparison.','',
             '| Expected compete wins | Compete playoff chance | Compete draft WS | eta*: p_T=10% | eta*: p_T=20% | eta*: p_T=30% |',
             '|---:|---:|---:|---:|---:|---:|']
    for wins in config['compete_expected_wins']:
        group = [r for r in rows if r['compete_expected_wins']==wins]
        first = group[0]
        lines.append(f"| {wins} | {first['compete_playoff_probability']:.2%} | {first['compete_draft_ws']:.3f} | "+
                     ' | '.join(f"{r['break_even_eta']:.6f}" for r in group)+' |')
    lines += ['', 'Tanking is preferred above eta*, competing below it; equality is indifference.',
              'At eta=0.10, the 25-win and 35-win teams tank in every scenario; the 43-win and 50-win teams compete.',
              'These are conditional results for this grid, not a general monotonicity theorem.', '',
              'Important: holding absolute tanking probability fixed changes tau across competitive strengths.',
              'For the 25-win team, p_T=30% implies 24.6 expected wins, so the action difference is only 0.4 wins.',
              'This is a small performance change, despite the tank label; interpret its threshold accordingly.',
              'This experiment varies both initial strength and implied relative action effects. It does not hold tau fixed.', '',
              'The binomial season approximation, fixed opponent thresholds, fair Play-In games,',
              'simplified ties, raw WS valuations and counterfactual 2019 lottery are unchanged.',
              'A separate fixed-tau sensitivity would be needed to isolate strength while keeping proportional effects constant.', '',
              'Reproduce: python3 -m src.season.run_strength_sensitivity. The full 12 comparisons are in strength_sensitivity.csv.']
    (ROOT/'results/season/strength_summary.md').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines[:12]))


if __name__=='__main__':
    main()
