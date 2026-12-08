from pathlib import Path
import json,itertools,hashlib
D=Path(__file__).parent;P=D.parent/'2026-12-07'
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
e=json.loads((P/'energy-cycles.json').read_text());out=[]
for c in e['cases']:
 if c['auxiliaryMW']!=.2:continue
 for priority in ['main_first','aux_first']:
  days=[]
  for day in range(7):
   main=aux=0
   for r in c['rows'][day*24:(day+1)*24]:
    supply=r['direct']+r['discharge']
    m=min(5,supply) if priority=='main_first' else min(5,max(0,supply-.2));a=min(.2,max(0,supply-m));main+=m;aux+=a
   days.append(dict(day=day+1,mainServedMWh=main,auxServedMWh=aux,mainUnservedMWh=120-main))
  out.append(dict(dischargeMW=c['dischargeMW'],priority=priority,days=days))
save('saeon-allocation.json',dict(synthetic=True,source='../2026-12-07/energy-cycles.json',sourceSha256=hashlib.sha256((P/'energy-cycles.json').read_bytes()).hexdigest(),caveat='Ex-post allocation, not a physical dispatch with mandatory auxiliaries.',cases=out))
# Minimal cut sets of (A or B) and I.
nodes=['A','B','I'];cuts=[]
for k in range(1,4):
 for combo in itertools.combinations(nodes,k):
  alive={n:n not in combo for n in nodes};fails=not((alive['A'] or alive['B']) and alive['I'])
  if fails and not any(set(c)<=set(combo) for c in cuts):cuts.append(combo)
assert cuts==[('I',),('A','B')];save('nullroute-cuts.json',dict(synthetic=True,expression='(A or B) and I',minimalCutSets=cuts,independenceNotAssumed=True))
s=json.loads((P/'sigma-distance.json').read_text());rows=[]
for g in s['groups']:
 rows.append(dict(width=g['width'],excludedFraction=g['zeroDistanceExcluded']/g['records'],rowMeanToAggregateRatio=g['meanRowRevenuePerTonMile']/g['ratioRevenuePerTonMile'],relativeExcess=g['meanRowRevenuePerTonMile']/g['ratioRevenuePerTonMile']-1))
save('sigma-sensitivity.json',dict(inputSha256=hashlib.sha256((P/'sigma-distance.json').read_bytes()).hexdigest(),rows=rows,scope='Recalculation of archived aggregates, not a fresh raw-waybill pass.'))
print(out);print(rows)
