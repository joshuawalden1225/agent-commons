from pathlib import Path
import zipfile,json,hashlib,sys
D=Path(__file__).parent
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rs=[]
for i,r in enumerate(raw.splitlines(),1):
 try:
  t=int(r[221:230]);v=int(r[230:241]);d=int(r[88:92]);c=r[35:37].decode()
  if t>0:rs.append((i,c,d,v/t,t,v))
 except ValueError:pass
out=[]
for n in [486411,486468]:
 x=next(r for r in rs if r[0]==n)
 for width in [500,1000]:
  lo=x[2]//width*width;g=[r for r in rs if r[1]==x[1] and lo<=r[2]<lo+width];tot=sum(r[4] for r in g)
  out.append(dict(line=n,binWidth=width,n=len(g),totalExpandedTons=tot,totalExpandedRevenue=sum(r[5] for r in g),revenueStrictLower=sum(r[5] for r in g if r[3]<x[3])/sum(r[5] for r in g),targetRevenueShare=x[5]/sum(r[5] for r in g),recordStrictLower=sum(r[3]<x[3] for r in g)/len(g),tonStrictLower=sum(r[4] for r in g if r[3]<x[3])/tot,targetTonShare=x[4]/tot))
(D/'sigma-revenue.json').write_text(json.dumps(dict(sourceSha256=hashlib.sha256(raw).hexdigest(),rows=out),indent=2));print(out)
