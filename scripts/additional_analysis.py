import csv, json, re, zipfile, collections, pathlib, sys
from scipy.stats import binomtest
root=pathlib.Path(__file__).resolve().parents[1]
z=zipfile.ZipFile(sys.argv[1])
def rows(s):
    n=next(n for n in z.namelist() if n.endswith('__'+s))
    return [json.loads(x) for x in z.read(n).decode().splitlines() if x.strip()]
train=rows('final_train.jsonl'); gold=rows('eval_state_heldout.jsonl')
items={r['id']:r for r in csv.DictReader(open(root/'generated/state_items.csv'))}
assert len(items)==len(gold)==213 and set(items)=={r['id'] for r in gold}
trans={'மேற்கு':'west','கிழக்கு':'east','தெற்கு':'south','வடக்கு':'north'}
def sig(row):
    p=row['prompt']; start=tuple(map(int,re.search(r'\((-?\d+),(-?\d+)\)',p).groups()))
    pattern=r'Each move is one unit: (.*?)\.' if row['domain']=='spatial' else r'நகர்வுகள்: (.*?)\.'
    moves=tuple(trans.get(v.strip(),v.strip()) for v in re.search(pattern,p).group(1).split(','))
    assert all(v in ('west','east','south','north') for v in moves)
    return start,moves
en=collections.Counter(sig(r) for r in train if r['domain']=='spatial')
ta=collections.Counter(sig(r) for r in train if r['domain']=='spatial_tamil')
move=collections.defaultdict(lambda:[0,0,0])
for r in gold:
    d=r['domain']
    if d not in ('spatial','spatial_tamil'): continue
    length=len(sig(r)[1]); assert 3<=length<=9
    group='3-5' if length<=5 else '6-9'
    for domain in (d,'pooled'):
        a=move[(domain,group)];a[0]+=1;a[1]+=int(items[r['id']]['base_both_ok']);a[2]+=int(items[r['id']]['m3_both_ok'])
rest=[r for r in items.values() if r['family'] not in ('memory','tools','self')]
data=json.load(open(root/'generated/analysis.json'))
def ci(k,n):
    x=binomtest(k,n).proportion_ci(.95,method='wilson');return [100*x.low,100*x.high]
out={'bilingual':{'english_rows':sum(en.values()),'tamil_rows':sum(ta.values()),'tamil_membership':sum(c for k,c in ta.items() if k in en),'one_to_one':sum((en&ta).values())},
     'move_groups':[dict(domain=d,range=g,n=v[0],base=v[1],m3=v[2]) for (d,g),v in sorted(move.items())],
     'family_excluded':{'n':len(rest),'base':sum(int(r['base_both_ok']) for r in rest),'m3':sum(int(r['m3_both_ok']) for r in rest)},
     'split_wilson':{k:{m:ci(data['state'][m][k],213) for m in ('base','m3')} for k in data['state']['base']},
     'family_wilson':{f['family']:{m:ci(f[m],f['n']) for m in ('base','m3')} for f in data['families']},
     'm2':{s:dict(collections.Counter(r['source'] for r in rows(s))) for s in ('stage_a_training.jsonl','stage_b_training.jsonl')},
     'thinking':{s:dict(collections.Counter(str(r['thinking']) for r in rows(s))) for s in ('eval_state_heldout.jsonl','eval_gsm8k.jsonl')}}
out['family_wilson']['total']={m:ci(data['state'][m]['both_ok'],213) for m in ('base','m3')}
(root/'generated/additional_analysis.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
