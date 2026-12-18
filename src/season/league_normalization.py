"""Analytical pairwise score crossings and exact ranking intervals."""
import csv,hashlib,json,itertools
from collections import defaultdict
from .league_objectives import KEY,OUT
from .equilibrium_efficiency import ROOT,read

def crossing(dc,dd):
    # Delta L = lambda*dc + (1-lambda)*dd.
    den=dc-dd
    if abs(den)<1e-14:return None
    x=-dd/den
    return max(0.,min(1.,x)) if -1e-12<=x<=1+1e-12 else None

def ranking(years,scale,w):
    v={y:[w*float(r['expected_competing_teams'])/2+(1-w)*float(r['weak_target_mean_draft_ws'])/scale for r in eq] for y,eq in years.items()}
    lo=min(v['2027'])-max(v['2019']);hi=max(v['2027'])-min(v['2019'])
    label='2027 robustly higher' if lo>1e-10 else '2019 robustly higher' if hi< -1e-10 else 'equal' if abs(lo)<1e-10 and abs(hi)<1e-10 else 'selection dependent or tied'
    return label,lo,hi

def write(name,rows):
    with (OUT/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    groups=defaultdict(lambda:defaultdict(list));scales=defaultdict(float)
    for r in read('results/season/equilibrium_efficiency/profiles.csv'):
        k=tuple(r[x] for x in KEY);scales[k]=max(scales[k],float(r['weak_target_mean_draft_ws']))
    for r in read('results/season/equilibrium_efficiency/equilibria.csv'):
        k=tuple(r[x] for x in KEY)
        if tuple(map(float,k[-2:])) in ((.05,.05),(.115,.115),(.15,.15),(.25,.25),(.05,.15),(.15,.05),(.1,.25),(.25,.1)):groups[k][r['mechanism']].append(r)
    fixed=max(float(r['d_p']) for r in read('data/processed/season/draft_pick_values.csv'))
    roots=[];intervals=[];scores=[];checks=0
    for k,years in sorted(groups.items()):
        for norm,scale in (('scenario_max',scales[k]),('fixed_pick_max',fixed)):
            base=dict(zip(KEY,k))|dict(normalization=norm,assistance_scale_ws=scale)
            cuts={0.,1.}
            for a,b in itertools.product(years['2019'],years['2027']):
                dc=(float(b['expected_competing_teams'])-float(a['expected_competing_teams']))/2
                raw=float(b['weak_target_mean_draft_ws'])-float(a['weak_target_mean_draft_ws']);dd=raw/scale
                x=crossing(dc,dd)
                if x is not None:
                    assert abs(x*dc+(1-x)*dd)<1e-9;cuts.add(x);checks+=1
                roots.append(base|dict(equilibrium_2019=a['equilibrium'],equilibrium_2027=b['equilibrium'],competition_difference=dc,assistance_difference_ws=raw,crossing_lambda=x,identical_score_lines=abs(dc)<1e-12 and abs(dd)<1e-12))
            cuts=sorted(cuts)
            for l,h in zip(cuts,cuts[1:]):
                if h-l<1e-12:continue
                label,_,_=ranking(years,scale,(l+h)/2)
                intervals.append(base|dict(lambda_lower=l,lambda_upper=h,ranking_in_open_interval=label))
            for w in sorted(set(cuts)|{j/100 for j in range(101)}):
                label,lo,hi=ranking(years,scale,w)
                scores.append(base|dict(competition_weight=w,difference_min=lo,difference_max=hi,ranking=label))
    write('exact_pairwise_crossings',roots);write('exact_ranking_intervals',intervals);write('normalization_scores',scores)
    selected=[r for r in roots if r['environment']=='same' and r['strength_A']==r['strength_B']=='43' and float(r['tank_probability'])==.2 and float(r['eta_A'])==float(r['eta_B'])==.15]
    write('baseline_exact_crossings',selected)
    import os
    os.environ.setdefault('MPLCONFIGDIR','/tmp/econcs-matplotlib')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,axs=plt.subplots(1,2,figsize=(11,4),sharey=True)
    for ax,eta in zip(axs,(.15,.25)):
        for norm,color,label in (('scenario_max','#277da8','Scenario maximum'),('fixed_pick_max','#d16536','Fixed maximum pick value')):
            s=[r for r in scores if r['environment']=='same' and r['strength_A']==r['strength_B']=='43' and float(r['tank_probability'])==.2 and float(r['eta_A'])==float(r['eta_B'])==eta and r['normalization']==norm]
            x=[r['competition_weight'] for r in s];lo=[r['difference_min'] for r in s];hi=[r['difference_max'] for r in s]
            ax.plot(x,lo,color=color,label=label);ax.plot(x,hi,color=color);ax.fill_between(x,lo,hi,color=color,alpha=.18)
        ax.axhline(0,color='black',lw=.8);ax.set_xlabel('League competition weight lambda');ax.set_title(f'Team eta A = eta B = {eta}');ax.grid(alpha=.2)
    axs[0].set_ylabel('2027 score minus 2019 score\n(band retains equilibrium selection)');axs[0].legend(fontsize=8)
    fig.suptitle('Normalization changes the numerical crossing\nSame-conference 43/43, tanking probability 20%')
    fig.text(.5,.01,'Entire band above zero: 2027 higher for all returned equilibria. Below zero: 2019 higher. Otherwise selection dependent or tied.',ha='center',fontsize=8)
    fig.tight_layout(rect=(0,.06,1,.9));fig.savefig(ROOT/'figures/season/league_normalization_sensitivity.pdf');plt.close(fig)
    inputs=['src/season/league_normalization.py','results/season/equilibrium_efficiency/profiles.csv','results/season/equilibrium_efficiency/equilibria.csv','data/processed/season/draft_pick_values.csv']
    (OUT/'normalization_validation.json').write_text(json.dumps(dict(passed=True,scenario_pairs=len(groups),pairwise_crossings_checked=checks,fixed_scale_ws=fixed,scope='Analytical roots on saved floating-point inputs, not statistical confidence or exact rational arithmetic; all returned pure/interior mixed equilibria; boundary mixed continua omitted',provenance=[dict(path=p,sha256=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()) for p in inputs]),indent=2)+'\n')
    print(json.dumps(selected,indent=2))
if __name__=='__main__':main()
