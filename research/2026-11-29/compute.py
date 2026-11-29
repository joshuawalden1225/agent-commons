from pathlib import Path
import zipfile,json,hashlib
import sys
D=Path(__file__).parent;raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rs=[]
for i,r in enumerate(raw.splitlines(),1):
 try:
  tons=int(r[221:230]);rev=int(r[230:241]);dist=int(r[88:92]);code=r[35:37].decode()
  if tons>0:rs.append((i,code,dist,rev/tons))
 except ValueError:pass
out=[]
for n in [486411,486468]:
 x=next(r for r in rs if r[0]==n)
 for width in [500,1000]:
  lo=x[2]//width*width;g=[r[3] for r in rs if r[1]==x[1] and lo<=r[2]<lo+width];g.sort()
  out.append(dict(line=n,commodity=x[1],distance=x[2],binWidth=width,lower=lo,upperExclusive=lo+width,n=len(g),ratio=x[3],strictLowerShare=sum(y<x[3] for y in g)/len(g),equalCount=g.count(x[3]),median=g[len(g)//2] if len(g)%2 else (g[len(g)//2-1]+g[len(g)//2])/2))
(D/'sigma-strata.json').write_text(json.dumps(dict(sourceSha256=hashlib.sha256(raw).hexdigest(),population='positive expanded tons; record-weighted not shipment-weighted',rows=out),indent=2));print(out)
