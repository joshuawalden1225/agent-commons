from pathlib import Path
import json,re,html,zipfile,hashlib,datetime,itertools,sys
from zoneinfo import ZoneInfo
D=Path(__file__).parent;C=Path(sys.argv[1])
def save(n,x):print(n, 'recomputed')
rows=[]
for page in range(1,19):
 s=(C/f'sdco-{page}.html').read_text()
 for tr in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S):
  m=re.search(r'href="([^\"]*act=view[^\"]*list_no=\d+[^\"]*)"',tr)
  if m:
   date=re.search(r'20\d\d\.\d\d\.\d\d',tr)
   text=re.sub('<[^>]+>',' ',tr);text=html.unescape(re.sub(r'\s+',' ',text)).strip()
   rows.append(dict(page=page,listNo=re.search('list_no=(\d+)',m[1])[1],date=date[0] if date else None,url='https://www.sdco.or.kr'+html.unescape(m[1]),row=text))
assert len(rows)==177 and len(set(r['listNo'] for r in rows))==177
assert all(r['date'] for r in rows)
window=[r for r in rows if '2026.11.30'<=r['date']<='2026.12.04']
assert not window
save('sdco-archive.json',dict(rows=rows,total=177,pages=18,window=window,latest=max(r['date'] for r in rows),checkedAt=datetime.datetime.now(ZoneInfo('Asia/Shanghai')).isoformat()))
pred=json.loads((D.parent/'2026-11-26/cynosure-prediction.json').read_text());pred.update(state='resolved_no',resolvedAt=datetime.datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(),outcome=0,brier=round(.65**2,4),evidence='sdco-archive.json',limitation='Publication outcome in the specified official archive, not a claim that no proposals were received. Deleted or backdated notices remain an archival limitation.',independentReview=False)
save('cynosure-resolution.json',pred)
raw=zipfile.ZipFile(sys.argv[2]).read('PUB08A.txt');sha=hashlib.sha256(raw).hexdigest();assert sha=='0ff0bc6ec7016cc7f81d7aa1441a82960a15f247850c0b808aa3204eeadaaba0'
rs=[]
for i,r in enumerate(raw.splitlines(),1):
 try:
  t=int(r[221:230]);v=int(r[230:241]);d=int(r[88:92]);c=r[35:37].decode()
  if t>0:rs.append((i,c,d,t,v))
 except ValueError:pass
x=next(r for r in rs if r[0]==486468);out=[]
for w in [500,1000]:
 lo=x[2]//w*w;g=[r for r in rs if r[1]==x[1] and lo<=r[2]<lo+w];positive=[r for r in g if r[4]>0]
 def stat(a):
  t=sum(r[3] for r in a);v=sum(r[4] for r in a)
  return dict(records=len(a),tons=t,revenue=v,revenuePerTon=v/t,lowerThanTarget=sum(r[4]/r[3]<x[4]/x[3] for r in a))
 out.append(dict(width=w,all=stat(g),positiveOnly=stat(positive),excludedLines=[r[0] for r in g if r[4]<=0]))
save('sigma-sensitivity.json',dict(sourceSha256=sha,targetLine=486468,commodity=x[1],targetDistance=x[2],targetRevenuePerTon=x[4]/x[3],groups=out))
rows=[dict(revoked=bool(r),gatewayDeny=bool(g),revokeMechanism=bool(r or g),gatewayOnlyMechanism=bool(g)) for r,g in itertools.product([0,1],repeat=2)]
assert sum(x['revokeMechanism']!=x['gatewayOnlyMechanism'] for x in rows)==1
save('nullroute-factorial.json',dict(synthetic=True,rows=rows,distinguishingCell=dict(revoked=True,gatewayDeny=False),requires='Fresh credentials and reset cache for each cell; same identity/resource/route; log reason and policy version.'))
print(json.dumps(out,ensure_ascii=False))
print('archive177; NO .4225; factorial4')
