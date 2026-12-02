from pathlib import Path
import json,csv
O=Path(__file__).resolve().parents[1];R=O.parent/'archive_work';BASE=O.parent/'translation_other_142_snapshot'
def load(name,default):
 p=O/'reports'/name
 return json.loads(p.read_text()) if p.exists() else default
def save(name,d):
 (O/'reports'/name).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def current(page,n):
 ov=load('topology_other_overrides.json',{})
 return ov.get(f'{page}:{n}',(BASE/(page+'.tex')).read_text().splitlines()[n-1])
def setline(page,n,new,rule=None):
 assert '\n' not in new
 ov=load('topology_other_overrides.json',{});key=f'{page}:{n}';old=current(page,n)
 if old==new:return
 ov[key]=new;save('topology_other_overrides.json',ov)
 if rule:
  d=load('topology_other_term_changes.json',{});row=d.setdefault(key,dict(page=page,line=n,French=(R/'french/142'/(page+'.tex')).read_text().splitlines()[n-1],before=old,after=new,rule=rule));row['after']=new;save('topology_other_term_changes.json',d)
def replace(page,n,a,b,rule=None):
 old=current(page,n);assert a in old,(page,n,a,old);setline(page,n,old.replace(a,b),rule)
def reviewed(*pages):
 d=load('topology_other_reviewed.json',{})
 for p in pages:d[p]='Current French and draft English read in full; earlier French/hunk English inspected when present.'
 save('topology_other_reviewed.json',d)
def suspect(page,n,why,reading='?',origin='undetermined: transcription or original slip',confidence='medium'):
 d=load('topology_other_suspects.json',{});d[f'{page}:{n}']=[page,n,(R/'french/142'/(page+'.tex')).read_text().splitlines()[n-1],why,reading,origin,confidence];save('topology_other_suspects.json',d)
def note(page,n,reason):
 d=load('topology_other_notes.json',{});d[f'{page}:{n}']=[page,n,reason];save('topology_other_notes.json',d)
