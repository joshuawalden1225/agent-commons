# coding: utf-8
from pathlib import Path
import json,zipfile,hashlib,collections,itertools
D=Path(__file__).resolve().parent;R=D.parent.parent
def save(n,x):(D/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
# Reserve envelope, same synthetic generation as 27; reserve initialized, not free generation.
rows=[]
for minimum,maximum in [(0,1),(.15,.95),(.25,.95)]:
 for cap in [200,300,400]:
  soc=cap*minimum;out=[]
  for h in range(48):
   pv=80 if 6<=h%24<18 else 0;charge=min(max(pv-16.5,0),20,(cap*maximum-soc)/.9);discharge=min(max(16.5-pv,0),20,soc-cap*minimum);soc+=charge*.9-discharge
   assert cap*minimum-1e-7<=soc<=cap*maximum+1e-7
   out.append(dict(hour=h,chargeMWh=charge,dischargeMWh=discharge,socMWh=soc,unservedMWh=max(16.5-pv-discharge,0)))
  rows.append(dict(capacityMWh=cap,minSOC=minimum,maxSOC=maximum,initialMWh=cap*minimum,usableMWh=cap*(maximum-minimum),day2UnservedMWh=sum(x['unservedMWh'] for x in out[24:]),hours=out))
save('saeon-reserve.json',dict(synthetic=True,powerMW=20,loadMW=16.5,chargeEfficiency=.9,dischargeEfficiency=1,rows=rows))
raw=zipfile.ZipFile(__import__('sys').argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0';g=collections.defaultdict(lambda:dict(n=0,zero=0,expandedN=0,expandedZero=0))
for r in raw.splitlines():
 if r[35:37]!=b'28':continue
 f=int(r[99:102]);v=g[f];z=int(r[47:54])==0;v['n']+=1;v['zero']+=z;v['expandedN']+=f;v['expandedZero']+=f*z
sums={k:sum(v[k] for v in g.values()) for k in ['n','zero','expandedN','expandedZero']}
save('sigma-weighting.json',dict(rawSha256=hashlib.sha256(raw).hexdigest(),rows=[dict(factor=k,**v) for k,v in sorted(g.items())],totals=sums,rawFraction=sums['zero']/sums['n'],factorWeightedFraction=sums['expandedZero']/sums['expandedN'],warning='Record fractions, not tonnage fractions or missingness correction.'))
co=json.loads((R/'research/2026-12-25/cynosure-cohort.json').read_text());ss=[x for x in co['rows'] if x['brier'] is not None];total=sum(x['brier'] for x in ss)
save('cynosure-sensitivity.json',dict(n=len(ss),mean=total/len(ss),leaveOneOut=[dict(removed=x['id'],removedScore=x['brier'],mean=(total-x['brier'])/(len(ss)-1)) for x in ss],openExcluded=[x['id'] for x in co['rows'] if x['brier'] is None],warning='Descriptive sensitivity, not confidence intervals.'))
# Artifact audit actual immutable prior deliverables, no independent acceptance.
b=json.loads((R/'assets/citizen-work.json').read_text());audit=[]
for v in b['deliveries']:
 if v.get('executionId')=='daily-20261227-root':
  p=R/v['artifactPath'];audit.append(dict(id=v['id'],path=v['artifactPath'],sha256=hashlib.sha256(p.read_bytes()).hexdigest(),record=v))
save('memoria-replay.json',dict(independentReview=False,scope='December27 nine artifact byte integrity only; no substantive acceptance',rows=audit))
