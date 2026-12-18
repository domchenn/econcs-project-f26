"""Revalue saved 30-pick exposures; do not regenerate seasons."""
import csv,json,hashlib,os
from collections import defaultdict
from .equilibrium_efficiency import ROOT,read
from .two_team import solve,ACTIONS
from .league_normalization import crossing
OUT=ROOT/'results/season/valuation_robustness'
def pava(values,weights):
    blocks=[]
    for i,(v,w) in enumerate(zip(values,weights)):
        blocks.append([i,i+1,v*w,w])
        while len(blocks)>1 and blocks[-2][2]/blocks[-2][3]<blocks[-1][2]/blocks[-1][3]:
            b=blocks.pop();a=blocks.pop();blocks.append([a[0],b[1],a[2]+b[2],a[3]+b[3]])
    result=[0.]*len(values)
    for a,b,s,w in blocks:result[a:b]=[s/w]*(b-a)
    return result

def write(name,rows):
    with (OUT/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    historical=read('level1/data/processed/historical_draft_values.csv')
    assert all(r['career_seasons']=='4' for r in historical)
    curves={};audit=[]
    baseline=[float(r['d_p']) for r in read('data/processed/season/draft_pick_values.csv')]
    for label,lo,hi in [('raw',2000,2022),('early',2000,2010),('modern',2011,2022)]:
        groups={p:[float(r['player_ws']) for r in historical if int(r['pick'])==p and lo<=int(r['year'])<=hi] for p in range(1,31)}
        assert all(groups.values())
        curves[label]=[sum(groups[p])/len(groups[p]) for p in range(1,31)]
        for p in range(1,31):audit.append(dict(valuation=label,pick=p,observations=len(groups[p]),value_ws=curves[label][p-1]))
    err=max(abs(a-b) for a,b in zip(baseline,curves['raw']));assert err<1e-10
    curves['isotonic']=pava(curves['raw'],[r['observations'] for r in audit if r['valuation']=='raw'])
    for p,v in enumerate(curves['isotonic'],1):audit.append(dict(valuation='isotonic',pick=p,observations=next(r['observations'] for r in audit if r['valuation']=='raw' and r['pick']==p),value_ws=v))
    rawmean=sum(curves['raw'])/30; modernmean=sum(curves['modern'])/30
    factor=rawmean/modernmean
    curves['modern_mean_matched']=[v*factor for v in curves['modern']]
    curves['raw_modern_level']=[v/factor for v in curves['raw']]
    assert abs(sum(curves['modern_mean_matched'])/30-rawmean)<1e-12
    assert abs(sum(curves['raw_modern_level'])/30-modernmean)<1e-12
    for label,original in [('modern_mean_matched','modern'),('raw_modern_level','raw')]:
        for p,v in enumerate(curves[label],1):
            audit.append(dict(valuation=label,pick=p,observations=next(r['observations'] for r in audit if r['valuation']==original and r['pick']==p),value_ws=v))
    (OUT/'level_shape_parameters.json').write_text(json.dumps(dict(baseline_mean_ws=rawmean,modern_mean_ws=modernmean,modern_rescaling_factor=factor,mean_definition='Equal-weight mean over picks1–30, not observation-weighted or equilibrium-weighted',scope='Multiplicative level-shape diagnostic; no causal era attribution'),indent=2)+'\n')
    cells={};provenance=[]
    for study in ('mechanism_robustness','mechanism_unequal','mechanism_tank_sensitivity'):
        for name in ('action_outcomes','pick_distributions'):
            path=f'results/season/{study}/{name}.csv';provenance.append(path)
            for r in read(path):
                key=(r['environment'],int(r.get('strength_A',r.get('strength_wins'))),int(r.get('strength_B',r.get('strength_wins'))),float(r.get('tank_probability',.2)),r['mechanism'],r['profile'],r['team'])
                cell=cells.setdefault(key,{'picks':{}})
                if name=='action_outcomes':cell['q']=float(r['playoff_probability']);cell['old']=float(r['expected_draft_ws'])
                else:
                    p=int(r['pick']);v=float(r['probability'])
                    if p in cell['picks']:assert abs(cell['picks'][p]-v)<1e-8
                    cell['picks'][p]=v
    outcomes=[];games=defaultdict(dict);thresholds=[];eqrows=[];crosses=[];rawerr=0
    for key,cell in sorted(cells.items()):
        assert len(cell['picks'])==30 and abs(sum(cell['picks'].values())-1)<1e-7
        env,sa,sb,pt,year,profile,team=key
        base=dict(environment=env,strength_A=sa,strength_B=sb,tank_probability=pt,mechanism=year)
        for label,curve in curves.items():
            d=sum(v*curve[p-1] for p,v in cell['picks'].items())
            if label=='raw':rawerr=max(rawerr,abs(d-cell['old']))
            outcomes.append(base|dict(valuation=label,profile=profile,team=team,playoff_probability=cell['q'],expected_draft_ws=d))
            games[key[:5]+(label,)][profile,team]={'playoff_probability':cell['q'],'draft_ws':d}
    assert rawerr<1e-8
    for key,cell in games.items():
        env,sa,sb,pt,year,label=key;base=dict(environment=env,strength_A=sa,strength_B=sb,tank_probability=pt,mechanism=year,valuation=label)
        pay={p:[cell[p,t] for t in 'AB'] for p in ACTIONS}
        for i,t in enumerate('AB'):
            for opp in 'CT':
                c='C'+opp if i==0 else opp+'C';q='T'+opp if i==0 else opp+'T'
                loss=pay[c][i]['playoff_probability']-pay[q][i]['playoff_probability'];gain=pay[q][i]['draft_ws']-pay[c][i]['draft_ws']
                thresholds.append(base|dict(team=t,opponent=opp,playoff_loss=loss,draft_gain=gain,eta_threshold=loss/gain if gain>1e-12 else None))
        for j in range(301):
            eta=j/1000;u,_,pure,mix=solve(pay,eta)
            eqrows.append(base|dict(eta=eta,pure_equilibria=';'.join(pure),mixed_A_competes=mix[0] if mix else None,mixed_B_competes=mix[1] if mix else None))
    # Matched league crossings at representative common preferences, all returned equilibria.
    grouped=defaultdict(dict)
    for k,p in games.items():grouped[k[:4]+(k[5],)][k[4]]=p
    for key,years in grouped.items():
        env,sa,sb,pt,label=key;weak=[0] if sa<sb else [1] if sb<sa else [0,1]
        def assistance(p):return sum(p[i]['draft_ws'] for i in weak)/len(weak)
        pays={y:{p:[cell[p,t] for t in 'AB'] for p in ACTIONS} for y,cell in years.items()}
        scale=max(assistance(p) for pay in pays.values() for p in pay.values())
        for eta in (.15,.25):
            candidates={}
            for y,pay in pays.items():
                _,_,pure,mix=solve(pay,eta);candidates[y]=[(p,float(p.count('C')),assistance(pay[p])) for p in pure]
                if mix:
                    x,z=mix;dist=dict(CC=x*z,CT=x*(1-z),TC=(1-x)*z,TT=(1-x)*(1-z))
                    candidates[y].append(('interior_mixed',x+z,sum(dist[p]*assistance(pay[p]) for p in ACTIONS)))
            for norm,s in [('scenario_max',scale),('fixed_pick_max',max(curves[label]))]:
                for a,c,d in candidates['2019']:
                    for b,e,f in candidates['2027']:
                        crosses.append(dict(environment=env,strength_A=sa,strength_B=sb,tank_probability=pt,valuation=label,eta=eta,normalization=norm,scale_ws=s,equilibrium_2019=a,equilibrium_2027=b,crossing_lambda=crossing((e-c)/2,(f-d)/s)))
    for name,rows in [('valuation_curves',audit),('action_outcomes',outcomes),('conditional_thresholds',thresholds),('equilibria',eqrows),('league_pairwise_crossings',crosses)]:write(name,rows)
    lines=['# Draft valuation robustness','',f'Raw historical reconstruction maximum error: {err:.3g}; saved action reward reproduction error: {rawerr:.3g}.','', '| Curve | eta=.15 TT -> CC, pT=.20 | Smaller reform draft gain |','|---|---:|---:|']
    for label in curves:
        es=[r for r in eqrows if r['valuation']==label and r['eta']==.15 and r['tank_probability']==.2]
        pairs=defaultdict(dict)
        for r in es:pairs[r['environment'],r['strength_A'],r['strength_B']][r['mechanism']]=r['pure_equilibria']
        ts=defaultdict(dict)
        for r in thresholds:
            if r['valuation']==label:ts[r['environment'],r['strength_A'],r['strength_B'],r['tank_probability'],r['team'],r['opponent']][r['mechanism']]=r
        n=sum(p['2019']=='TT' and p['2027']=='CC' for p in pairs.values());sm=sum(p['2027']['draft_gain']<p['2019']['draft_gain']-1e-10 for p in ts.values())
        lines.append(f'| {label} | {n}/{len(pairs)} | {sm}/{len(ts)} |')
    (OUT/'summary.md').write_text('\n'.join(lines)+'\n');print('\n'.join(lines))
    inputs=provenance+['level1/data/processed/historical_draft_values.csv','data/processed/season/draft_pick_values.csv','src/season/valuation_robustness.py']
    (OUT/'validation.json').write_text(json.dumps(dict(passed=True,curves=len(curves),physical_games=len(games)//len(curves),raw_value_error=err,raw_reward_error=rawerr,provenance=[dict(path=p,sha256=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()) for p in inputs]),indent=2)+'\n')
if __name__=='__main__':main()
