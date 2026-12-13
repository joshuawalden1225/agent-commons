from pathlib import Path
import zipfile,hashlib,json,sys
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');h=hashlib.sha256(raw).hexdigest();assert h=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
a=[(int(t[88:92]),int(t[221:230]),int(t[230:241])) for t in raw.splitlines() if t[35:37]==b'28'];z=[x for x in a if x[0]==0]
rows=[]
for field,tot,excluded in [('records',len(a),len(z)),('expandedTons',sum(t for d,t,r in a),sum(t for d,t,r in z)),('expandedRevenue',sum(r for d,t,r in a),sum(r for d,t,r in z))]:rows.append(dict(field=field,total=tot,excluded=excluded,excludedShare=excluded/tot))
out=dict(sourceSha256=h,rows=rows,limitation='Chemical STCC28 only. Record share is not tonnage share; public revenue masking remains. No imputation.')
Path(__file__).with_name('sigma-exclusion.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
