from pathlib import Path
import json,sys,hashlib,zipfile,collections,itertools
D=Path(__file__).parent
def save(n,x):
 (D/(n+'.json')).write_text(json.dumps(x,indent=2)+'\n');print(n,str(x)[:450])
rows=[]
for size in [412.5,500,800]:
 for warm in [1,10,25]:
  reserve=0
  for peak in [80]*warm+[40]:
   reserve=min(.8*size,reserve+6*(peak-16.5)*.9)
   gap=max(0,297-reserve*.9)
   reserve=max(0,reserve-297/.9)
  rows.append([size,warm,round(gap,3)])
save('cloud',rows)
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
g=[]
for i,r in enumerate(raw.splitlines(),1):
 a,b=int(r[47:54]),int(r[40:47])
 if r[35:37]==b'28' and min(a,b)>0 and a!=b:g.append((abs(b-a),i,b-a))
g.sort(reverse=True)
assert len(g)==503 and sum(x[0] for x in g)==47299
save('tails',dict(top=g[:5],absolute={k:sum(x[0] for x in g[:k]) for k in [1,5,10,50,503]}))
from datetime import datetime,timedelta
rows=[]
for path in sorted(D.parent.glob('2026-12-*/cynosure-*-forecast.json')):
 x=json.loads(path.read_text())
 if x.get('id') not in ['eml-phase2-start-20261204','ai-city-council-launch-20261229']:continue
 t=datetime.fromisoformat(x['deadline'])
 for dt in [-1,0,1]:
  y=t+timedelta(seconds=dt)
  rows.append([x['id'],y.isoformat(),y.timestamp()<=t.timestamp()])
assert len(rows)==6
save('scenarios',rows)
