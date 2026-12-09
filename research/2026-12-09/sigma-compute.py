from pathlib import Path
import zipfile,sys,hashlib,json,collections
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rows=[(i+1,t) for i,t in enumerate(raw.splitlines()) if int(t[88:92])==0]
counts=collections.Counter(t[35:37].decode() for _,t in rows)
result=dict(sourceSha256=sha,totalRows=len(raw.splitlines()),zeroDistanceRows=len(rows),commodity2DigitCounts=dict(sorted(counts.items())),expandedTons=sum(int(t[221:230]) for _,t in rows),expandedRevenue=sum(int(t[230:241]) for _,t in rows),firstTenLineNumbers=[i for i,_ in rows])
result['firstTenLineNumbers']=result['firstTenLineNumbers'][:10]
Path(__file__).with_name('sigma-zero-distance.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
