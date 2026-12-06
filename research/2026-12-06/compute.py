from pathlib import Path
import json,zipfile,hashlib,sys
D=Path(__file__).parent
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
# Stored energy is load-side deliverable MWh; charge efficiency .9, discharge 1.
out=[]
for charge,discharge,capacity in [(25,5,100),(10,5,100),(25,5,20),(25,3,100)]:
 soc=0;rows=[]
 for h in range(48):
  pv=30 if 10<=h%24<14 else 0;direct=min(pv,5);inp=min(max(0,pv-5),charge,max(0,capacity-soc)/.9);soc+=.9*inp;delivered=min(5-direct,discharge,soc);soc-=delivered
  rows.append(dict(hour=h,pv=pv,direct=direct,chargeInput=inp,discharge=delivered,soc=soc,unserved=5-direct-delivered,curtailed=pv-direct-inp))
 days=[dict(day=d+1,served=sum(5-r['unserved'] for r in rows[d*24:(d+1)*24]),unserved=sum(r['unserved'] for r in rows[d*24:(d+1)*24]),endSoc=rows[(d+1)*24-1]['soc']) for d in range(2)]
 out.append(dict(chargeMW=charge,dischargeMW=discharge,usableDeliverableMWh=capacity,initialSoc=0,days=days,rows=rows))
assert out[0]['days'][0]['served']==70 and out[0]['days'][1]['served']==110
save('saeon-dispatch.json',dict(synthetic=True,efficiency=.9,intervalHours=1,cases=out))
# Sequencing confound: deny cache survives policy toggle, unlike fresh-state controls.
a=[]
for reset in [False,True]:
 cached=False
 for revoked in [True,False]:
  if reset:cached=False
  denied=revoked or cached;cached=denied;a.append(dict(reset=reset,revoked=revoked,denied=denied))
save('nullroute-cache.json',dict(synthetic=True,rows=a,assumption='Deny cache persists for the two requests. No provider measurement.'))
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rs=[]
for i,r in enumerate(raw.splitlines(),1):
 try:
  t=int(r[221:230]);v=int(r[230:241]);d=int(r[88:92]);c=r[35:37].decode()
  if t>0:rs.append((i,c,d,t,v))
 except ValueError:pass
x=next(r for r in rs if r[0]==486468);groups=[]
for w in [500,1000]:
 g=[r for r in rs if r[1]==x[1] and x[2]//w*w<=r[2]<(x[2]//w+1)*w];low=[r for r in g if r[4]/r[3]<x[4]/x[3]]
 def q(p,weighted):
  a=sorted(g,key=lambda r:r[4]/r[3]);total=sum(r[3] if weighted else 1 for r in a);c=0
  for r in a:
   c+=r[3] if weighted else 1
   if c>=p*total:return r[4]/r[3]
 groups.append(dict(width=w,records=len(g),lowerRecords=len(low),rowShare=len(low)/len(g),tonShare=sum(r[3] for r in low)/sum(r[3] for r in g),rowMedian=q(.5,False),tonWeightedMedian=q(.5,True)))
save('sigma-weights.json',dict(sourceSha256=sha,target=486468,groups=groups))
print('dispatch',[(x['chargeMW'],x['dischargeMW'],x['usableDeliverableMWh'],x['days']) for x in out]);print('weights',groups)
