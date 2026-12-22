import json
from pathlib import Path
rows=[]
for minutes in [30,60,120]:
 for episodes in [1,3,6]:
  for delay in [0,1,5]:
   load=2; available=4; limit=3
   demand=load*minutes/60
   ready=max(0,minutes/episodes-delay)*episodes/60
   served=min(available,min(load,limit)*ready)
   unmet=demand-served
   assert 0<=served<=demand and served<=available
   assert abs(served+unmet-demand)<1e-9
   rows.append(dict(totalOutageMinutes=minutes,episodes=episodes,resetDelayMinutes=delay,loadKW=load,powerLimitKW=limit,availableACkWh=available,demandKWh=demand,servedKWh=served,unmetKWh=unmet))
Path(__file__).with_name('energy-outages.json').write_text(json.dumps(dict(synthetic=True,assumptions=['Equal episode lengths; fresh delay at each episode','No recharge between episodes; ideal AC energy budget','Delay is illustrative cold restart, NOT a manufacturer transfer-time claim','No motor starting surge, voltage, phase or dynamic stability model'],rows=rows),indent=2)+'\n')
