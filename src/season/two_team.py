"""Joint preseason records, postseason exposure, and finite-game equilibria."""
import itertools
import math
from collections import Counter
from functools import lru_cache
from .run_warriors import postseason_options

ACTIONS = ('CC','CT','TC','TT')

def binomial(n,p):
    return [math.comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]

def matchup(pa,pb):
    if not 0<pa<1 or not 0<pb<1:
        raise ValueError('Background probabilities must lie strictly between zero and one')
    ra,rb=pa/(1-pa),pb/(1-pb)
    return ra/(ra+rb)

def joint_records(pa,pb,h):
    q=matchup(pa,pb)
    x,y,z=binomial(82-h,pa),binomial(82-h,pb),binomial(h,q)
    joint=[[0.0]*83 for _ in range(83)]
    for i,pi in enumerate(x):
        for j,pj in enumerate(y):
            for k,pk in enumerate(z):
                joint[i+k][j+h-k]+=pi*pj*pk
    mass=sum(map(sum,joint))
    ma=sum(i*sum(row) for i,row in enumerate(joint))
    mb=sum(j*v for row in joint for j,v in enumerate(row))
    covariance=sum(i*j*v for i,row in enumerate(joint) for j,v in enumerate(row))-ma*mb
    assert abs(mass-1)<1e-12
    assert abs(ma-((82-h)*pa+h*q))<1e-10
    assert abs(mb-((82-h)*pb+h*(1-q)))<1e-10
    assert abs(covariance+h*q*(1-q))<1e-8
    return joint,q

class Exposure:
    """Cache standings orders; exactly average target ties and fair Play-In paths.

    Lottery ties average slot distributions, matching the one-team approximation.
    Other fixed ties use label order. This is not the official pooled-odds tie rule.
    """
    def __init__(self,background,conferences,lottery):
        self.background=background
        self.conferences={name:conf for name,conf,_ in background}|conferences
        self.lottery=lottery
        assert Counter(self.conferences.values())=={'East':15,'West':15}
        self.cache={}
        self.grid=[self.conditional(a,b) for a in range(83) for b in range(83)]

    def order_exposure(self,order):
        if order in self.cache: return self.cache[order]
        options=[]
        ranks={}
        for conf in ('East','West'):
            teams=tuple(t for t in reversed(order) if self.conferences[t]==conf)
            ranks.update({t:i+1 for i,t in enumerate(teams)})
            options.append(Counter(frozenset(x) for x in postseason_options(teams)))
        slot=[[0.0]*30 for _ in range(2)]
        states=[0.0]*4
        for (east,ec),(west,wc) in itertools.product(options[0].items(),options[1].items()):
            qualifiers=east|west
            assert len(qualifiers)==16
            non=[t for t in order if t not in qualifiers]
            play=[t for t in order if t in qualifiers]
            assert len(non)==14
            weight=ec*wc/64
            states[2*int('A' in qualifiers)+int('B' in qualifiers)]+=weight
            for i,t in enumerate(('A','B')):
                index=14+play.index(t) if t in qualifiers else non.index(t)
                slot[i][index]+=weight
        picks=[]
        for i,t in enumerate(('A','B')):
            v=slot[i][14:]
            distribution=[sum(slot[i][rank]*self.lottery[rank][p] for rank in range(14)) for p in range(14)]+v
            assert abs(sum(distribution)-1)<1e-7
            qa=1 if ranks[t]<=6 else .75 if ranks[t]<=8 else .25 if ranks[t]<=10 else 0
            assert abs(sum(v)-qa)<1e-12
            picks.extend(distribution)
        result=picks+states
        self.cache[order]=result
        return result

    def conditional(self,a,b):
        groups={}
        for name,_,wins in self.background+[('A',self.conferences['A'],a),('B',self.conferences['B'],b)]:
            groups.setdefault(wins,[]).append(name)
        choices=[]
        for _,names in sorted(groups.items()):
            choices.append(list(itertools.permutations(names)) if any(t in names for t in ('A','B')) else [tuple(sorted(names))])
        values=[self.order_exposure(sum(parts,())) for parts in itertools.product(*choices)]
        return [sum(x)/len(values) for x in zip(*values)]

    def evaluate(self,joint,values):
        aggregate=[0.0]*64
        for a,row in enumerate(joint):
            for b,mass in enumerate(row):
                if mass:
                    exposure=self.grid[a*83+b]
                    for k,v in enumerate(exposure): aggregate[k]+=mass*v
        outcomes=[]
        for i in range(2):
            picks=aggregate[30*i:30*(i+1)]
            playoff=sum(picks[14:])
            assert abs(sum(picks)-1)<1e-7
            assert abs(playoff-sum(aggregate[60+s] for s in range(4) if (s//2 if i==0 else s%2)))<1e-9
            outcomes.append({'playoff_probability':playoff,'draft_ws':sum(p*v for p,v in zip(picks,values)),'picks':picks})
        assert abs(sum(aggregate[60:])-1)<1e-9
        return outcomes,aggregate[60:]

def solve(payoffs,eta,tolerance=1e-10,*,eta_b=None):
    """Solve with A weight eta and optional B weight; common-weight calls unchanged."""
    weights=(eta,eta if eta_b is None else eta_b)
    u={p:[x['playoff_probability']+weights[i]*x['draft_ws'] for i,x in enumerate(pair)] for p,pair in payoffs.items()}
    responses=[]
    for team in range(2):
        for opponent in 'CT':
            c='C'+opponent if team==0 else opponent+'C'
            t='T'+opponent if team==0 else opponent+'T'
            gap=u[t][team]-u[c][team]
            responses.append((team,opponent,'CT' if abs(gap)<=tolerance else 'T' if gap>0 else 'C',gap))
    pure=[]
    for profile in ACTIONS:
        a,b=profile
        if u[profile][0]>=u[('T' if a=='C' else 'C')+b][0]-tolerance and u[profile][1]>=u[a+('T' if b=='C' else 'C')][1]-tolerance:
            pure.append(profile)
    ac=u['CC'][0]-u['TC'][0]; at=u['CT'][0]-u['TT'][0]
    bc=u['CC'][1]-u['CT'][1]; bt=u['TC'][1]-u['TT'][1]
    mix=None
    if ac*at<0 and bc*bt<0:
        x=-bt/(bc-bt);y=-at/(ac-at)
        if 0<x<1 and 0<y<1:
            assert abs(y*ac+(1-y)*at)<1e-10
            assert abs(x*bc+(1-x)*bt)<1e-10
            mix=(x,y)
    return u,responses,pure,mix
