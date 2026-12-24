"""Recompute four candidate expansion identities for STCC28 in PUB08A."""
from pathlib import Path
import json,hashlib,zipfile,sys
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt')
sha=hashlib.sha256(raw).hexdigest()
assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
lines=raw.splitlines();assert all(len(t)==247 for t in lines)
rows=[t for t in lines if t[35:37]==b'28'];assert len(rows)==54996
out=[]
for label,start in [('billed',40),('actual',47)]:
 for mode in ['exact','theoretical']:
  matches=pred=observed=0
  for t in rows:
   # int accepts padded ASCII; factor has implied two decimals only in exact field.
   factor100=int(t[94:99]) if mode=='exact' else int(t[99:102])*100
   v=int(t[start:start+7])*factor100;e=int(t[221:230])*100
   matches+=v==e;pred+=v;observed+=e
  out.append(dict(weight=label,factor=mode,records=len(rows),exactMatches=matches,unmatched=len(rows)-matches,predictedTons=pred/100,observedExpandedTons=observed//100,residualTons=(pred-observed)/100))
assert next(x for x in out if x['weight']=='billed' and x['factor']=='theoretical')['unmatched']==0
result=dict(rawSha256=sha,file='PUB08A.txt',totalFileRows=len(lines),filter='STCC starts28, columns36-37',rows=out,limitation='Arithmetic identity for this2008 STCC28 subset, not an external validation of population estimates; rounding/other years not generalised.')
Path(__file__).with_name('sigma-weight-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(out))
