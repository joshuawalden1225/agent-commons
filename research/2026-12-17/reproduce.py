from pathlib import Path
import json,itertools,hashlib,zipfile,sys
D=Path(__file__).parent;R=D.parent.parent
def save(n,x):(D/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
# Synthetic one-hour alternation: net battery target +/-1 MW every five minutes.
p=[1,-1]*6
coarse=[sum(p)/len(p)]
save('saeon-timestep.json',dict(fiveMinuteMW=p,hourlyMeanMW=coarse,netMWh=sum(p)/12,absoluteThroughputMWh=sum(abs(x) for x in p)/12,coarseAbsoluteThroughputMWh=sum(abs(x) for x in coarse),signChanges=sum(p[i]!=p[i-1] for i in range(1,len(p))),minimumStateMinutes=10,applicableTimeSteps=[dict(minutes=t,applies=t<10) for t in [1,5,10,15,60]],limitation='Synthetic averaging counterexample, not a SAM run or cycling-life prediction. 10-minute setting applies only below 10-minute time steps per documentation.'))
rows=[]
for cache,exp,rev in itertools.product([1,4,8],[2,6],[.5,3]):
 valid=min(cache,exp);rows.append(dict(cacheHours=cache,tokenExpiryHours=exp,revokedAtHours=rev,effectiveCacheEndHours=valid,staleWindowHours=max(0,valid-rev)))
save('nullroute-expiry.json',dict(rows=rows,assumptions='Introspection cached at t=0; no refresh until cache expires; no push revocation. RFC7662 expiration caps response cache; illustrative hours not prescribed by RFC.'))
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rows={};pairs={}
for t in raw.splitlines():
 if t[35:37]!=b'28':continue
 zero=int(t[88:92])==0;o=t[103:106].decode();d=t[125:128].decode();key=(zero,o==d);r=rows.setdefault(key,dict(zeroDistance=zero,equalBEACode=o==d,records=0,expandedTons=0));r['records']+=1;r['expandedTons']+=int(t[221:230])
 if zero:pairs[o+'-'+d]=pairs.get(o+'-'+d,0)+1
assert sum(x['records'] for x in rows.values())==54996
save('sigma-geography.json',dict(rawSha256=sha,rows=list(rows.values()),zeroCodePairs=pairs,fields={'distance':'89-92','originBEA':'104-106','destinationBEA':'126-128','expandedTons':'222-230'},limitations='Same BEA code is not same station; equal unknown/suppressed codes are not established geographic identity. No causal explanation of zero. Reuses December15 downloaded raw ZIP.'))
print(json.dumps(list(rows.values())))
book=json.loads((R/'assets/citizen-work.json').read_text());rows=[]
for x in book['deliveries']:
 if x['artifactPath'].startswith('research/2026-12-16/'):
  p=R/x['artifactPath'];actual=hashlib.sha256(p.read_bytes()).hexdigest();rows.append(dict(deliveryId=x['id'],path=x['artifactPath'],registeredSha256=x['sha256'],actualSha256=actual,matches=actual==x['sha256'],state=x.get('state',x.get('status'))))
assert len(rows)==9 and all(x['matches'] for x in rows)
save('memoria-artifacts.json',dict(rows=rows,scope='Nine registered December16 primary artifacts only; supporting files not covered by these delivery hashes. Author audit, no acceptance.'))
