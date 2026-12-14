from pathlib import Path
import json,itertools,datetime,hashlib
D=Path(__file__).resolve().parent;R=D.parent.parent
save=lambda n,x:(D/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
rows=[]
for e,h,delay in itertools.product([.1,1],[1,5,15],[0,1,3,5]):
 run=min(max(0,(h-delay)/60),max(0,(e-.05)/3)) if e>.05 else 0
 start=.05 if run>0 else 0
 rows.append(dict(initialMWh=e,windowMinutes=h,startupMinutes=delay,runMinutes=run*60,mainMWh=run*2.8,auxMWh=run*.2,startupMWh=start,endMWh=e-start-run*3))
 assert abs(e-start-run*2.8-run*.2-rows[-1]['endMWh'])<1e-9
save('saeon-delay.json',dict(rows=rows,assumption='Synthetic fixed 0.05MWh startup, no energy consumed if no positive run possible; 3MW incl 0.2MW auxiliaries. No charging or startup power limit.'))
rows=[]
for a,b,k1,k2 in itertools.product([False,True],repeat=4):
 rows.append(dict(A=a,B=b,K1=k1,K2=k2,shared=k1 and(a or b),separate=(a and k1)or(b and k2)))
save('nullroute-separate-gates.json',dict(rows=rows,sharedSuccess=sum(r['shared'] for r in rows),separateSuccess=sum(r['separate'] for r in rows),gains=sum(not r['shared'] and r['separate'] for r in rows),losses=sum(r['shared'] and not r['separate'] for r in rows),minimalCuts=[['A','B'],['A','K2'],['K1','B'],['K1','K2']],limitation='Boolean states not empirical probabilities; credentials can still have common issuer or power supply.'))
x=json.loads((R/'research/2026-12-12/sigma-denominator.json').read_text());rows=[]
for miles in [0,1,10,100,1000]:
 denominator=x['positiveDistanceProxyTonMiles']+x['zeroExpandedTons']*miles
 rows.append(dict(hypotheticalMeanMiles=miles,proxyTonMiles=denominator,ratio=x['rows'][0]['numerator']/denominator))
save('sigma-distance-bounds.json',dict(rows=rows,baseline='research/2026-12-12/sigma-denominator.json',baselineSha256=hashlib.sha256((R/'research/2026-12-12/sigma-denominator.json').read_bytes()).hexdigest(),limitation='Sensitivity only: not imputed distances, not actual route ton miles. Assumes same ton-weighted mean for omitted group.'))
