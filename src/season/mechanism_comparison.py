"""Matched 2019/2027 exposure using identical full Play-In paths and records.

2027 uses the repository's modeled baseline matrix, not a newly verified
NBA drawing algorithm. Historical pick restrictions are assumed nonbinding.
"""
import csv
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path
from .two_team import Exposure,ACTIONS,joint_records,solve
from .dominant_strategies import classify

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/season/mechanism_comparison'
CATEGORIES=('worst_three','other_non_playin','seed_9_10','loser_7_8','outside_lottery')

def playin_paths(teams):
    """Preserve the first 7/8 loser even if the final qualifiers are identical."""
    direct=frozenset(teams[:6]);s7,s8,s9,s10=teams[6:10]
    for first,second,last in itertools.product((0,1),repeat=3):
        winner,loser=(s7,s8) if first==0 else (s8,s7)
        winner910=s9 if second==0 else s10
        yield direct|{winner,loser if last==0 else winner910},loser

def eligibility(order,conferences,east,west):
    ranked={c:tuple(t for t in reversed(order) if conferences[t]==c) for c in ('East','West')}
    nonplay={t for c in ranked for t in ranked[c][10:]}
    low=[t for t in order if t in nonplay]
    assert len(low)==10
    groups=(set(low[:3]),set(low[3:]),{t for c in ranked for t in ranked[c][8:10]}, {east[1],west[1]})
    assert [len(g) for g in groups]==[3,7,4,2]
    lottery=set.union(*groups)
    assert len(lottery)==16
    qualifiers=east[0]|west[0]
    assert len(qualifiers)==16 and len(lottery&qualifiers)==2
    outside=set(order)-lottery
    assert len(outside)==14 and outside<=qualifiers
    return {t:i for i,g in enumerate(groups+(outside,)) for t in g},qualifiers

class PairedExposure(Exposure):
    def __init__(self,background,conferences,lottery19,lottery27):
        self.lottery27=lottery27
        super().__init__(background,conferences,lottery19)

    def order_exposure(self,order):
        if order in self.cache:return self.cache[order]
        ranks={c:tuple(t for t in reversed(order) if self.conferences[t]==c) for c in ('East','West')}
        paths=[tuple(playin_paths(ranks[c])) for c in ('East','West')]
        slot19=[[0.0]*30 for _ in range(2)]
        slot27=[[0.0]*30 for _ in range(2)]
        states=[0.0]*4;cats=[[0.0]*5 for _ in range(2)];overlap=[0.0]*2
        for east,west in itertools.product(*paths):
            categories,qualifiers=eligibility(order,self.conferences,east,west)
            non19=[t for t in order if t not in qualifiers];play19=[t for t in order if t in qualifiers]
            outside27=[t for t in order if categories[t]==4]
            states[2*int('A' in qualifiers)+int('B' in qualifiers)]+=1/64
            for i,t in enumerate('AB'):
                index19=14+play19.index(t) if t in qualifiers else non19.index(t)
                slot19[i][index19]+=1/64
                category=categories[t];cats[i][category]+=1/64
                if category<4:
                    # Slots 0,3,10,14 are category representatives; baseline rows are symmetric.
                    slot27[i][(0,3,10,14)[category]]+=1/64
                    if t in qualifiers:overlap[i]+=1/64
                else:slot27[i][16+outside27.index(t)]+=1/64
        picks19=[];picks27=[]
        for i in range(2):
            p19=[sum(slot19[i][r]*self.lottery[r][p] for r in range(14)) for p in range(14)]+slot19[i][14:]
            p27=[sum(slot27[i][r]*self.lottery27[r][p] for r in (0,3,10,14)) for p in range(16)]+slot27[i][16:]
            q=sum(states[s] for s in range(4) if (s//2 if i==0 else s%2))
            assert abs(sum(p19)-1)<1e-7 and abs(sum(p27)-1)<1e-7
            assert abs(sum(p19[14:])-q)<1e-12
            assert abs(sum(p27[16:])+overlap[i]-q)<1e-12
            picks19+=p19;picks27+=p27
        result=picks19+picks27+states+cats[0]+cats[1]+overlap
        self.cache[order]=result
        return result

    def evaluate_pair(self,joint,values):
        aggregate=[0.0]*136
        for a,row in enumerate(joint):
            for b,mass in enumerate(row):
                if mass:
                    for k,v in enumerate(self.grid[a*83+b]):aggregate[k]+=mass*v
        pairs={}
        for mechanism,start in [('2019',0),('2027',60)]:
            pairs[mechanism]=[]
            for i in range(2):
                p=aggregate[start+i*30:start+(i+1)*30]
                q=sum(aggregate[120+s] for s in range(4) if (s//2 if i==0 else s%2))
                assert abs(sum(p)-1)<1e-7
                pairs[mechanism].append({'playoff_probability':q,'draft_ws':sum(x*v for x,v in zip(p,values)),'picks':p})
        for i in range(2):
            cats=aggregate[124+5*i:129+5*i];q=pairs['2019'][i]['playoff_probability'];overlap=aggregate[134+i]
            assert abs(sum(cats)-1)<1e-9
            assert abs(sum(pairs['2027'][i]['picks'][:16])-sum(cats[:4]))<1e-7
            assert abs(cats[4]+overlap-q)<1e-9
        return pairs,aggregate[124:134],aggregate[134:]

def save(name,rows):
    with (OUT/f'{name}.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    config=json.loads((ROOT/'config/season/two_team.json').read_text())
    forecast=json.loads((ROOT/'config/season/warriors_preseason.json').read_text())
    matrices={}
    for year,n in [('2019',14),('2027',16)]:
        with (ROOT/f'results/lottery_{year}_exact.csv').open() as f: matrices[year]=[[float(v) for v in row.values()] for row in csv.DictReader(f)]
        assert len(matrices[year])==n and all(len(row)==n and abs(sum(row)-1)<1e-7 for row in matrices[year])
    for year,matrix in matrices.items():
        assert all(abs(sum(row[p] for row in matrix)-1)<1e-7 for p in range(len(matrix)))
    for lo,hi in [(0,3),(3,10),(10,14),(14,16)]:
        assert all(max(abs(a-b) for a,b in zip(matrices['2027'][lo],row))<1e-8 for row in matrices['2027'][lo:hi])
    assert all(v==0 for row in matrices['2027'][:3] for v in row[12:])
    with (ROOT/'data/processed/season/draft_pick_values.csv').open() as f: val={int(r['pick']):float(r['d_p']) for r in csv.DictReader(f)}
    values=[val[p] for p in range(1,31)]
    with (ROOT/'results/season/two_team/action_outcomes.csv').open() as f: original={(r['environment'],r['profile'],r['team']):r for r in csv.DictReader(f) if int(r['strength_wins'])==43}
    with (ROOT/'results/season/two_team/pick_distributions.csv').open() as f: oldpicks={(r['environment'],r['profile'],r['team'],int(r['pick'])):float(r['probability']) for r in csv.DictReader(f) if int(r['strength_wins'])==43}
    with (ROOT/'results/season/two_team/equilibria.csv').open() as f: oldeq={(r['environment'],float(r['eta_A'])):r for r in csv.DictReader(f) if int(r['strength_wins'])==43}
    actions=[];pickrows=[];catrows=[];payoffrows=[];bestrows=[];eqrows=[];dominance=[];thresholds=[];comparisons=[]
    for env,definition in config['environments'].items():
        background=[(t,config['different_conference_relocation'].get(t,c) if env=='different' else c,w) for t,c,w in forecast['teams'] if t not in config['replace_slots']]
        print('Building paired exposure:',env,flush=True)
        engine=PairedExposure(background,{t:definition[t] for t in 'AB'},matrices['2019'],matrices['2027'])
        payoffs={year:{} for year in matrices}
        for profile in ACTIONS:
            pa,pb=[43/82 if a=='C' else config['tank_probability'] for a in profile]
            joint,q=joint_records(pa,pb,definition['shared_games'])
            pairs,cats,overlap=engine.evaluate_pair(joint,values)
            for i,t in enumerate('AB'):
                old=original[env,profile,t];p19=pairs['2019'][i];p27=pairs['2027'][i]
                assert abs(p19['playoff_probability']-float(old['playoff_probability']))<1e-10
                assert abs(p19['draft_ws']-float(old['expected_draft_ws']))<1e-9
                assert all(abs(v-oldpicks[env,profile,t,p+1])<1e-10 for p,v in enumerate(p19['picks']))
                base={'environment':env,'profile':profile,'team':t}
                catrows.append(base|dict(zip(CATEGORIES,cats[5*i:5*(i+1)]))|{'playoff_and_lottery_probability':overlap[i]})
                comparisons.append(base|{'playoff_probability':p19['playoff_probability'],'draft_ws_2019':p19['draft_ws'],'draft_ws_2027':p27['draft_ws'],'draft_ws_change':p27['draft_ws']-p19['draft_ws']})
            for year,pair in pairs.items():
                payoffs[year][profile]=pair
                for i,t in enumerate('AB'):
                    base={'environment':env,'mechanism':year,'profile':profile,'team':t}
                    actions.append(base|{'shared_games':definition['shared_games'],'expected_wins':(82-definition['shared_games'])*(pa if i==0 else pb)+definition['shared_games']*(q if i==0 else 1-q),'playoff_probability':pair[i]['playoff_probability'],'expected_draft_ws':pair[i]['draft_ws'],'lottery_probability':sum(pair[i]['picks'][:14 if year=='2019' else 16])})
                    pickrows.extend(base|{'pick':p+1,'probability':v} for p,v in enumerate(pair[i]['picks']))
        for year,profiles in payoffs.items():
            for i,t in enumerate('AB'):
                for opponent in 'CT':
                    c='C'+opponent if i==0 else opponent+'C';tt='T'+opponent if i==0 else opponent+'T'
                    loss=profiles[c][i]['playoff_probability']-profiles[tt][i]['playoff_probability'];gain=profiles[tt][i]['draft_ws']-profiles[c][i]['draft_ws']
                    thresholds.append({'environment':env,'mechanism':year,'team':t,'opponent_action':opponent,'playoff_loss':loss,'draft_gain':gain,'break_even_eta':loss/gain if abs(gain)>1e-12 else None,'direction':'tank above threshold' if gain>1e-12 else 'tank below threshold' if gain< -1e-12 else 'no draft difference'})
            for eta in config['eta_grid']:
                u,br,pure,mix=solve(profiles,eta)
                base={'environment':env,'mechanism':year,'eta':eta}
                payoffrows.extend(base|{'profile':p,'utility_A':v[0],'utility_B':v[1]} for p,v in u.items())
                bestrows.extend(base|{'team':'AB'[i],'opponent_action':o,'best_response':a,'utility_T_minus_C':gap} for i,o,a,gap in br)
                for i,t in enumerate('AB'):
                    gaps={o:g for j,o,a,g in br if j==i}
                    dominance.append(base|{'team':t,'classification':classify(gaps['C'],gaps['T'])})
                eqrows.append(base|{'pure_equilibria':';'.join(pure),'interior_mixed_A_competes':mix[0] if mix else None,'interior_mixed_B_competes':mix[1] if mix else None})
                assert pure or mix is not None
                if year=='2019':assert ';'.join(pure)==oldeq[env,eta]['pure_equilibria']
        print('Completed:',env,flush=True)
    for name,rows in [('action_outcomes',actions),('pick_distributions',pickrows),('eligibility_2027',catrows),('payoff_matrices',payoffrows),('best_responses',bestrows),('equilibria',eqrows),('dominant_strategies',dominance),('conditional_thresholds',thresholds),('draft_reward_comparison',comparisons)]:save(name,rows)
    inputs=['config/season/two_team.json','config/season/warriors_preseason.json','results/lottery_2019_exact.csv','results/lottery_2027_exact.csv','data/processed/season/draft_pick_values.csv']
    resolved={'strength_A':43,'strength_B':43,'tank_probability':config['tank_probability'],'eta_grid':config['eta_grid'],'environments':config['environments'],'historical_restrictions':'nonbinding baseline','top12_enforcement':'existing modeled forced-draw baseline','nonlottery_2027':'14 teams, record-ordered picks 17-30','tie_procedure':'same ordering and lottery-slot averaging approximation as prior model'}
    (OUT/'parameters.json').write_text(json.dumps(resolved,indent=2)+'\n')
    (OUT/'provenance.json').write_text(json.dumps([{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in inputs],indent=2)+'\n')
    (OUT/'validation.json').write_text(json.dumps({'passed':True,'action_profiles_per_mechanism':8,'team_outcomes':32,'equilibrium_cases':len(eqrows),'checks':['identical joint season records and full Play-In paths','2019 outcomes and pure equilibria reproduce original study','2027 category counts 3/7/4/2; 16 lottery and 14 outside','16 playoff qualifiers and exactly two playoff/lottery overlaps per path','2027 outside-lottery teams all qualify','correct pick probability mass and playoff/lottery overlap identity','category probability normalization','baseline within-category symmetry and top-12 floor','pure/mixed unilateral payoff tests from existing solver'],'limitations':['modeled 2027 drawing procedure','historical restrictions nonbinding','own picks retained','simplified ties and fixed backgrounds','equal eta grid, no full boundary mixed enumeration']},indent=2)+'\n')
    lines=['# Matched 43/43 mechanism comparison','', 'Same physical records, Play-In paths, utility and valuations; only draft allocation changes. 2027 is the repository\'s modeled baseline, not a complete official-rule implementation.','', '| Conference | Team | Opponent | 2019 threshold | 2027 threshold |','|---|---|---|---:|---:|']
    for env in config['environments']:
        for t in 'AB':
            for o in 'CT':
                rs={r['mechanism']:r for r in thresholds if r['environment']==env and r['team']==t and r['opponent_action']==o}
                lines.append(f"| {env} | {t} | {o} | {rs['2019']['break_even_eta']:.6f} | {rs['2027']['break_even_eta']:.6f} |")
    lines+=['','Threshold direction and draft gain sign are in conditional_thresholds.csv; do not infer tank-above for a negative gain.','', '| Conference | eta | 2019 pure NE | Modeled 2027 pure NE |','|---|---:|---|---|']
    for env in config['environments']:
        for eta in (.05,.1,.115,.15,.2):
            es={r['mechanism']:r for r in eqrows if r['environment']==env and r['eta']==eta}
            lines.append(f"| {env} | {eta:.3f} | {es['2019']['pure_equilibria']} | {es['2027']['pure_equilibria']} |")
    (OUT/'summary.md').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines),flush=True)
if __name__=='__main__':main()
