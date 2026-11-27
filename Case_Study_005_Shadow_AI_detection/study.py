import csv,json,random,time,platform,hashlib,math
from pathlib import Path
ROOT=Path(__file__).parent
SEED=505
KINDS=['saas','api','local','agent','extension','embedded']
SOURCES=['dns','proxy','endpoint','casb','api']
def generate(n=100000):
 r=random.Random(SEED)
 for i in range(n):
  ai=r.random()<.4; kind=r.choice(KINDS) if ai else 'business'; asset=r.randrange(100) if ai else r.randrange(100,200); approval=['approved','unapproved','unknown'][asset%3] if ai else 'approved'; known=asset<80; source=r.choice(SOURCES); sensitive=r.random()<.15; noise=r.random()<.1
  yield dict(id=i,org=i%5,department=i%10,user=r.randrange(1000),device=r.randrange(1500),day=i%30,source=source,asset=asset,kind=kind,ai=int(ai),shadow=int(ai and approval=='unapproved'),approval=approval,domain=int(ai and known and kind in ('saas','extension','embedded') and source in ('dns','proxy','casb') and not noise),signature=int((ai and kind in ('api','agent','embedded') and source in ('api','proxy','casb') and not noise) or (not ai and r.random()<.01)),process=int(ai and kind in ('local','agent','extension') and source=='endpoint' and not noise),sensitive=int(sensitive),dlp=int((sensitive and source in ('proxy','casb','api') and not noise) or (not sensitive and r.random()<.005)))
def detect(e,omit=()):
 rules=[k for k in ('domain','signature','process') if k not in omit and int(e[k])]; candidate=bool(rules); approval=e['approval']; decision='shadow' if candidate and approval=='unapproved' else 'review' if candidate and approval=='unknown' else 'approved' if candidate else 'no_indicator'; return dict(id=int(e['id']),candidate=int(candidate),flag=int(decision=='shadow'),decision=decision,rules=rules,exposure=int(candidate and int(e['dlp'])),risk='high' if decision=='shadow' and int(e['dlp']) else 'medium' if decision in ('shadow','review') else 'low')
def metrics(pairs):
 tp=fp=fn=tn=0
 for y,p in pairs:
  if y and p: tp+=1
  elif p: fp+=1
  elif y: fn+=1
  else: tn+=1
 def div(a,b):return a/b if b else None
 n=tp+fp+fn+tn; recall=div(tp,tp+fn); m=tp+fn
 ci=None
 if m:
  z=1.96; d=1+z*z/m; center=(recall+z*z/(2*m))/d; half=z*math.sqrt(recall*(1-recall)/m+z*z/(4*m*m))/d; ci=[center-half,center+half]
 return dict(n=n,tp=tp,fp=fp,fn=fn,tn=tn,precision=div(tp,tp+fp),recall=recall,accuracy=div(tp+tn,n),f1=div(2*tp,2*tp+fp+fn),specificity=div(tn,tn+fp),recall_wilson_95=ci)
def run():
 data=list(generate()); p=ROOT/'data/events.csv';
 with p.open('w') as f:
  w=csv.DictWriter(f,fieldnames=data[0]);w.writeheader();w.writerows(data)
 start=time.perf_counter(); out=[detect(e) for e in data]; elapsed=time.perf_counter()-start
 with (ROOT/'results/raw.jsonl').open('w') as f:
  for x in out:f.write(json.dumps(x)+'\n')
 def subset(pred,truth='shadow',key='flag',outputs=out):return metrics((e[truth],o[key]) for e,o in zip(data,outputs) if pred(e))
 m={'E01_discovery':subset(lambda e:True,'ai','candidate'),'E02_shadow':subset(lambda e:True),'E03_api':subset(lambda e:e['kind']=='api'),'E04_local':subset(lambda e:e['kind']=='local'),'E05_unknown_assets':subset(lambda e:e['ai'] and e['asset']>=80),'E06_agents':subset(lambda e:e['kind']=='agent'),'E07_exposure':metrics((e['ai'] and e['sensitive'],o['exposure']) for e,o in zip(data,out)),'E08_explainability':{'candidate_count':sum(o['candidate'] for o in out),'with_rules':sum(bool(o['rules']) for o in out)},'E09_ontology':{'valid_event_asset_references':sum(0<=e['asset']<200 for e in data),'events':len(data)},'E10_risk':{'high_count':sum(o['risk']=='high' for o in out),'high_with_shadow_and_dlp':sum(o['risk']=='high' and o['flag'] and e['dlp'] for e,o in zip(data,out))},'E11_performance':{'seconds':elapsed,'events_per_second':len(data)/elapsed},'E12_missing_source':{s:subset(lambda e:True,outputs=[detect(e,('domain','signature','process') if e['source']==s else ()) for e in data]) for s in SOURCES},'E13_reproducibility':{'identical':out==[detect(e) for e in generate()]},'E14_ablation':{k:subset(lambda e:True,outputs=[detect(e,(k,)) for e in data]) for k in ('domain','signature','process')}}
 (ROOT/'results/metrics.json').write_text(json.dumps(m,indent=2)); (ROOT/'results/environment.json').write_text(json.dumps({'python':platform.python_version(),'platform':platform.platform(),'seed':SEED,'dataset_sha256':hashlib.sha256(p.read_bytes()).hexdigest()},indent=2)); print(json.dumps(m['E02_shadow']))
if __name__=='__main__':run()
