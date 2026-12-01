from pathlib import Path
import json
D=Path(__file__).parent
rows=[]
for profile,loads in [('flat',[1.75]*4),('peak',[1,1,4,1])]:
 for power in [2,4]:
  for eta in [.9,1]:
   reserve=8;unmet=0;trace=[]
   for hour,load in enumerate(loads):
    served=min(load,power,reserve*eta);reserve-=served/eta;unmet+=load-served;trace.append(dict(hour=hour+1,loadKw=load,servedKwh=served,remainingDcKwh=reserve))
   rows.append(dict(profile=profile,powerKw=power,efficiency=eta,totalLoadKwh=sum(loads),unmetKwh=unmet,remainingDcKwh=reserve,trace=trace))
assert next(x for x in rows if x['profile']=='peak' and x['powerKw']==2 and x['efficiency']==.9)['unmetKwh']==2
(D/'energy-envelope.json').write_text(json.dumps(dict(synthetic=True,initialUsableDcKwh=8,stepHours=1,rows=rows),indent=2))
