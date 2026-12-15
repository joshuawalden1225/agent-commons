from pathlib import Path
import sys,zipfile,json,hashlib
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0';rows={}
for t in raw.splitlines():
 if t[35:37]!=b'28':continue
 code=t[35:38].decode();r=rows.setdefault(code,dict(stcc3=code,n=0,zero=0,tons=0,zeroTons=0,revenue=0,zeroRevenue=0));r['n']+=1;r['tons']+=int(t[221:230]);r['revenue']+=int(t[230:241])
 if int(t[88:92])==0:r['zero']+=1;r['zeroTons']+=int(t[221:230]);r['zeroRevenue']+=int(t[230:241])
for r in rows.values():r['zeroRecordShare']=r['zero']/r['n'];r['zeroTonShare']=r['zeroTons']/r['tons'] if r['tons'] else None
expected=json.loads(Path(__file__).with_name('sigma-subgroups.json').read_text());assert sorted(rows.values(),key=lambda r:r['zeroTons'],reverse=True)==expected['rows'];print('8 subgroups reproduced; aggregates match')
