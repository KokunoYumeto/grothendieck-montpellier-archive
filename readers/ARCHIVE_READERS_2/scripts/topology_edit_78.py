import json
from pathlib import Path
from topology_edit import D,addlines
p=D/'topology_overrides.json';d=json.loads(p.read_text())
changes={
 '142_scan036:25':[(r'2\textsuperscript{nd}','second')],
 '142_scan114:4':[('set of flags','set of frames')],
 '142_scan114:11':[('orientation of the flag','orientation of the frame')],
 '142_scan115:31':[(r'\unsure{flag}',r'\unsure{frame}')],
}
for key,pairs in changes.items():
 pg,n=key.split(':');line=(Path('/workspace/scratch/11746215f628/final_work/english_new/142')/(pg+'.tex')).read_text().splitlines()[int(n)-1]
 for a,b in pairs:assert a in line,(key,a);line=line.replace(a,b)
 d[key]=line
p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
