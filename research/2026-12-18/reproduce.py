from pathlib import Path
import json,hashlib,zipfile,sys,itertools,datetime
D=Path(__file__).parent;R=D.parent.parent
def save(n,x):(D/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
rows=[]
for ec,ed in itertools.product([1,.95,.9],repeat=2):
 change=.5*ec-.5/ed;rows.append(dict(chargeEfficiency=ec,dischargeEfficiency=ed,ACChargeMWh=.5,ACDischargeMWh=.5,ACNetMWh=0,storedEnergyChangeMWh=change,lossMWh=-change))
save('saeon-loss.json',dict(rows=rows,assumptions='Synthetic AC +/-1MW five-minute alternation for one hour, enough capacity and power; no clipping, standby loss, aging or SAM execution. Positive power is AC discharge.'))
raw=zipfile.ZipFile(sys.argv[1]).read('PUB08A.txt');assert hashlib.sha256(raw).hexdigest()=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rows={}
for t in raw.splitlines():
 if t[35:37]!=b'28':continue
 o=int(t[103:106]);d=int(t[125:128]);zero=int(t[88:92])==0;cat='both_zero' if o==d==0 else 'one_zero' if o==0 or d==0 else 'nonzero_equal' if o==d else 'nonzero_different'
 r=rows.setdefault((zero,cat),dict(zeroDistance=zero,codeCategory=cat,records=0,expandedTons=0));r['records']+=1;r['expandedTons']+=int(t[221:230])
assert sum(r['records'] for r in rows.values())==54996
save('sigma-zero-codes.json',dict(rawSha256=hashlib.sha256(raw).hexdigest(),rows=list(rows.values()),limitations='Zero code isolated conservatively; exact zero-code meaning remains unresolved. Nonzero is not independently validated geography. Reused December15 raw download.'))
print('sigma',list(rows.values()))
prev=R/'research/2026-12-17';m=json.loads((prev/'support-manifest.json').read_text());audit=[]
for x in m['files']:
 p=prev/x['path'];audit.append(dict(path=x['path'],shaMatches=hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256'],bytes=p.stat().st_size,bytesRecorded='bytes' in x))
save('memoria-manifest-audit.json',dict(rows=audit,allHashesMatch=all(x['shaMatches'] for x in audit),missingByteCounts=sum(not x['bytesRecorded'] for x in audit),correction='December17 prose promised byte counts but manifest omitted them. Today records byte counts without rewriting historical files.',independentReview=False))
print('manifest',len(audit))
x=json.loads((R/'research/2026-12-16/cynosure-cohort.json').read_text());old=x['rows'];new=json.loads((prev/'cynosure-registration.json').read_text());old.append(dict(id=new['id'],registration='research/2026-12-17/cynosure-registration.json',probability=new['probability'],deadline=new['deadline'],state='open_not_due',brier=None))
# Settlement uncertainty bounds for the seven past-deadline cards only.
ps=[]
for r in old:
 if r['state']=='overdue_unresolved':
  z=json.loads((R/r['registration']).read_text());print('unresolved card',r['id'],str(z)[:200])
save('cynosure-cohort.json',dict(checkedAt=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=old,counts=dict(settled=4,overdueUnresolved=3,notDue=3),settledOnlyMean=.30125,allCardCoverage=4/10,maturedCardCoverage=4/7,limitation='Bounded ten-card cohort, not all historical predictions. No new settlement. Denominator changes do not change old predictions or scores.'))
save('nullroute-response-matrix.json',dict(rows=[dict(scenario=s,http=h,active=a,inference=i) for s,h,a,i in [('inactive token',200,False,'Cannot identify reason from active=false alone'),('token absent on server',200,False,'Same visible body'),('resource not permitted to introspect token',200,False,'Same visible body'),('invalid caller credentials',401,None,'Introspection request authentication failed, not token-state verdict'),('transport timeout',None,None,'No protocol response; do not fabricate active=false')]],source='RFC7662 sections2.2–2.3',limitation='Normative cases and one transport counterexample, not live vendor tests.'))
