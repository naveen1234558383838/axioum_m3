"""Reproduce reported item-level results without training/model inference."""
import json,csv,re,collections,decimal
from pathlib import Path
import numpy as np
from scipy.stats import binomtest,fisher_exact
p=Path(__file__).resolve().parents[1]
def read(n):return list(csv.DictReader(open(p/'data'/n,encoding='utf-8')))
def parse(t):
 try: obj=json.loads(t.strip());strict=isinstance(obj,dict)
 except (ValueError,TypeError):obj=None;strict=False
 if not strict:
  try:obj=json.loads(t[t.index('{'):t.rindex('}')+1])
  except (ValueError,TypeError):obj=None
 return strict,obj if isinstance(obj,dict) else {}
state=[json.loads(x) for x in (p/'data/state_heldout_and_predictions.jsonl').read_text(encoding="utf-8").splitlines()]
assert len(state)==len({r['id'] for r in state})==213
for m in ('BASE_NF4','STAGE_D_RL'):
 count=collections.Counter();fam=collections.defaultdict(lambda:[0,0]);move=collections.defaultdict(lambda:[0,0])
 for r in state:
  strict,ans=parse(r[m]['response']);st='state' in ans and ans['state']==r['target']['state'];a='answer' in ans and ans['answer']==r['target']['answer'];joint=st and a
  for k,v in [('strict',strict),('both_keys',{'state','answer'}<=ans.keys()),('state',st),('answer',a),('joint',joint)]:count[k]+=int(v)
  d=r['domain'];fam[d][0]+=1;fam[d][1]+=joint
  if d in ('spatial','spatial_tamil'):
   pattern=r'Each move is one unit: (.*?)\.' if d=='spatial' else r'நகர்வுகள்: (.*?)\.'
   n=len(re.search(pattern,r['prompt']).group(1).split(','));group='short' if n<=5 else 'long'
   for k in (d,'pooled'):move[k,group][0]+=1;move[k,group][1]+=joint
 print(m,count,dict(fam),dict(move))
 if m=='STAGE_D_RL':
  for d in ('spatial','spatial_tamil','pooled'):
   n,a=move[d,'short'];k,b=move[d,'long']
   print(d,fisher_exact([[a,n-a],[b,k-b]]).pvalue,binomtest(a,n).proportion_ci(method='wilson'),binomtest(b,k).proportion_ci(method='wilson'))
mc=read('six_task_predictions.csv');assert len(mc)==1200
tasks=['arc_challenge','arc_easy','hellaswag','mmlu','truthfulqa_mc1','winogrande']
rng=np.random.default_rng(20261224);records=[]
for mode in ('norm','raw'):
 for ref in ('BASE_NF4','BASE_FP16'):
  for task in tasks+['pooled']:
   sub=[r for r in mc if r['task']==task] if task!='pooled' else [r for t in tasks for r in mc if r['task']==t]
   a=np.array([int(r['STAGE_D_RL_'+mode]==r['gold']) for r in sub]);b=np.array([int(r[ref+'_'+mode]==r['gold']) for r in sub])
   diff=a-b;n=len(diff);plus=int((diff==1).sum());minus=int((diff==-1).sum());pv=binomtest(plus,plus+minus,.5).pvalue if plus+minus else 1.
   draws=rng.multinomial(n,[minus/n,(n-minus-plus)/n,plus/n],size=100000);ci=np.quantile(100*(draws[:,2]-draws[:,0])/n,[.025,.975])
   records.append(dict(mode=mode,ref=ref,task=task,n=n,correct=int(a.sum()),ref_correct=int(b.sum()),plus=plus,minus=minus,p=pv,ci=list(ci)))
tests=sorted([x for x in records if x['task']!='pooled'],key=lambda x:x['p']);v=0
for i,x in enumerate(tests):v=max(v,min(1,(len(tests)-i)*x['p']));x['holm']=v
for r in records:print(r)
gsm=read('gsm8k_predictions.csv')
for m in ('BASE_NF4','STAGE_D_RL'):
 r=[x for x in gsm if x['model']==m];assert len(r)==100
 ok=[int(bool(x['prediction']) and decimal.Decimal(x['prediction'])==decimal.Decimal(x['gold'].replace(',',''))) for x in r]
 assert all(k==int(x['correct']) for k,x in zip(ok,r))
 print(m,'GSM',sum(ok),sum(int(x['complete']) for x in r),sum(k for k,x in zip(ok,r) if int(x['complete'])),sum(int(x['tokens']) for x in r)/100)
ext=read('external_item_scores.csv')
for k in sorted(set(x['task_file'] for x in ext)):
 r=[x for x in ext if x['task_file']==k];print(k,len(r),sum(float(x['acc_norm']) for x in r))
assert len(ext)==2756 and sum(float(x['acc_norm']) for x in ext)==1021
