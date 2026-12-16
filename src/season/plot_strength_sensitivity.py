"""Plot the completed one-team strength grid; no strategic opponent is added."""
import csv
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR', str(ROOT/'results/season/.matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

with (ROOT/'results/season/strength_sensitivity.csv').open() as f:
    rows = list(csv.DictReader(f))
wins = sorted({int(r['compete_expected_wins']) for r in rows})
probabilities = sorted({float(r['tank_win_probability']) for r in rows})
lookup = {(int(r['compete_expected_wins']),float(r['tank_win_probability'])):r for r in rows}
assert len(rows)==len(wins)*len(probabilities)==12
matrix = [[float(lookup[w,p]['break_even_eta']) for p in probabilities] for w in wins]
qualifies = [float(lookup[w,probabilities[0]]['compete_playoff_probability']) for w in wins]

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
                     'axes.spines.top':False,'axes.spines.right':False})
fig, (ax, heat) = plt.subplots(1,2,figsize=(11,4.8),gridspec_kw={'width_ratios':[1,1.15]})
ax.plot(wins,qualifies,'o-',color='#2878A5',linewidth=2,markersize=6)
for w,q in zip(wins,qualifies):
    ax.annotate(f'{q:.2%}',(w,q),xytext=(0,10 if q<.9 else -20),
                textcoords='offset points',ha='center',fontsize=10)
ax.set(xlabel='Expected wins when competing',ylabel='Current-season playoff probability',
       title='Competing playoff opportunity',xticks=wins,ylim=(-.04,1.1),xlim=(23,52))
ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
ax.grid(axis='y',color='#E4E7EB')
im=heat.imshow(matrix,cmap='Blues',vmin=0,vmax=.125,aspect='auto')
heat.set_xticks(range(3),[f'{p:.0%}' for p in probabilities])
heat.set_yticks(range(4),[str(w) for w in wins])
heat.set(xlabel='Assumed tanking win probability',ylabel='Expected wins when competing',
         title=r'Break-even weight $\eta^*$')
for i,row in enumerate(matrix):
    for j,value in enumerate(row):
        heat.text(j,i,f'{value:.4f}',ha='center',va='center',
                  color='white' if value>.07 else '#16324F',fontsize=12)
bar=fig.colorbar(im,ax=heat,fraction=.046,pad=.04)
bar.set_label('Utility per expected draft player WS')
fig.suptitle('One-team preseason sensitivity to competitive strength',x=.08,ha='left',fontsize=16,y=.98)
fig.text(.08,.035,'Tanking is preferred above the threshold; competing below it. Each cell is a separate binary comparison.\n'
         'Same fixed opponents and counterfactual 2019 lottery. Holding tanking probability fixed changes the implied relative effect.',
         fontsize=9,color='#485463')
fig.subplots_adjust(left=.08,right=.95,top=.80,bottom=.23,wspace=.42)
output=ROOT/'figures/season'
output.mkdir(parents=True,exist_ok=True)
for suffix in ('pdf','png'):
    fig.savefig(output/f'team_strength_sensitivity.{suffix}',dpi=180,facecolor='white')
print(output/'team_strength_sensitivity.png')
