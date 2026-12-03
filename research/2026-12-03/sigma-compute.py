import zipfile,hashlib,json,sys,collections
from pathlib import Path
D=Path(__file__).parent
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
lines=raw.splitlines();prev=json.loads((D.parent/'2026-12-02/sigma-lower-rows.json').read_text());out=[]
for g in prev['rows']:
 rows=[]
 for q in g['rows']:
  r=lines[q['line']-1];rows.append(dict(line=q['line'],transitCode=r[85:86].decode(),freightRevenue=int(r[54:63]),expandedRevenue=int(r[230:241]),transitCharges=int(r[63:72]),miscCharges=int(r[72:81])))
 out.append(dict(width=g['width'],transitCounts=dict(collections.Counter(x['transitCode'] for x in rows)),rows=rows))
(D/'sigma-transit.json').write_text(json.dumps(dict(sourceSha256=hashlib.sha256(raw).hexdigest(),rows=out),indent=2));print([(x['width'],x['transitCounts']) for x in out])
