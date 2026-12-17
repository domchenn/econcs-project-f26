"""Unequal-strength mechanism comparison across the common preference grid."""
import csv
import os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'results/season/.matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
from matplotlib.patches import Patch

def read(name):
    with (ROOT/f'results/season/mechanism_unequal/{name}.csv').open() as f:return list(csv.DictReader(f))

def figures():
    eq=read('equilibria')
    palette={'CC':'#2878A5','CT':'#E8AF38','TC':'#B58AC0','TT':'#D2673A','CT;TC':'#75A56D','CC;TT':'#765A85','No pure':'#AAAAAA'}
    categories=sorted({r['pure_equilibria'] or 'No pure' for r in eq})
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,axes=plt.subplots(2,2,figsize=(12,7.2),sharex=True,sharey=True)
    for i,year in enumerate(('2019','2027')):
        for j,env in enumerate(('same','different')):
            grid=[[categories.index(r['pure_equilibria'] or 'No pure') for r in eq if r['mechanism']==year and r['environment']==env and (int(r['strength_A']),int(r['strength_B']))==s] for s in ((35,43),(43,50))]
            ax=axes[i,j]
            ax.imshow(grid,aspect='auto',origin='lower',extent=(-.0005,.3005,-.5,1.5),interpolation='nearest',cmap=ListedColormap([palette[c] for c in categories]),norm=BoundaryNorm([k-.5 for k in range(len(categories)+1)],len(categories)))
            ax.set_title(f'{"Modeled 2027" if year=="2027" else "2019"} | {env} conference')
            ax.set_yticks(range(2),['35 / 43','43 / 50']);ax.set_xticks([0,.05,.1,.15,.2,.25,.3])
    for ax in axes[:,0]:ax.set_ylabel('Competing strengths: A / B')
    for ax in axes[1]:ax.set_xlabel(r'Common draft-value weight $\eta$')
    fig.suptitle('Different strengths: which team competes and which team tanks?',fontsize=15)
    fig.legend(handles=[Patch(color=palette[c],label='{'+c.replace(';',', ')+'}' if ';' in c else c) for c in categories],loc='lower center',ncol=len(categories),bbox_to_anchor=(.5,.055),frameon=False)
    fig.text(.5,.02,'First letter = A; second = B. C = compete; T = tank. Colors identify pure Nash equilibria. Same physical outcomes across mechanisms.',ha='center',fontsize=9)
    fig.subplots_adjust(left=.08,right=.98,top=.88,bottom=.19,wspace=.12,hspace=.27)
    yield 'mechanism_unequal_equilibria',fig

def main():
    for name,fig in figures():
        path=ROOT/f'figures/season/{name}.pdf';fig.savefig(path,bbox_inches='tight');plt.close(fig);print(path)
if __name__=='__main__':main()
