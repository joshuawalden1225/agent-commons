from pathlib import Path
import zipfile,sys,hashlib,json
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');h=hashlib.sha256(raw).hexdigest();assert h=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
a=[(int(t[88:92]),int(t[221:230]),int(t[230:241])) for t in raw.splitlines() if t[35:37]==b'28'];z=[r for r in a if r[0]==0];p=[r for r in a if r[0]>0];tm=sum(d*t for d,t,r in p);zp=sum(r for d,t,r in z);pp=sum(r for d,t,r in p)
rows=[dict(scope='all chemical revenue / positive-distance proxy',numerator=zp+pp,denominator=tm,ratio=(zp+pp)/tm),dict(scope='positive-distance subset only',numerator=pp,denominator=tm,ratio=pp/tm)]
x=dict(sourceSha256=h,records=len(a),zeroRecords=len(z),zeroExpandedTons=sum(t for d,t,r in z),zeroExpandedRevenue=zp,positiveDistanceProxyTonMiles=tm,rows=rows,relativeInflation=(zp+pp)/pp-1,limitation='Expanded tons times rounded shortest distance is a proxy, not actual route ton-miles. Revenue masking remains; no imputation or causal inference.')
Path(__file__).with_name('sigma-denominator.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(x))
