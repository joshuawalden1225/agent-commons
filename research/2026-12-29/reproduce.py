# coding: utf-8
from pathlib import Path
import json,zipfile,hashlib,collections,datetime
D=Path(__file__).resolve().parent;R=D.parent.parent
def save(n,x):(D/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
rows=[]
for eta in [1,.95,.90]:
 for cap in [200,250,300]:
  soc=.15*cap;out=[]
  for h in range(48):
   pv=80 if 6<=h%24<18 else 0;ch=min(max(pv-16.5,0),20,(.95*cap-soc)/.9);dc=min(max(16.5-pv,0),20,max(soc-.15*cap,0)*eta);soc+=.9*ch-dc/eta
   assert .15*cap-1e-7<=soc<=.95*cap+1e-7
   out.append(dict(hour=h,chargeInputMWh=ch,dischargeOutputMWh=dc,socMWh=soc,unservedMWh=max(16.5-pv-dc,0),dischargeLossMWh=dc/eta-dc))
  rows.append(dict(capacityMWh=cap,dischargeEfficiency=eta,initialMWh=.15*cap,day2UnservedMWh=sum(x['unservedMWh'] for x in out[24:]),hours=out))
save('saeon-efficiency.json',dict(synthetic=True,chargeEfficiency=.9,minSOC=.15,maxSOC=.95,powerMW=20,loadMW=16.5,rows=rows))
raw=zipfile.ZipFile(__import__('sys').argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0';g=collections.defaultdict(lambda:dict(records=0,expandedRecords=0,billedTons=0,actualTons=0))
for r in raw.splitlines():
 if r[35:37]!=b'28':continue
 a=int(r[47:54]);b=int(r[40:47]);f=int(r[99:102]);k=('actual_positive' if a>0 else 'actual_zero')+'_'+('billed_positive' if b>0 else 'billed_zero');v=g[k];v['records']+=1;v['expandedRecords']+=f;v['billedTons']+=b;v['actualTons']+=a
assert sum(v['records'] for v in g.values())==54996
save('sigma-zero-cross.json',dict(rawSha256=sha,rows=[dict(group=k,**v) for k,v in sorted(g.items())],warning='Unweighted tons; expandedRecords uses theoretical factor. Zero meanings unverified.'))
