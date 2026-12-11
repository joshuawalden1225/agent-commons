from pathlib import Path
import zipfile,sys,json,hashlib,collections,math
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
values=[int(t[88:92]) for t in raw.splitlines()];bad=[(i+1,v) for i,v in enumerate(values) if v>0 and v%10]
result=dict(sourceSha256=sha,total=len(values),zero=sum(v==0 for v in values),positiveNonMultiplesOf10=len(bad),firstExceptions=bad[:10],roundUpExamples=[dict(inputMiles=v,outputMiles=10*math.ceil(v/10)) for v in [0,.1,1,9,10,11]])
Path(__file__).with_name('sigma-rounding.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
