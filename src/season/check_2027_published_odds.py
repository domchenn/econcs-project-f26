"""Compare modeled group marginals with published rounded NBA figures.

A coarse check, not validation of the full matrix or official draw algorithm.
"""
import csv
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE='https://www.nba.com/news/what-nba-had-in-mind-with-draft-lottery-reform'
PUBLISHED=[('worst_three',0,[5.4,16,28,61]),('other_non_playin',3,[8.1,24,39,73]),('seed_9_10',10,[5.4,16,28,59]),('loser_7_8',14,[2.7,8,15,35])]

def main():
    with (ROOT/'results/lottery_2027_exact.csv').open() as f:m=[[float(v) for v in r.values()] for r in csv.DictReader(f)]
    rows=[]
    for category,index,published in PUBLISHED:
        for k,number in zip((1,3,5,10),published):
            model=100*sum(m[index][:k]);precision=1 if k==1 else 0
            match=round(model,precision)==number
            rows.append({'category':category,'top_k':k,'model_percent':model,'published_percent':number,'published_decimal_places':precision,'matches_at_published_precision':match,'source':SOURCE})
            assert match,(category,k,model,number)
    out=ROOT/'results/season/mechanism_robustness';out.mkdir(parents=True,exist_ok=True)
    with (out/'published_odds_check.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    (out/'published_odds_check.json').write_text(json.dumps({'passed':True,'comparisons':16,'source':SOURCE,'scope':'Matches published rounded category marginals only; does not verify every pick probability, historical restrictions or the official drawing procedure'},indent=2)+'\n')
    print('16 rounded category probabilities match the published NBA values')
if __name__=='__main__':main()
