"""Synthetic task-bound handover. Labels are not authentication."""
from pathlib import Path
import json

def run(events, bind_task=True):
 states={};seen=set();log=[]
 for task,kind,role,eid in events:
  key=task if bind_task else 'shared';s=states.setdefault(key,dict(arrived=False,state='pending'));dedup=(task,eid) if bind_task else eid
  if dedup in seen:log.append('duplicate');continue
  seen.add(dedup)
  if kind=='arrive' and role=='robot':s['arrived']=True
  elif kind=='cancel' and role=='hospital':s['state']='cancelled'
  elif kind=='ack' and role=='hospital' and s['arrived'] and s['state']!='cancelled':s['state']='completed'
 return states
cases=[('cross_ack',[('A','arrive','robot','1'),('B','ack','hospital','2')],{'A':'pending','B':'pending'}),('separate_success',[('A','arrive','robot','1'),('B','arrive','robot','1'),('A','ack','hospital','2'),('B','ack','hospital','2')],{'A':'completed','B':'completed'}),('cancel_isolated',[('A','cancel','hospital','1'),('B','arrive','robot','2'),('B','ack','hospital','3')],{'A':'cancelled','B':'completed'})]
rows=[]
for name,events,expected in cases:
 actual=run(events);assert {k:v['state'] for k,v in actual.items()}==expected
 rows.append(dict(name=name,events=events,expected=expected,actual=actual,unbound=run(events,False)))
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(synthetic=True,independentReview=False,rows=rows),indent=2)+'\n')
print('3 task-isolation cases passed; unbound cross-ack falsely completes')
