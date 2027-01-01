from pathlib import Path
import json,sys,hashlib,zipfile,collections,itertools
D=Path(__file__).parent
def save(n,x):
 (D/(n+'.json')).write_text(json.dumps(x,indent=2)+'\n');print(n,str(x)[:450])
rows=[]
for size in (300,400,450,460,500):
 cap=63.5
 for profile in [[80]*6+[0]*6,[80,0]*6]:
  soc=.15*size;gap=[]
  for h in range(72):
   pv=profile[h%24-6] if 6<=h%24<18 else 0
   ch=min(max(0,pv-16.5),cap,(.95*size-soc)/.9);out=min(max(0,16.5-pv),20,max(0,soc-.15*size)*.9)
   soc+=ch*.9-out/.9;gap.append(max(0,16.5-pv-out));assert .15*size-.001<=soc<=.95*size+.001
  rows.append([size,profile[1],round(sum(gap[48:]),4)])
save('capacity',rows)
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rows=[]
for i,r in enumerate(raw.splitlines(),1):
 if r[35:37]==b'28' and min(int(r[47:54]),int(r[40:47]))>0 and int(r[99:102])==2 and int(r[47:54])!=int(r[40:47]):
  rows.append(dict(line=i,billed=int(r[40:47]),actual=int(r[47:54])))
assert len(rows)==1
save('outlier',rows)
save('scenarios',[dict(both=q,onlyEML=round(.6-q,3),onlyCouncil=round(.65-q,3),neither=round(q-.25,3)) for q in (.25,.39,.60)])
