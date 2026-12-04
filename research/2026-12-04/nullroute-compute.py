from pathlib import Path
import json
rows=[]
for model in ['revocation_causes_denial','gateway_policy_causes_denial']:
 for revoke in [False,True]:
  rows.append(dict(model=model,revoke=revoke,gatewayPolicy=True,deny=revoke if model=='revocation_causes_denial' else True))
assert rows[1]['deny']==rows[3]['deny'] and rows[0]['deny']!=rows[2]['deny']
assert rows==json.loads((Path(__file__).parent/'nullroute-causal.json').read_text())['rows']
print('Same observed denial, different no-revocation counterfactual; synthetic only.')
