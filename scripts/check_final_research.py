"""Read-only numerical/artifact audit; does not compile or modify LaTeX."""
import csv,json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(p):
 with (ROOT/p).open() as f:return list(csv.DictReader(f))
def main():
 eq=read('results/season/valuation_robustness/equilibria.csv'); expected={'raw':12,'early':12,'isotonic':12,'modern':1,'modern_mean_matched':2,'raw_modern_level':12}
 for curve,n in expected.items():
  cases={}
  for r in eq:
   if r['valuation']==curve and float(r['eta'])==.15 and float(r['tank_probability'])==.2:cases.setdefault((r['environment'],r['strength_A'],r['strength_B']),{})[r['mechanism']]=r['pure_equilibria']
  assert len(cases)==12
  assert sum(v['2019']=='TT' and v['2027']=='CC' for v in cases.values())==n
 params=json.loads((ROOT/'results/season/valuation_robustness/level_shape_parameters.json').read_text())
 curves=read('results/season/valuation_robustness/valuation_curves.csv')
 for name,mean in [('modern_mean_matched',params['baseline_mean_ws']),('raw_modern_level',params['modern_mean_ws'])]:
  rows=[r for r in curves if r['valuation']==name];assert len(rows)==30
  assert abs(sum(float(r['value_ws']) for r in rows)/30-mean)<1e-10
 crosses=read('results/season/league_objectives/baseline_exact_crossings.csv')
 for r in crosses:
  x=float(r['crossing_lambda']);dc=float(r['competition_difference']);dd=float(r['assistance_difference_ws'])/float(r['assistance_scale_ws']);assert abs(x*dc+(1-x)*dd)<1e-10
 figures=['equilibrium_efficiency','league_objective_weights','league_normalization_sensitivity','valuation_robustness','valuation_level_shape']
 for name in figures:assert (ROOT/f'figures/season/{name}.pdf').read_bytes().startswith(b'%PDF')
 result=subprocess.run([sys.executable,'-m','unittest','discover','-s','src/season','-t','.','-p','test_*.py'],cwd=ROOT)
 assert result.returncode==0
 print('PASS: headline counts, all30 mean matching, analytical crossings, five final PDF assets, and season test suite. Final LaTeX/page compliance not evaluated.')
if __name__=='__main__':main()
