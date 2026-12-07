from pathlib import Path
import json,zipfile,hashlib,sys,itertools
D=Path(__file__).resolve().parent
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
# Repeat the December6 profile for seven days; auxiliary load shares the bus.
cases=[]
for discharge,aux in itertools.product([5,3],[0,.2]):
 soc=0;rows=[]
 for h in range(168):
  pv=30 if 10<=h%24<14 else 0;load=5+aux;direct=min(pv,load);charge=min(max(pv-load,0),25,max(100-soc,0)/.9);soc+=charge*.9;out=min(load-direct,discharge,soc);soc-=out
  rows.append(dict(hour=h,pv=pv,load=load,direct=direct,charge=charge,discharge=out,soc=soc,unserved=load-direct-out,curtailed=pv-direct-charge,loss=charge*.1))
 days=[dict(day=d+1,served=sum(r['direct']+r['discharge'] for r in rows[24*d:24*(d+1)]),endSoc=rows[24*(d+1)-1]['soc']) for d in range(7)]
 residual=sum(r['pv']-r['direct']-r['discharge']-r['curtailed']-r['loss'] for r in rows)-soc
 assert abs(residual)<1e-8
 cases.append(dict(dischargeMW=discharge,auxiliaryMW=aux,days=days,balanceResidualMWh=residual,rows=rows))
save('energy-cycles.json',dict(synthetic=True,chargeMW=25,capacityLoadSideMWh=100,initialSocMWh=0,chargeEfficiency=.9,dischargeEfficiency=1,intervalHours=1,cases=cases))
# Two nominal providers, one shared identity authority: count service availability.
rows=[]
for a,b,identity in itertools.product([False,True],repeat=3):
 rows.append(dict(providerA=a,providerB=b,sharedIdentity=identity,sharedService=(a or b) and identity,independentService=a or b))
save('nullroute-dependencies.json',dict(synthetic=True,rows=rows,interpretation='Independent service column assumes independent working identity for each provider; no measured provider availability.'))
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rs=[]
for i,r in enumerate(raw.splitlines(),1):
 try:
  t=int(r[221:230]);v=int(r[230:241]);d=int(r[88:92]);c=r[35:37].decode()
  if t>0:rs.append((i,c,d,t,v))
 except ValueError:pass
x=next(r for r in rs if r[0]==486468);groups=[]
for w in [500,1000]:
 g=[r for r in rs if r[1]==x[1] and x[2]//w*w<=r[2]<(x[2]//w+1)*w];valid=[r for r in g if r[2]>0]
 groups.append(dict(width=w,records=len(g),zeroDistanceExcluded=len(g)-len(valid),ratioRevenuePerTon=sum(r[4] for r in g)/sum(r[3] for r in g),ratioRevenuePerTonMile=sum(r[4] for r in valid)/sum(r[3]*r[2] for r in valid),meanRowRevenuePerTonMile=sum(r[4]/(r[3]*r[2]) for r in valid)/len(valid)))
save('sigma-distance.json',dict(sourceSha256=sha,targetLine=486468,targetDistance=x[2],groups=groups))
print('energy',[(x['dischargeMW'],x['auxiliaryMW'],x['days']) for x in cases]);print('sigma',groups)
