"""Expose exact proof/check labels from the unmodified finish check's rules."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,hashlib
r=Path(__file__).resolve().parents[1]
def expand(p,depth=0):
 if depth>10 or not p.is_file():return ''
 t=p.read_text();rx=re.compile(r'\\(?:input|include|subfile)\{([^}]+)\}')
 def sub(m):
  name=m[1].strip();q=r/name
  if not q.suffix:q=q.with_suffix('.tex')
  return m[0] if name.startswith('his/') or not q.is_file() else expand(q,depth+1)
 return rx.sub(sub,t)
text=expand(r/'TOME.tex');labels=set(re.findall(r'\\label\{([^}]+)\}',text))
inv=list(csv.DictReader((r/'INVENTORY.tsv').open(),delimiter='\t'));events=list(csv.DictReader((r/'CHECK_EVENTS.tsv').open(),delimiter='\t'))
key=(r.parent/'source/KEY.txt').read_text().strip();proof_labels={x[:-6] for x in labels if x.endswith(':proof')}
thm=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|claim|counterexample)\*?\}')
missing_proofs=[];missing_checks=[]
for x in inv:
 lab=x['printed_label']
 if 'ours' not in x['credited_to'].lower() or not x['status'].lower().startswith('proved') or lab not in labels:continue
 m=re.search(r'\\label\{'+re.escape(lab)+r'\}',text);after=text[m.end():];nxt=thm.search(after);seg=after[:nxt.start()] if nxt else after
 if '\\begin{proof' not in seg and lab not in proof_labels:
  sources=[]
  for p in (r/'chapters').glob('*.tex'):
   s=p.read_text();needle='\\label{'+lab+'}'
   if needle in s:
    ln=s[:s.index(needle)].count('\n')+1;sources.append({'file':str(p.relative_to(r)),'line':ln})
  missing_proofs.append({'row_id':x['row_id'],'label':lab,'locations':sources})
 own=[e for e in events if e['statement_id'] in [lab,x['row_id']] and (key in e['who'] or 'this run' in e['who'].lower())]
 if not own:missing_checks.append({'row_id':x['row_id'],'label':lab})
out={'at_utc':datetime.now(timezone.utc).isoformat(),'source_checker_sha256':hashlib.sha256((r.parent/'source/tools/tome_done.py').read_bytes()).hexdigest(),'inv_sha256':hashlib.sha256((r/'INVENTORY.tsv').read_bytes()).hexdigest(),'event_sha256':hashlib.sha256((r/'CHECK_EVENTS.tsv').read_bytes()).hexdigest(),'missing_proof_occurrences':missing_proofs,'missing_check_occurrences':missing_checks,'missing_check_unique_labels':sorted({x['label'] for x in missing_checks}),'note':'Diagnostic mirrors only the relevant unchanged checker rules; it does not itself verify proofs or supply event evidence. The first run with . as source root also emitted8 path errors; correct argument is ../source from the deliverable directory.'}
p=r/'records/CH03_POST_APPLICATION_FINISH_DIAGNOSTIC.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'proofs':missing_proofs,'check_occurrences':len(missing_checks),'unique_check_labels':len(out['missing_check_unique_labels'])},indent=2))
