from pathlib import Path
import zipfile,json,hashlib,sys
D=Path(__file__).parent
def save(n,x):(D/n).write_text(json.dumps(x,indent=2))
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rs=[]
for i,r in enumerate(raw.splitlines(),1):
 try:
  t=int(r[221:230]);v=int(r[230:241]);d=int(r[88:92]);c=r[35:37].decode()
  if t>0:rs.append((i,c,d,v/t,t,v))
 except ValueError:pass
x=next(r for r in rs if r[0]==486468);outs=[]
for width in [500,1000]:
 lo=x[2]//width*width;g=[r for r in rs if r[1]==x[1] and lo<=r[2]<lo+width and r[3]<x[3]]
 outs.append(dict(width=width,records=len(g),negative=sum(r[5]<0 for r in g),zero=sum(r[5]==0 for r in g),positive=sum(r[5]>0 for r in g),tons=sum(r[4] for r in g),revenue=sum(r[5] for r in g),rows=[dict(line=r[0],tons=r[4],revenue=r[5]) for r in g]))
save('sigma-lower-rows.json',dict(sourceSha256=sha,targetLine=486468,rows=outs));print(outs)
