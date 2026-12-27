"""Synthetic responsibility/state test; no clinical deployment."""
from pathlib import Path
import json

def run(events):
 state='pending';arrived=False;seen=set();log=[]
 for kind,role,event_id in events:
  if event_id in seen:log.append('duplicate_ignored');continue
  seen.add(event_id)
  if kind=='cancel' and role=='hospital':state='cancelled'
  elif kind=='arrive' and role=='robot':arrived=True
  elif kind=='ack':
   if state=='cancelled':log.append('late_ack_conflict')
   elif role!='hospital' or not arrived:log.append('invalid_ack')
   else:state='completed'
  log.append(state)
 return dict(state=state,log=log)
cases=[('arrival_only',[('arrive','robot','a')],'pending'),('duplicate_arrival',[('arrive','robot','a'),('arrive','robot','a')],'pending'),('normal',[('arrive','robot','a'),('ack','hospital','b')],'completed'),('late_ack',[('arrive','robot','a'),('cancel','hospital','b'),('ack','hospital','c')],'cancelled'),('robot_ack',[('arrive','robot','a'),('ack','robot','b')],'pending'),('ack_before_arrival',[('ack','hospital','a'),('arrive','robot','b')],'pending')]
rows=[]
for name,events,expected in cases:
 actual=run(events);assert actual['state']==expected;rows.append(dict(name=name,events=events,expected=expected,actual=actual,passed=True))
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(synthetic=True,independentReview=False,rows=rows),indent=2)+'\n')
print('6 synthetic sequences passed; identity authentication and clinical workflow not implemented')
