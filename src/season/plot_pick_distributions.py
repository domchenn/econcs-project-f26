"""Plot all first-round pick probabilities from the saved preseason run."""
import csv
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR', str(ROOT/'results/season/.matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

with (ROOT/'results/season/pick_distributions.csv').open() as f:
    rows = list(csv.DictReader(f))
with (ROOT/'results/season/preseason_comparison.csv').open() as f:
    comparison = {float(r['tank_win_probability']): r for r in csv.DictReader(f)}

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig, axes = plt.subplots(3, 1, figsize=(12, 9), sharex=True, sharey=True)
for ax, p in zip(axes, (.3, .2, .1)):
    scenario = comparison[p]
    for action, offset, color in [('compete', -.19, '#2878A5'), ('tank', .19, '#D97A27')]:
        subset = [r for r in rows if float(r['tank_win_probability']) == p and r['action'] == action]
        assert len(subset) == 30
        probs = [float(r['probability']) for r in subset]
        assert abs(sum(probs)-1) < 1e-7
        ax.bar([int(r['pick'])+offset for r in subset], probs, width=.38,
               color=color, label=action.capitalize(), zorder=3)
    tau = float(scenario['implied_relative_reduction'])
    ax.set_title(f'Tank win probability = {p:.0%}  |  relative reduction = {tau:.1%}  |  expected wins = {82*p:.1f}',
                 loc='left', fontsize=11, pad=10)
    ax.axvline(14.5, color='#7B8794', linestyle='--', linewidth=1)
    ax.set_ylabel('Pick probability')
    ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    ax.set_ylim(0, .52)
    ax.grid(axis='y', color='#E4E7EB', zorder=0)
    ax.text(.99, .90,
            f"Expected draft WS: compete {float(scenario['compete_expected_draft_ws']):.2f}, tank {float(scenario['tank_expected_draft_ws']):.2f}",
            transform=ax.transAxes, ha='right', va='top', fontsize=9)
axes[0].legend(loc='upper center', ncol=2, frameon=False)
axes[-1].set_xticks(range(1, 31))
axes[-1].set_xlabel('First-round pick number (1 = earliest); dashed line separates lottery picks 1–14')
axes[-1].set_xlim(.3, 30.7)
fig.suptitle('Warriors preseason: full draft-pick distributions', fontsize=17, x=.08, ha='left', y=.98)
fig.text(.08, .945, 'Counterfactual 2019 lottery rules • Compete win probability = 43/82 ≈ 52.4%', fontsize=11)
fig.text(.08, .025, 'Assumed tanking scenarios; other 29 teams fixed at preseason projections. Play-In games are 50/50.\n'
         'Probabilities average over regular-season wins, Play-In outcomes and lottery draws; each distribution sums to 100%.',
         fontsize=9, color='#485463')
fig.subplots_adjust(left=.08, right=.98, top=.89, bottom=.11, hspace=.42)
output = ROOT/'figures/season'
output.mkdir(exist_ok=True)
for suffix in ('png', 'pdf'):
    fig.savefig(output/f'warriors_pick_distributions.{suffix}', dpi=180, facecolor='white')
print(output/'warriors_pick_distributions.png')
