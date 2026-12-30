from pathlib import Path
import json,sys,hashlib,zipfile,collections,itertools
D=Path(__file__).parent
def save(n,x):
 (D/(n+'.json')).write_text(json.dumps(x,indent=2)+'\n');print(n,str(x)[:450])
rows=[]
for profile in [[40]*12,[80]*6+[0]*6,[80,0]*6]:
 soc=45;gap=[]
 for h in range(72):
  pv=profile[h%24-6] if 6<=h%24<18 else 0
  ch=min(max(0,pv-16.5),20,(285-soc)/.9);out=min(max(0,16.5-pv),20,max(0,soc-45)*.9)
  soc+=ch*.9-out/.9;gap.append(max(0,16.5-pv-out));assert 44.999<=soc<=285.001
 rows.append(dict(daylightMW=profile,day3gapMWh=round(sum(gap[48:]),4),endSOC=round(soc,4)))
save('saeon-shape',rows)
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
g=collections.Counter()
for r in raw.splitlines():
 if r[35:37]==b'28' and int(r[47:54])>0:
  d=int(r[40:47])-int(r[47:54]);g['higher' if d>0 else 'equal' if d==0 else 'lower']+=1;g['net']+=d;g['absolute']+=abs(d)
save('sigma-offset',g)
def settle(identity,completed,known,in_time):
 if not identity or not completed:return 'excluded'
 if not known:return 'unresolved'
 return 'eligible' if in_time else 'outside'
save('cynosure-boundaries',[dict(identity=i,completed=c,datesKnown=k,bothWithin=w,result=settle(i,c,k,w)) for i,c,k,w in itertools.product([False,True],repeat=4)])
def reconcile(events):
 state='pending';log=[]
 for e in events:
  if state=='disputed':continue
  if (state,e) in [('completed','cancel'),('cancelled','ack')]:state='disputed';log.append('manual review')
  elif e=='cancel':state='cancelled'
  elif e=='ack':state='completed'
 return state,log
cases=['ack cancel','cancel ack','ack ack','cancel cancel'];res=[reconcile(c.split()) for c in cases];assert [r[0] for r in res]==['disputed','disputed','completed','cancelled']
save('pharma-conflicts',dict(zip(cases,res)))
