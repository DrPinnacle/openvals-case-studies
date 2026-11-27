import csv,json
from pathlib import Path
p=Path(__file__).parent
with (p/'data/events.csv').open() as f: rows=list(csv.DictReader(f))
with (p/'results/raw.jsonl').open() as f: out=[json.loads(x) for x in f]
assert len(rows)==len(out)==100000
counts=[0]*4
for e,o in zip(rows,out):
 assert int(e['id'])==o['id']; y=int(e['shadow']); z=o['flag']; counts[(1-y)*2+(1-z)]+=1
m=json.loads((p/'results/metrics.json').read_text())['E02_shadow']; assert counts==[m[k] for k in ('tp','fn','fp','tn')]; print('Verified raw alignment and shadow confusion matrix:',counts)
