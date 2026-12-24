"""CPU-only reproducible evaluation audit. Run: python analyze.py /path/to/paper_evidence.zip"""
import sys,json,zipfile,re,csv,io,collections,decimal
from pathlib import Path
import numpy as np
from scipy.stats import binomtest
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
z=zipfile.ZipFile(sys.argv[1]); out=Path(__file__).resolve().parents[1]/'generated';out.mkdir(exist_ok=True)
def path(s):
 a=[n for n in z.namelist() if n.endswith(s)]; assert len(a)==1,(s,a);return a[0]
def get(s):return json.loads(z.read(path(s)))
def rows(s):return [json.loads(l) for l in z.read(path(s)).splitlines() if l.strip()]
def idx(rs,key='id'):
 d={x[key]:x for x in rs};assert len(d)==len(rs);return d
def writecsv(name,rs):
 with (out/name).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
families=['memory','tools','self','physics','spatial','spatial_tamil','counterfactual','program']
labels=['Memory','Tools','Self','Physics','Spatial (English)','Spatial (Tamil)','Counterfactual','Program trace']
g=idx(rows('__eval_state_heldout.jsonl'));s=get('state_split.json');assert len(g)==213 and set(g)==set(s['items'])
train=rows('__final_train.jsonl');assert len(train)==5115 and len({r['id'] for r in train})==5115 and not (set(g)&{r['id'] for r in train})
mask=lambda p:re.sub(r'\d+','<NUM>',p)
tp={r['prompt'] for r in train};tm={mask(p) for p in tp};assert len(tp)==5115
pred={k:idx(rows('__'+v+'__state_heldout.jsonl')) for k,v in [('base','BASE_NF4'),('m3','STAGE_D_RL')]}
for p in pred.values():assert set(p)==set(g)
def parse(t):
 try: obj=json.loads(t.strip()); strict=isinstance(obj,dict)
 except (ValueError,TypeError):obj=None;strict=False
 if not strict:
  try:obj=json.loads(t[t.index('{'):t.rindex('}')+1])
  except (ValueError,TypeError):obj=None
 return strict,obj if isinstance(obj,dict) else {}
state=[]; counts={k:collections.Counter() for k in pred}
for i,gold in g.items():
 item={'id':i,'family':gold['domain'],'exact_overlap':int(gold['prompt'] in tp),'masked_overlap':int(mask(gold['prompt']) in tm)}
 for m,p in pred.items():
  strict,obj=parse(p[i]['response']);keys={'state','answer'}<=obj.keys();st='state' in obj and obj['state']==gold['target']['state'];a='answer' in obj and obj['answer']==gold['target']['answer'];b=st and a
  assert (strict,st,a)==tuple(s['items'][i][m][k] for k in ('strict','state','answer'))
  assert b==bool(p[i]['correct'])
  for key,v in [('strict_json',strict),('has_both_keys',keys),('state_ok',st),('answer_ok',a),('both_ok',b)]:
   counts[m][key]+=int(v);item[m+'_'+key]=int(v)
 state.append(item)
for m,c in counts.items():
 for k,v in c.items():assert s['summary'][m][k]==v
fam=[]
for f,label in zip(families,labels):
 r=[x for x in state if x['family']==f]
 fam.append(dict(family=f,label=label,n=len(r),base=sum(x['base_both_ok'] for x in r),m3=sum(x['m3_both_ok'] for x in r),exact_overlap=sum(x['exact_overlap'] for x in r),masked_overlap=sum(x['masked_overlap'] for x in r)))
over=[dict(masked=k,n=sum(x['masked_overlap']==k for x in state),correct=sum(x['m3_both_ok'] for x in state if x['masked_overlap']==k)) for k in (1,0)]
print('state',counts,'family',fam,'overlap',over)
writecsv('state_items.csv',state);writecsv('state_families.csv',fam)
fig,ax=plt.subplots(figsize=(7.1,3.5));y=np.arange(len(fam))
ax.barh(y+.17,[100*x['m3']/x['n'] for x in fam],.3,color='#21618C',label='AXIOUM M3')
ax.barh(y-.17,[100*x['base']/x['n'] for x in fam],.3,color='#A0AAB3',label='Base NF4')
for i,x in enumerate(fam):
 for dy,key in [(+.17,'m3'),(-.17,'base')]:
  v=100*x[key]/x['n'];ax.text(v+1.2,i+dy,f"{x[key]}/{x['n']}",va='center',fontsize=8)
ax.set_yticks(y,labels);ax.invert_yaxis();ax.set_xlim(0,114);ax.set_xticks([0,20,40,60,80,100]);ax.set_xlabel('Joint state and answer accuracy (%)');ax.legend(loc='lower right',frameon=False,fontsize=9);ax.spines[['top','right','left']].set_visible(False);ax.grid(axis='x',alpha=.22);ax.set_axisbelow(True);fig.tight_layout();fig.savefig(out/'family.pdf');plt.close(fig)
tasks=['arc_challenge','arc_easy','hellaswag','mmlu','truthfulqa_mc1','winogrande']
models=['BASE_NF4','BASE_FP16','STAGE_D_RL'];scores={};records=[]
for t in tasks:
 d={m:idx(rows('__'+m+'__'+t+'.jsonl')) for m in models};ids=sorted(d[models[0]]);assert len(ids)==200 and all(set(d[m])==set(ids) for m in models)
 assert all(len({d[m][i]['gold'] for m in models})==1 for i in ids)
 for mode in ('norm','raw'):
  for m in models:
   a=np.array([int(d[m][i][mode+'_pred']==d[m][i]['gold']) for i in ids]);assert all(a[j]==d[m][i][mode+'_correct'] for j,i in enumerate(ids));scores[t,mode,m]=a
rng=np.random.default_rng(20261224);B=100000
for mode in ('norm','raw'):
 for other in models[:2]:
  for t in tasks+['pooled']:
   a=scores[t,mode,'STAGE_D_RL'] if t!='pooled' else np.concatenate([scores[v,mode,'STAGE_D_RL'] for v in tasks])
   b=scores[t,mode,other] if t!='pooled' else np.concatenate([scores[v,mode,other] for v in tasks])
   diff=a-b;n=len(diff);plus=int((diff==1).sum());minus=int((diff==-1).sum());p=binomtest(plus,plus+minus,.5).pvalue if plus+minus else 1.
   # paired bootstrap: resampling item differences is exactly multinomial on -1, 0, +1.
   draws=rng.multinomial(n,[minus/n,(n-minus-plus)/n,plus/n],size=B)
   ci=np.quantile(100*(draws[:,2]-draws[:,0])/n,[.025,.975])
   records.append(dict(scoring=mode,reference=other,task=t,n=n,m3_correct=int(a.sum()),ref_correct=int(b.sum()),m3_only=plus,ref_only=minus,difference_pp=float(100*diff.mean()),p=float(p),ci_low=float(ci[0]),ci_high=float(ci[1]),holm=None))
tests=sorted([x for x in records if x['task']!='pooled'],key=lambda x:x['p']);v=0
for i,x in enumerate(tests):
 v=max(v,min(1,(len(tests)-i)*x['p']));x['holm']=v
writecsv('paired_statistics.csv',records)
print('paired',*[r for r in records if r['task']=='pooled'],sep='\n')
gg=idx(rows('__eval_gsm8k.jsonl'));gsm=[]
for m in ['BASE_NF4','STAGE_D_RL']:
 p=idx(rows('__'+m+'__gsm8k.jsonl'));assert set(p)==set(gg) and len(p)==100
 for i,x in p.items():
  mat=re.search(r'####\s*([-+]?\d[\d,]*(?:\.\d+)?)\s*$',x['response'].strip())
  a=bool(mat and decimal.Decimal(mat.group(1).replace(',',''))==decimal.Decimal(gg[i]['gold'].replace(',','')))
  assert a==bool(x['correct'])
 completed=[x for x in p.values() if x['complete']];c=int(sum(x['correct'] for x in completed));n=len(completed)
 ci=binomtest(c,n).proportion_ci(.95,method='wilson')
 gsm.append(dict(model=m,n=len(p),correct=int(sum(x['correct'] for x in p.values())),completed=n,completed_correct=c,ci_low=ci.low,ci_high=ci.high,mean_tokens=sum(x['tokens'] for x in p.values())/len(p)))
print('gsm',gsm)
ext=[]
for name in sorted(z.namelist()):
 if 'leaderboard_' not in name or not name.endswith('_samples.json') or z.getinfo(name).file_size<150000:continue
 j=json.loads(z.read(name))
 if isinstance(j,dict): assert len(j)==1; j=next(iter(j.values()))
 print('external?',name,len(j),j[0].keys())
 ext.append(dict(file=name,n=len(j),correct=sum(x['acc_norm'] for x in j),unique=len({x['doc_id'] for x in j})))
assert len(ext)==11 and sum(x['n'] for x in ext)==2756 and sum(x['correct'] for x in ext)==1021 and all(x['unique']==x['n'] for x in ext)
print(ext)
# Adapter shape arithmetic; no tensor inspection.
c=get('629e2d67__config.json')
adapter_configs=[get(v) for v in ('94515c99__adapter_config.json','145b4c9e__adapter_config.json','ff555dd5__adapter_config.json')]
targets={'q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj'}
for cfg in adapter_configs:
 assert cfg['r']==32 and cfg['lora_alpha']==64 and cfg['use_rslora'] and cfg['lora_dropout']==0.05 and set(cfg['target_modules'])==targets
 assert cfg['base_model_name_or_path'].endswith('70d244cc86ccca08cf5af4e1e306ecf908b1ad5e')
h=c['hidden_size']; inter=c['intermediate_size']; q=c['num_attention_heads']*c['head_dim']; kv=c['num_key_value_heads']*c['head_dim']; layers=c['num_hidden_layers']
shapes={'q_proj':(q,h),'k_proj':(kv,h),'v_proj':(kv,h),'o_proj':(h,q),'gate_proj':(inter,h),'up_proj':(inter,h),'down_proj':(h,inter)}
adapter=layers*32*sum(sum(v) for v in shapes.values())
base=layers*sum(d[0]*d[1] for d in shapes.values())+c['vocab_size']*h+layers*(2*h+2*c['head_dim'])+h
assert c['tie_word_embeddings'] and not c['attention_bias']
assert (adapter,base)==(34865152,1720574976)
cparams=dict(adapter=adapter,base=base,total=adapter+base,fraction=adapter/(adapter+base),shapes=shapes)
# Direct check of English and Tamil move sequence ranges.
move_counts={}
for name,rr in [('train',train),('heldout',list(g.values()))]:
 for dom,pattern in [('spatial',r'Each move is one unit: (.*?)\.'),('spatial_tamil',r'நகர்வுகள்: (.*?)\.')]:
  vals=[len(re.search(pattern,x['prompt']).group(1).split(',')) for x in rr if x['domain']==dom]
  move_counts[name+'_'+dom]=[min(vals),max(vals)]
assert move_counts=={'train_spatial':[1,5],'train_spatial_tamil':[1,5],'heldout_spatial':[3,9],'heldout_spatial_tamil':[3,9]}
summary=dict(parameters=cparams,move_ranges=move_counts,state={m:dict(c) for m,c in counts.items()},families=fam,overlap=over,domain=dict(collections.Counter(x['domain'] for x in train)),source=dict(collections.Counter(x['source'] for x in train)),gsm=gsm,paired=records,external=ext)
(out/'analysis.json').write_text(json.dumps(summary,indent=2))
