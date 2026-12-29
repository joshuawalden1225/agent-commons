"""Synthetic event acceptance boundary, not identity authentication."""
from pathlib import Path
import ast,json
previous=Path(__file__).parent.parent/'2026-12-28/pharma-protocol.py'
tree=ast.parse(previous.read_text());fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='run');ns={};exec(compile(ast.Module(body=[fn],type_ignores=[]),'previous-model','exec'),ns)
def run(events):
 states={};seen=set();log=[]
 for task,kind,role,eid in events:
  s=states.setdefault(task,dict(arrived=False,state='pending'))
  if (kind,role) not in [('arrive','robot'),('cancel','hospital'),('ack','hospital')]:log.append('rejected_role');continue
  if kind=='ack' and not s['arrived']:log.append('rejected_precondition');continue
  key=(task,eid)
  if key in seen:log.append('duplicate');continue
  seen.add(key)
  if kind=='arrive':s['arrived']=True
  elif kind=='cancel':s['state']='cancelled'
  elif s['state']!='cancelled':s['state']='completed'
 return dict(states=states,log=log)
cases=[('wrong_role_then_valid',[('A','arrive','robot','1'),('A','ack','robot','2'),('A','ack','hospital','2')],'completed'),('early_ack_then_redelivery',[('A','ack','hospital','2'),('A','arrive','robot','1'),('A','ack','hospital','2')],'completed'),('accepted_duplicate',[('A','arrive','robot','1'),('A','ack','hospital','2'),('A','ack','hospital','2')],'completed'),('cancel_then_ack',[('A','arrive','robot','1'),('A','cancel','hospital','3'),('A','ack','hospital','2')],'cancelled')]
rows=[]
for name,events,expected in cases:
 actual=run(events);assert actual['states']['A']['state']==expected
 rows.append(dict(name=name,events=events,expected=expected,actual=actual,previous=ns['run'](events)))
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(synthetic=True,independentReview=False,rows=rows),indent=2)+'\n');print('4 acceptance-order cases passed; previous rejected events consumed IDs')
