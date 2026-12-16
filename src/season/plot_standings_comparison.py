"""Projected standings at mean wins and full model draft outlooks."""
import csv
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR', str(ROOT/'results/season/.matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

config = json.loads((ROOT/'config/season/warriors_preseason.json').read_text())
(ROOT/'figures/season').mkdir(parents=True, exist_ok=True)
with (ROOT/'results/season/pick_distributions.csv').open() as f:
    data = list(csv.DictReader(f))
with (ROOT/'results/season/preseason_comparison.csv').open() as f:
    results = {float(r['tank_win_probability']): r for r in csv.DictReader(f)}

scenarios = [('Compete', 43/82), ('Tank 30%', .3), ('Tank 20%', .2), ('Tank 10%', .1)]
standings = []
outlooks = []
for label, p in scenarios:
    for conf in ('East', 'West'):
        teams = sorted([(name, 82*p if name == 'GSW' else wins)
                        for name, c, wins in config['teams'] if c == conf],
                       key=lambda t: (-t[1], t[0]))
        standings.extend({'scenario': label, 'conference': conf, 'rank_at_mean_wins': i+1,
                          'team': name, 'projected_wins': wins}
                         for i, (name, wins) in enumerate(teams))
    subset = [r for r in data if float(r['tank_win_probability']) == (.3 if label == 'Compete' else p)
              and r['action'] == ('compete' if label == 'Compete' else 'tank')]
    probs = {int(r['pick']): float(r['probability']) for r in subset}
    assert len(probs) == 30 and abs(sum(probs.values())-1) < 1e-7
    result = results[.3 if label == 'Compete' else p]
    action = 'compete' if label == 'Compete' else 'tank'
    modal_pick = max(probs, key=probs.get)
    outlooks.append({'scenario': label, 'expected_pick_number': sum(k*v for k,v in probs.items()),
                     'most_likely_pick': modal_pick, 'probability_of_most_likely_pick': probs[modal_pick],
                     'expected_draft_ws': float(result[f'{action}_expected_draft_ws']),
                     'playoff_probability': float(result[f'{action}_playoff_probability'])})

for name, rows in [('projected_standings', standings), ('draft_outlook', outlooks)]:
    with (ROOT/f'results/season/{name}.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig, axes = plt.subplots(2, 2, figsize=(12, 9), gridspec_kw={'height_ratios':[1.65, 1]})
for col, label, color in [(0, 'Compete', '#2878A5'), (1, 'Tank 30%', '#D97A27')]:
    ax = axes[0, col]
    rows = [r for r in standings if r['scenario'] == label and r['conference'] == 'West']
    ax.barh(range(15), [r['projected_wins'] for r in rows],
            color=[color if r['team']=='GSW' else '#D9E1E8' for r in rows])
    ax.set_yticks(range(15), [f"{r['rank_at_mean_wins']:2}. {r['team']}" for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(0, 65)
    for i, r in enumerate(rows):
        ax.text(r['projected_wins']+.7, i, f"{r['projected_wins']:.1f}", va='center', fontsize=9)
    ax.axhline(5.5, color='#6B7280', linestyle='--', linewidth=.8)
    ax.axhline(9.5, color='#6B7280', linestyle=':', linewidth=.8)
    ax.set_xlabel('Projected wins (ranking at mean wins)')
    ax.set_title('Compete: 52.4% win probability' if col==0 else 'Tank: assumed 30% win probability',
                 loc='left', fontsize=12, pad=12)
    ax = axes[1, col]
    action = 'compete' if col==0 else 'tank'
    rows = [r for r in data if float(r['tank_win_probability']) == .3 and r['action'] == action]
    ax.bar([int(r['pick']) for r in rows], [float(r['probability']) for r in rows], color=color)
    ax.set_ylim(0, .5)
    ax.set_xlim(.3,30.7)
    ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    ax.set_xticks([1,5,10,14,20,25,30])
    ax.axvline(14.5, color='#6B7280', linestyle='--', linewidth=.8)
    ax.set_xlabel('First-round pick number')
    ax.set_ylabel('Probability')
    outlook = next(r for r in outlooks if r['scenario']==label)
    ax.set_title(f"Draft outlook: mean pick {outlook['expected_pick_number']:.1f}, expected WS {outlook['expected_draft_ws']:.2f}",
                 loc='left', fontsize=11)
fig.suptitle('Warriors preseason: competing versus tanking', x=.08, ha='left', fontsize=18)
fig.text(.08,.935,'Counterfactual 2019 lottery rules; other 29 teams held at preseason projections.', fontsize=11)
fig.text(.08,.025,'Top: Western Conference ordered by projected wins, not a realized season or the mean of random ranks.\n'
         'Bottom: pick probabilities averaged over all modeled season and Play-In outcomes, not a single lottery draw.',
         fontsize=9, color='#485463')
fig.subplots_adjust(left=.08,right=.98,top=.88,bottom=.12,wspace=.25,hspace=.45)
for suffix in ('png','pdf'):
    fig.savefig(ROOT/f'figures/season/warriors_standings_and_draft.{suffix}', dpi=180, facecolor='white')
print(json.dumps(outlooks, indent=2))
