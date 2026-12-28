import sys,json,pathlib
base=pathlib.Path(sys.argv[1]).resolve()/'experiments'
sys.path.insert(0,str(base))
from sba_reference import evaluate_sba
doc=json.loads((base/'scenarios/routing_core.json').read_text())
out=pathlib.Path(__file__).parent/'api'
items={}
for sc in doc['scenarios']:
 for n in range(2,5):
  report=sc['report']
  members=doc['jurisdictions'][:n]
  dest,trace=evaluate_sba(report['policy_metadata'],report['reporter_org'],members)
  if n==4:assert dest==sorted(sc['expected_recipients'])
  key=sc['id']+'-'+str(n)
  items[key]=dict(scenario=sc['id'],channel=members,report=report,authorized_recipients=dest,policy_trace=trace)
  (out/(key+'.json')).write_text(json.dumps(items[key],indent=2))
assert len(items)==33
(out/'index.json').write_text(json.dumps(items,indent=2))
(out.parent/'offline.js').write_text('const fixtures='+json.dumps(items)+';')
