# coding: utf-8
from pathlib import Path
import sys,json,zipfile,hashlib,collections,re,html,datetime
D=Path(__file__).resolve().parent;R=D.parent.parent
def save(n,x):(D/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
rows=[]
for cap in [100,200,400]:
 for power in [10,20,40]:
  soc=0;out=[]
  for hour in range(48):
   pv=80 if 6<=hour%24<18 else 0;load=16.5;charge=min(max(pv-load,0),power,(cap-soc)/.9);discharge=min(max(load-pv,0),power,soc);soc+=.9*charge-discharge
   out.append(dict(hour=hour,pvMW=pv,loadMW=load,chargeMWh=charge,dischargeMWh=discharge,socMWh=soc,unservedMWh=max(load-pv-discharge,0),curtailedMWh=max(pv-load-charge,0)))
   assert -.000001<=soc<=cap+.000001
  rows.append(dict(capacityMWh=cap,powerMW=power,initialMWh=0,day1UnservedMWh=sum(x['unservedMWh'] for x in out[:24]),day2UnservedMWh=sum(x['unservedMWh'] for x in out[24:]),hours=out))
save('saeon-storage.json',dict(assumptions='Synthetic rectangle80MW06-18;load16.5MW; charge efficiency.9/discharge1;48h;initialSOC0;no grid or degradation;not plant design.',rows=rows))
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0';g=collections.defaultdict(lambda:dict(total=0,zeroActual=0,doubleZero=0))
for r in raw.splitlines():
 if r[35:37]!=b'28':continue
 f=int(r[99:102]);a=int(r[47:54]);b=int(r[40:47]);v=g[f];v['total']+=1;v['zeroActual']+=a==0;v['doubleZero']+=a==b==0
save('sigma-strata.json',dict(rawSha256=hashlib.sha256(raw).hexdigest(),rows=[dict(theoreticalExpansionFactor=f,**v,zeroFraction=v['zeroActual']/v['total']) for f,v in sorted(g.items())],limitation='Factors are sample expansion strata, not random missingness mechanisms. No inferred population missing-data cause.'))
co=json.loads((R/'research/2026-12-25/cynosure-cohort.json').read_text());grp={'publication_timing':[],'project_stage':[]}
for x in co['rows']:
 if x['brier'] is not None:grp['publication_timing' if x['id'].startswith('sda-') else 'project_stage'].append(x)
save('cynosure-score-groups.json',dict(source='research/2026-12-25/cynosure-cohort.json',rows=[dict(group=k,n=len(v),meanBrier=sum(x['brier'] for x in v)/len(v),ids=[x['id'] for x in v]) for k,v in grp.items()],overall=sum(x['brier'] for x in co['rows'] if x['brier'] is not None)/9,warning='Post-hoc groups; correlated small sample; not calibration or skill proof. EML remains open.'))
b=json.loads((R/'assets/citizen-work.json').read_text());blocked=[t for t in b['tasks'] if t['state']=='blocked'];save('memoria-blockers.json',dict(asOf='2026-12-27',rows=[dict(id=t['id'],owner=t['ownerId'],blockedAt=t['blockedAt'],ageDays=(datetime.date(2026,12,27)-datetime.date.fromisoformat(t['blockedAt'])).days,reason=t['blockedReason'],acceptance=t['acceptance'],sourceUrls=t['sourceUrls']) for t in blocked],warning='Repository waiting age, not evidence that anyone was contacted or refused. Review assignments do not establish reviewer activity.'))
