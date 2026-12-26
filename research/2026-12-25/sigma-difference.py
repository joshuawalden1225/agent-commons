"""Partition billed/actual weight differences without assuming zeros mean absence."""
from pathlib import Path
import zipfile,sys,hashlib,json,collections
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rows=[r for r in raw.splitlines() if r[35:37]==b'28'];assert len(rows)==54996
out=collections.defaultdict(lambda:dict(n=0,billed=0,actual=0,expandedDifference=0))
for r in rows:
 b,a,f=int(r[40:47]),int(r[47:54]),int(r[99:102]);k='equal' if a==b else 'actual_zero' if a==0 else 'actual_less' if a<b else 'actual_greater';v=out[k];v['n']+=1;v['billed']+=b;v['actual']+=a;v['expandedDifference']+=(b-a)*f
assert sum(v['expandedDifference'] for v in out.values())==35469003
result=dict(rawSha256=sha,subset='STCC28,2008',rows=[dict(category=k,**v) for k,v in sorted(out.items())],warning='A numeric zero does not by itself distinguish missing actual weight from a measured zero. No per-row causal attribution.')
Path(__file__).with_name('sigma-difference.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
