# coding: utf-8
from pathlib import Path
import json,math,zipfile,hashlib,sys
D=Path(__file__).resolve().parent
def save(n,x):(D/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
# Synthetic one-hour rectangular daylight profile, deliberately not local irradiance.
rows=[]
for cf in [.15,.2,.25]:
 for load in [16.5,82.5,165]:
  pv=[200*cf*2 if 6<=h<18 else 0 for h in range(24)]
  surplus=sum(max(p-load,0) for p in pv);short=sum(max(load-p,0) for p in pv)
  rows.append(dict(cf=cf,loadMW=load,pvMW=pv,pvMWh=sum(pv),loadMWh=24*load,withoutStorageDeficitMWh=short,withoutStorageSurplusMWh=surplus,idealCyclicResidualDeficitMWh=max(0,short-surplus),roundTrip90ResidualDeficitMWh=max(0,short-.9*surplus)))
assert rows[3]['pvMWh']==960 and rows[3]['withoutStorageDeficitMWh']==198 and rows[3]['idealCyclicResidualDeficitMWh']==0
save('saeon-hourly.json',dict(model='Synthetic rectangular 12h daytime; constant load; one-hour intervals. No local weather, ramp or outage data. Cyclic ideal storage has unlimited power/capacity; 90% round-trip case accounts for surplus transfer only, not initial inventory or sizing.',rows=rows))
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
groups={k:dict(n=0,billed=0,actual=0,weightedBilled=0,weightedActual=0) for k in ['all','positive_actual','zero_actual']}
for r in raw.splitlines():
 if r[35:37]!=b'28':continue
 b,a,f=int(r[40:47]),int(r[47:54]),int(r[99:102])
 for k in ['all','positive_actual' if a>0 else 'zero_actual']:
  g=groups[k];g['n']+=1;g['billed']+=b;g['actual']+=a;g['weightedBilled']+=b*f;g['weightedActual']+=a*f
for g in groups.values():g['weightedBilledActualRatio']=g['weightedBilled']/g['weightedActual'] if g['weightedActual'] else None
save('sigma-sensitivity.json',dict(rawSha256=sha,groups=groups,zeroReplacedByBilledScenarioActual=groups['all']['weightedActual']+groups['zero_actual']['weightedBilled'],limitation='Replacement is a sensitivity scenario, not imputation or truth; positive-only is a selected subset, not a corrected population estimate. Weight uses theoretical expansion factor.'))
print(json.dumps(groups,indent=2));print(json.dumps(rows[3],indent=2))
