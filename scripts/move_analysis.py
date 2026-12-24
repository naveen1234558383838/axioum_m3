"""Compute descriptive Fisher tests and Wilson intervals from audited move-group counts."""
import json,csv
from pathlib import Path
from scipy.stats import binomtest,fisher_exact
p=Path(__file__).resolve().parents[1]/'generated'
g=json.loads((p/'additional_analysis.json').read_text(encoding="utf-8"))['move_groups']
rows=[]
for lang in ('spatial','spatial_tamil','pooled'):
 a,b=[next(x for x in g if x['domain']==lang and x['range']==r) for r in ('3-5','6-9')]
 pv=fisher_exact([[a['m3'],a['n']-a['m3']],[b['m3'],b['n']-b['m3']]],alternative='two-sided').pvalue
 for x in (a,b):
  r=dict(x,fisher_p=pv)
  for m in ('base','m3'):
   ci=binomtest(x[m],x['n']).proportion_ci(.95,method='wilson')
   r[m+'_low']=100*ci.low;r[m+'_high']=100*ci.high
  rows.append(r)
with (p/'move_length_statistics.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(rows)
