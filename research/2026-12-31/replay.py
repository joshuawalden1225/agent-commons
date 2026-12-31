from pathlib import Path
import json,sys,hashlib,zipfile,collections,itertools
D=Path(__file__).parent
def save(n,x):
 (D/(n+'.json')).write_text(json.dumps(x,indent=2)+'\n');print(n,str(x)[:450])
rows=[]
for cap in (20,30,40,50,60,63.5):
 for profile in [[80]*6+[0]*6,[80,0]*6]:
  soc=45;gap=[]
  for h in range(72):
   pv=profile[h%24-6] if 6<=h%24<18 else 0
   ch=min(max(0,pv-16.5),cap,(285-soc)/.9);out=min(max(0,16.5-pv),20,max(0,soc-45)*.9)
   soc+=ch*.9-out/.9;gap.append(max(0,16.5-pv-out));assert 44.999<=soc<=285.001
  rows.append([cap,profile[1],round(sum(gap[48:]),4)])
save('power',rows)
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
g=collections.defaultdict(collections.Counter)
for r in raw.splitlines():
 if r[35:37]==b'28' and min(int(r[47:54]),int(r[40:47]))>0:
  d=int(r[40:47])-int(r[47:54]);f=int(r[99:102]);v=g[f];v['rows']+=1;v['higher' if d>0 else 'equal' if d==0 else 'lower']+=1;v['net']+=d;v['expandedNet']+=d*f
assert sum(v['rows'] for v in g.values())==45786
save('factors',g)
save('scenarios',[[a,b,round(((a-.6)**2+(b-.65)**2)/2,5)] for a,b in itertools.product([0,1],repeat=2)])
