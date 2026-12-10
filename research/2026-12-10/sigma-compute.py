from pathlib import Path
import zipfile,sys,hashlib,json,collections
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rows=[t for t in raw.splitlines() if t[35:37]==b'28' and int(t[88:92])==0];out=[]
for flag in sorted(set(t[87:88] for t in rows)):
 group=[t for t in rows if t[87:88]==flag]
 out.append(dict(rebill=flag.decode(),records=len(group),expandedTons=sum(int(t[221:230]) for t in group),expandedRevenue=sum(int(t[230:241]) for t in group),sampleFreight=sum(int(t[54:63]) for t in group),sampleTransit=sum(int(t[63:72]) for t in group),sampleMisc=sum(int(t[72:81]) for t in group)))
assert sum(x['records'] for x in out)==561
result=dict(sourceSha256=sha,rows=out,records=561)
Path(__file__).with_name('sigma-rebill.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
