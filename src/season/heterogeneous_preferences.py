"""Independent eta_A/eta_B on saved paired season outcomes; no new season model."""
import csv,gzip,hashlib,json
from pathlib import Path
from .two_team import ACTIONS,solve
from .dominant_strategies import classify
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/season/heterogeneous_preferences'
def read(path):
    with (ROOT/path).open() as f:return list(csv.DictReader(f))
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    spec=json.loads((ROOT/'config/season/heterogeneous_preferences.json').read_text())
    grid=[round(spec['eta_start']+j*spec['eta_step'],6) for j in range(round((spec['eta_stop']-spec['eta_start'])/spec['eta_step'])+1)]
    raw=read('results/season/mechanism_tank_sensitivity/action_outcomes.csv')
    old=read('results/season/mechanism_tank_sensitivity/equilibria.csv')
    ref={(r['environment'],int(r['strength_A']),int(r['strength_B']),r['mechanism'],float(r['eta'])):r for r in old if float(r['tank_probability'])==spec['tank_probability']}
    regions=[];examples=[];counts={};total=0;diagonal=0
    fields=['environment','strength_A','strength_B','mechanism','eta_A','eta_B','pure_equilibria','interior_mixed_A_competes','interior_mixed_B_competes','dominance_A','dominance_B']
    with gzip.open(OUT/'equilibria.csv.gz','wt',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader()
        for sa,sb in spec['strength_pairs']:
            for env in ('same','different'):
                for year in ('2019','2027'):
                    base={'environment':env,'strength_A':sa,'strength_B':sb,'mechanism':year}
                    selected=[r for r in raw if (int(r['strength_A']),int(r['strength_B']))==(sa,sb) and r['environment']==env and r['mechanism']==year and float(r['tank_probability'])==spec['tank_probability']]
                    assert len(selected)==8
                    payoffs={p:[{'playoff_probability':float(next(r for r in selected if r['profile']==p and r['team']==t)['playoff_probability']),'draft_ws':float(next(r for r in selected if r['profile']==p and r['team']==t)['expected_draft_ws'])} for t in 'AB'] for p in ACTIONS}
                    for eb in grid:
                        previous=None;start=None
                        for ea in grid:
                            u,br,pure,mix=solve(payoffs,ea,eta_b=eb)
                            assert pure or mix is not None
                            label=';'.join(pure)
                            dom=[]
                            for i in range(2):
                                gaps={o:g for j,o,a,g in br if j==i};dom.append(classify(gaps['C'],gaps['T']))
                            for p in pure:
                                for i in range(2):
                                    alt=list(p);alt[i]='T' if p[i]=='C' else 'C'
                                    assert u[p][i]>=u[''.join(alt)][i]-1e-10
                            if mix:
                                x,y=mix
                                assert abs(y*(u['CC'][0]-u['TC'][0])+(1-y)*(u['CT'][0]-u['TT'][0]))<1e-10
                                assert abs(x*(u['CC'][1]-u['CT'][1])+(1-x)*(u['TC'][1]-u['TT'][1]))<1e-10
                            if ea==eb:
                                original=ref[env,sa,sb,year,ea];assert label==original['pure_equilibria'];diagonal+=1
                                for i,key in enumerate(('interior_mixed_A_competes','interior_mixed_B_competes')):
                                    assert (mix is None)==(original[key]=='')
                                    if mix:assert abs(mix[i]-float(original[key]))<1e-10
                            writer.writerow(base|{'eta_A':ea,'eta_B':eb,'pure_equilibria':label,'interior_mixed_A_competes':mix[0] if mix else None,'interior_mixed_B_competes':mix[1] if mix else None,'dominance_A':dom[0],'dominance_B':dom[1]})
                            if (ea,eb) in ((.05,.15),(.15,.05),(.1,.25),(.25,.1),(.15,.15),(.25,.25)):
                                examples.append(base|{'eta_A':ea,'eta_B':eb,'pure_equilibria':label,'dominance_A':dom[0],'dominance_B':dom[1]})
                            # Inclusive index runs retain every grid cell without a giant plain CSV.
                            if label!=previous:
                                if previous is not None:regions.append(base|{'eta_B':eb,'eta_A_start':start,'eta_A_stop':last,'pure_equilibria':previous})
                                start=ea;previous=label
                            last=ea;total+=1
                            key=f'{env}_{sa}_{sb}_{year}_{label}';counts[key]=counts.get(key,0)+1
                        regions.append(base|{'eta_B':eb,'eta_A_start':start,'eta_A_stop':last,'pure_equilibria':previous})
                    print(env,sa,sb,year,'complete',flush=True)
    for name,rows in [('equilibrium_regions',regions),('examples',examples)]:
        with (OUT/f'{name}.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    inputs=['config/season/heterogeneous_preferences.json','results/season/mechanism_tank_sensitivity/action_outcomes.csv','results/season/mechanism_tank_sensitivity/equilibria.csv','src/season/two_team.py']
    (OUT/'provenance.json').write_text(json.dumps([{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in inputs],indent=2)+'\n')
    (OUT/'parameters.json').write_text(json.dumps(spec|{'grid':grid,'method':'Reweight existing physical outcomes separately; no new season enumeration'},indent=2)+'\n')
    (OUT/'validation.json').write_text(json.dumps({'passed':True,'grid_cases':total,'diagonal_cases_reproduced':diagonal,'checks':['old scalar solver calls unchanged','all diagonal pure and strict interior mixed equilibria reproduce saved results','both unilateral Nash inequalities checked','strict interior mixed indifference checked','dominance uses both opponent-action gaps'],'equilibrium_cell_counts':counts,'scope':'Grid counts are not population frequencies; boundary mixed continua are not enumerated'},indent=2)+'\n')
    lines=['# Independent preference weights','', 'Profiles ordered A,B. p_T=.20; eta_A and eta_B independently vary over 0–.30 in .001 steps.','', '| Setting | Strengths A/B | Rule | eta_A | eta_B | Pure Nash |','|---|---|---|---:|---:|---|']
    for r in examples:lines.append(f"| {r['environment']} | {r['strength_A']}/{r['strength_B']} | {r['mechanism']} | {r['eta_A']:.2f} | {r['eta_B']:.2f} | {r['pure_equilibria']} |")
    (OUT/'summary.md').write_text('\n'.join(lines)+'\n')
    print('validated',total,'cases;',diagonal,'diagonal matches')
if __name__=='__main__':main()
