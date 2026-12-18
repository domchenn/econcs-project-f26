"""Evaluate saved season games; no new season dynamics or estimated welfare."""
import csv, hashlib, itertools, json
from pathlib import Path
from .two_team import solve, ACTIONS
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/season/equilibrium_efficiency'
TOL=1e-9

def read(p):
    with (ROOT/p).open() as f:return list(csv.DictReader(f))
def write(name,rows):
    with (OUT/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def dominates(a,b):return all(x>=y-TOL for x,y in zip(a,b)) and any(x>y+TOL for x,y in zip(a,b))
def lottery_improvement(u,point):
    """Max sum improvement subject to both players weakly improving.

    Feasible polygon vertices are original payoff vertices, original edges
    intersecting either player's participation constraint, or point itself.
    Enumerating all original chords includes every convex hull edge.
    """
    candidates=[point]+list(u.values())
    for a,b in itertools.combinations(u.values(),2):
        for i in (0,1):
            if abs(a[i]-b[i])>TOL:
                t=(point[i]-b[i])/(a[i]-b[i])
                if 0<=t<=1:candidates.append([t*a[j]+(1-t)*b[j] for j in (0,1)])
    return max(sum(v)-sum(point) for v in candidates if all(v[i]>=point[i]-TOL for i in (0,1)))
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    sources=['results/season/mechanism_robustness/action_outcomes.csv','results/season/mechanism_unequal/action_outcomes.csv','results/season/mechanism_tank_sensitivity/action_outcomes.csv']
    groups={}
    for path in sources:
        for r in read(path):
            sa=int(r.get('strength_A',r.get('strength_wins')));sb=int(r.get('strength_B',r.get('strength_wins')))
            key=(r['environment'],sa,sb,float(r.get('tank_probability',.2)),r['mechanism'])
            cell=groups.setdefault(key,{})
            value={'playoff_probability':float(r['playoff_probability']),'draft_ws':float(r['expected_draft_ws'])}
            ck=(r['profile'],r['team'])
            if ck in cell:assert all(abs(cell[ck][k]-v)<1e-8 for k,v in value.items())
            cell[ck]=value
    profiles=[];equilibria=[];checks=0
    for key,cell in sorted(groups.items()):
        env,sa,sb,pt,year=key
        base=dict(environment=env,strength_A=sa,strength_B=sb,tank_probability=pt,mechanism=year)
        pay={p:[cell[p,t] for t in 'AB'] for p in ACTIONS}
        weights=[(i/1000,i/1000) for i in range(301)]+[(.05,.15),(.15,.05),(.1,.25),(.25,.1)]
        weak=[0] if sa<sb else [1] if sb<sa else [0,1]
        league={p:(p.count('C'),sum(pay[p][i]['draft_ws'] for i in weak)/len(weak)) for p in ACTIONS}
        frontier=';'.join(p for p in ACTIONS if not any(dominates(league[q],league[p]) for q in ACTIONS))
        for ea,eb in weights:
            u,_,pure,mix=solve(pay,ea,eta_b=eb)
            best=max(map(sum,u.values())); opt=';'.join(p for p in ACTIONS if abs(sum(u[p])-best)<TOL)
            context=base|dict(eta_A=ea,eta_B=eb,team_sum_optimal_profiles=opt,league_pure_frontier=frontier)
            for p in ACTIONS:
                profiles.append(context|dict(profile=p,utility_A=u[p][0],utility_B=u[p][1],combined_team_utility=sum(u[p]),pure_nash=p in pure,pareto_dominators=';'.join(q for q in ACTIONS if dominates(u[q],u[p])),competing_teams=league[p][0],weak_target_mean_draft_ws=league[p][1]))
            candidates=[(p,{q:float(q==p) for q in ACTIONS}) for p in pure]
            if mix:
                x,y=mix;candidates.append(('interior_mixed',dict(CC=x*y,CT=x*(1-y),TC=(1-x)*y,TT=(1-x)*(1-y))))
            assert candidates
            for label,dist in candidates:
                point=[sum(dist[p]*u[p][i] for p in ACTIONS) for i in (0,1)]
                gap=max(0,best-sum(point)); gain=lottery_improvement(u,point)
                assert gap>=gain-1e-8
                equilibria.append(context|dict(equilibrium=label,utility_A=point[0],utility_B=point[1],combined_team_utility=sum(point),optimal_team_sum=best,team_sum_gap=gap,pareto_dominated_by_pure=';'.join(p for p in ACTIONS if dominates(u[p],point)),pareto_improvement_over_lotteries=gain,expected_competing_teams=sum(dist[p]*league[p][0] for p in ACTIONS),weak_target_mean_draft_ws=sum(dist[p]*league[p][1] for p in ACTIONS)))
            checks+=1
    write('profiles',profiles);write('equilibria',equilibria)
    selected=[r for r in equilibria if (r['eta_A'],r['eta_B']) in ((.05,.05),(.115,.115),(.15,.15),(.25,.25),(.05,.15),(.15,.05),(.1,.25),(.25,.1))]
    write('selected_equilibria',selected)
    values=[float(r['d_p']) for r in read('data/processed/season/draft_pick_values.csv')]
    allocation=[]
    for year in ('2019','2027'):
        matrix=read(f'results/lottery_{year}_exact.csv')
        for i,row in enumerate(matrix):
            probs=list(map(float,row.values()));assert abs(sum(probs)-1)<2e-7
            allocation.append(dict(mechanism=year,eligibility_row=i+1,expected_draft_ws=sum(p*v for p,v in zip(probs,values)),first_pick_probability=probs[0],bottom_three=i<3))
    write('conditional_allocations',allocation)
    inputs=sources+['data/processed/season/draft_pick_values.csv','results/lottery_2019_exact.csv','results/lottery_2027_exact.csv','src/season/two_team.py','src/season/equilibrium_efficiency.py']
    (OUT/'provenance.json').write_text(json.dumps([dict(path=p,sha256=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()) for p in inputs],indent=2)+'\n')
    (OUT/'validation.json').write_text(json.dumps(dict(passed=True,physical_games=len(groups),preference_cases=checks,equilibrium_records=len(equilibria),checks=['overlapping saved physical outcomes agree','every game has a returned Nash equilibrium','lottery Pareto gain bounded by utilitarian optimum gap','allocation row probability normalization'],scope='Pure and strict interior mixed Nash; boundary mixed continua not enumerated. Pareto lotteries are planner benchmarks, not necessarily incentive compatible.'),indent=2)+'\n')
    lines=['# Equilibrium efficiency: computed summary','',f'{len(groups)} physical games; {checks} preference cases. Cases are scenario checks, not population frequencies.','', '| Rule | Pure NE records with positive team-sum gap | Pure NE records Pareto dominated by feasible lottery |','|---|---:|---:|']
    for year in ('2019','2027'):
        rows=[r for r in equilibria if r['mechanism']==year and r['equilibrium']!='interior_mixed']
        lines.append(f"| {year} | {sum(r['team_sum_gap']>TOL for r in rows)}/{len(rows)} | {sum(r['pareto_improvement_over_lotteries']>TOL for r in rows)}/{len(rows)} |")
    lines+=['','## Bottom-three conditional allocation (not an equilibrium comparison)']
    for year in ('2019','2027'):
        rows=[r for r in allocation if r['mechanism']==year and r['bottom_three']]
        lines.append(f"- {year}: mean expected draft WS {sum(r['expected_draft_ws'] for r in rows)/3:.4f}; mean first-pick probability {sum(r['first_pick_probability'] for r in rows)/3:.4%}.")
    (OUT/'summary.md').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines))
if __name__=='__main__':main()
