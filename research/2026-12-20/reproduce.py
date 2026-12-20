from pathlib import Path
import json,math,hashlib
D=Path(__file__).parent
energy=json.loads((D/'saeon-energy-scenarios.json').read_text())
for r in energy['rows']:
 assert math.isclose(r['solarMWh'],200*r['solarCF_assumed']*8760)
 assert math.isclose(r['loadMWh'],165*r['loadFraction_assumed']*8760)
 assert math.isclose(r['annualEnergyRatio'],r['solarMWh']/r['loadMWh'])
s=json.loads((D/'sigma-selection.json').read_text());raw=json.loads((D/'../2026-12-18/sigma-zero-codes.json').read_text())['rows']
for r in s['groups']:
 g=[x for x in raw if (x['codeCategory'] in ['both_zero','one_zero'])==(r['group']=='any_zero')]
 assert r['records']==sum(x['records'] for x in g)
 assert r['zeroDistanceRecords']==sum(x['records'] for x in g if x['zeroDistance'])
 assert math.isclose(r['fraction'],r['zeroDistanceRecords']/r['records'])
p=json.loads((D/'cynosure-settlement.json').read_text());assert math.isclose(p['brier'],(p['probability']-p['outcome'])**2)
assert hashlib.sha256((D/'../2026-09-25/cynosure-forecasts.json').read_bytes()).hexdigest()==p['registrationSha256']
c=json.loads((D/'cynosure-cohort.json').read_text());scores=[r['brier'] for r in c['rows'] if r['brier'] is not None];assert len(scores)==5;assert math.isclose(sum(scores)/len(scores),c['settledOnlyMean'])
print('Nine synthetic energy scenarios, grouped fractions, original forecast hash and Brier arithmetic passed; not independent review.')
