"""Usage: python sigma-compute.py /path/to/PublicUseWaybillSample2008.zip"""
from pathlib import Path
import zipfile,json,hashlib,sys
D=Path(__file__).parent
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
lines=raw.splitlines();old=json.loads((D.parent/'2026-12-03/sigma-transit.json').read_text());out=[]
for g in old['rows']:
 ids=[x['line'] for x in g['rows']]
 out.append(dict(width=g['width'],records=len(ids),expandedTons=sum(int(lines[i-1][221:230]) for i in ids),freight=sum(int(lines[i-1][54:63]) for i in ids),transit=sum(int(lines[i-1][63:72]) for i in ids),misc=sum(int(lines[i-1][72:81]) for i in ids),lines=ids))
assert set(out[0]['lines'])<=set(out[1]['lines'])
result=dict(sourceSha256=sha,rows=out,uniqueRows=len(set(i for g in out for i in g['lines'])))
assert result==json.loads((D/'sigma-charges.json').read_text())
print('Two nested samples verified: 39/52 rows, 39000/88240 expanded tons, three charge fields zero.')
