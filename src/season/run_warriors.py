"""Exact one-team preseason benchmark. Run with Python's standard library.

The forecast calibrates only the average Bernoulli win probability. This
does not reproduce Opta's model or its reported playoff probabilities.
Opponents' fractional forecasts are fixed ranking thresholds, not realized
integer records. No schedule consistency or opponent responses are imposed.
"""
import csv
import itertools
import json
import math
from pathlib import Path
from .utility import utility

ROOT = Path(__file__).resolve().parents[2]


def postseason_options(ordered):
    """Enumerate all eight equally likely paths through one Play-In."""
    direct = set(ordered[:6])
    seven, eight, nine, ten = ordered[6:10]
    outcomes = []
    for first, second, third in itertools.product((0, 1), repeat=3):
        winner78, loser78 = (seven, eight) if first == 0 else (eight, seven)
        winner910 = nine if second == 0 else ten
        last = loser78 if third == 0 else winner910
        outcomes.append(direct | {winner78, last})
    assert all(len(x) == 8 for x in outcomes)
    return outcomes


def conditional_outcomes(wins, config, lottery):
    """Joint playoff/pick exposure conditional on GSW's integer win total."""
    target = config['target']
    teams = {name: (conf, value if name != target else wins)
             for name, conf, value in config['teams']}
    # Average target priority among teams tied at its record. Other tied
    # opponents have identical effects on target exposure in this fixture.
    tied = sorted(name for name, (_, w) in teams.items()
                  if name != target and w == wins)
    aggregate = [0.0] * 30
    playoff_probability = 0.0
    for insertion in range(len(tied) + 1):
        tie_order = tied[:insertion] + [target] + tied[insertion:]
        def order(name):
            return (teams[name][1], tie_order.index(name)
                    if name in tie_order else 0, name)
        league = sorted(teams, key=order)
        conference_orders = [sorted((t for t in teams if teams[t][0] == conf),
                                    key=order, reverse=True)
                             for conf in ('East', 'West')]
        east, west = map(postseason_options, conference_orders)
        mass = 1 / ((len(tied) + 1) * len(east) * len(west))
        for e, w in itertools.product(east, west):
            qualifiers = e | w
            nonqualifiers = [t for t in league if t not in qualifiers]
            assert len(qualifiers) == 16 and len(nonqualifiers) == 14
            if target in qualifiers:
                playoff_probability += mass
                playoff_order = [t for t in league if t in qualifiers]
                pick = 15 + playoff_order.index(target)
                aggregate[pick - 1] += mass
            else:
                rank = nonqualifiers.index(target)
                for pick, probability in enumerate(lottery[rank]):
                    aggregate[pick] += mass * probability
    assert abs(sum(aggregate) - 1) < 1e-7, (wins, sum(aggregate))
    assert abs(sum(aggregate[14:]) - playoff_probability) < 1e-10
    # Independent check of the tournament enumeration.
    west_rank = 1 + sum(w > wins for name, conf, w in config['teams']
                        if name != target and conf == 'West')
    expected = 1 if west_rank <= 6 else .75 if west_rank <= 8 else .25 if west_rank <= 10 else 0
    assert abs(playoff_probability - expected) < 1e-10
    return playoff_probability, aggregate


def evaluate(p, conditional, values):
    q = 0.0
    distribution = [0.0] * 30
    probabilities = [math.comb(82, w) * p**w * (1-p)**(82-w)
                     for w in range(83)]
    assert abs(sum(probabilities) - 1) < 1e-12
    for probability, (qualifies, picks) in zip(probabilities, conditional):
        q += probability * qualifies
        for i, pick_probability in enumerate(picks):
            distribution[i] += probability * pick_probability
    assert abs(sum(distribution) - 1) < 1e-7
    return {'win_probability': p, 'expected_wins': 82*p,
            'playoff_probability': q,
            'expected_draft_ws': sum(d*v for d, v in zip(distribution, values)),
            'pick_distribution': distribution}


def main():
    (ROOT/'results/season').mkdir(parents=True, exist_ok=True)
    config = json.loads((ROOT/'config/season/warriors_preseason.json').read_text())
    with (ROOT/'results/lottery_2019_exact.csv').open() as f:
        lottery = [[float(x) for x in row.values()] for row in csv.DictReader(f)]
    assert len(lottery) == 14 and all(len(row) == 14 for row in lottery)
    assert all(abs(sum(row)-1) < 2e-8 for row in lottery)
    with (ROOT/'data/processed/season/draft_pick_values.csv').open() as f:
        records = {int(row['pick']): float(row['d_p']) for row in csv.DictReader(f)}
    assert set(records) == set(range(1, 31))
    values = [records[p] for p in range(1, 31)]
    conditional = [conditional_outcomes(w, config, lottery) for w in range(83)]
    p = next(w/82 for name, _, w in config['teams'] if name == config['target'])
    assert abs(p-config['target_compete_probability']) < 1e-12
    compete = evaluate(p, conditional, values)
    rows, distributions, utilities = [], [], []
    assert evaluate(p, conditional, values) == compete
    for tank_p in config['tank_win_probabilities']:
        if not 0 <= tank_p < p:
            raise ValueError('Tanking probability must be nonnegative and below competing')
        tau = 1 - tank_p/p
        tank = evaluate(tank_p, conditional, values)
        loss = compete['playoff_probability'] - tank['playoff_probability']
        gain = tank['expected_draft_ws'] - compete['expected_draft_ws']
        threshold = loss/gain if gain > 1e-12 else None
        assert loss >= -1e-12
        rows.append({'tank_win_probability': tank_p,
                     'compete_win_probability': p, 'implied_relative_reduction': tau,
                     'compete_expected_wins': compete['expected_wins'],
                     'tank_expected_wins': tank['expected_wins'],
                     'compete_playoff_probability': compete['playoff_probability'],
                     'tank_playoff_probability': tank['playoff_probability'],
                     'compete_expected_draft_ws': compete['expected_draft_ws'],
                     'tank_expected_draft_ws': tank['expected_draft_ws'],
                     'playoff_probability_lost': loss, 'draft_ws_gained': gain,
                     'break_even_eta': threshold})
        for action, result in [('compete', compete), ('tank', tank)]:
            distributions.extend({'tank_win_probability': tank_p, 'action': action, 'pick': i+1, 'probability': probability}
                                 for i, probability in enumerate(result['pick_distribution']))
        for eta in config['eta_examples']:
            uc = utility(compete['playoff_probability'], compete['expected_draft_ws'], eta)
            ut = utility(tank['playoff_probability'], tank['expected_draft_ws'], eta)
            utilities.append({'tank_win_probability': tank_p, 'eta': eta, 'compete_utility': uc, 'tank_utility': ut,
                              'preferred_action': 'indifferent' if abs(uc-ut)<1e-10 else 'tank' if ut>uc else 'compete'})
            if threshold is not None and eta != threshold:
                assert (ut > uc) == (eta > threshold)
        if threshold is not None:
            assert abs(utility(compete['playoff_probability'], compete['expected_draft_ws'], threshold)
                       - utility(tank['playoff_probability'], tank['expected_draft_ws'], threshold)) < 1e-10
    for name, data in [('preseason_comparison', rows), ('pick_distributions', distributions),
                       ('utility_sensitivity', utilities)]:
        with (ROOT/f'results/season/{name}.csv').open('w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(data)
    (ROOT/'results/season/validation.json').write_text(json.dumps({
        'passed': True, 'method': 'Exact summation; no Monte Carlo sampling error',
        'checks': ['83 win outcomes integrated', '64 joint Play-In paths per ranking',
                   '16 playoff and 14 lottery teams in every outcome',
                   'all pick distributions sum to one',
                   'playoff mass equals probability of picks 15-30',
                   'Play-In enumeration matches seed qualification probabilities',
                   'zero tanking effect gives identical actions',
                   'utility comparisons match break-even thresholds'],
        'scope': 'Checks numerical implementation, not empirical validity of assumptions'
    }, indent=2)+'\n')
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
