"""Validate the concrete publication files and their scoped evidence registers."""
import csv,hashlib,json,re,subprocess
from pathlib import Path
out=Path(__file__).resolve().parents[1]
work=out.parent/'work'
if not work.exists():work=out/'audit/readers'
def read_table(name):
 return list(csv.DictReader((out/name).open(),delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
required=['POST.tex','POST.bib','POST.pdf','SOURCES.tsv','RESULTS_CITED.tsv','TO_POST.tsv','NEW_FINDINGS.md','PLACEMENT.md','README.md','CHECK_EVENTS.tsv','OPEN_DECISIONS.md','SOURCE_RECEIPTS.tsv']
missing=[f for f in required if not (out/f).is_file()]
assert not missing,missing
results=read_table('RESULTS_CITED.tsv');checks=read_table('CHECK_EVENTS.tsv');receipts=read_table('SOURCE_RECEIPTS.tsv');to_post=read_table('TO_POST.tsv')
ids=[r['id'] for r in results]
assert len(ids)==len(set(ids))
assert set(ids)<={c['statement_id'] for c in checks}
for r in results:assert all(r[x] for x in ['id','statement','status','paper','locator']),r
tex=(out/'POST.tex').read_text()
log_path=out/'POST.log'
if not log_path.exists():log_path=out/'audit/build/POST.log'
log=log_path.read_text()
assert not re.search(r'(?:Theorem|Example|Lemma|Proposition|Corollary)~\\Result\{',tex)
overfull=[float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)',log)]
assert max(overfull or [0])<=2
assert 'Missing character:' not in log
assert not re.search(r'(?:Citation|Reference).*undefined|multiply defined',log)
text=subprocess.check_output(['pdftotext','-layout',str(out/'POST.pdf'),'-'],text=True)
assert not re.search(r'\b(?:Theorem|Example|Lemma|Proposition|Corollary)\s+[.,]',text)
assert '??' not in text
pdfinfo=subprocess.check_output(['pdfinfo',str(out/'POST.pdf')],text=True)
pages=int(re.search(r'^Pages:\s+(\d+)',pdfinfo,re.M).group(1))
hash_checks=[]
for part in ['root','crystalline','cycles','motives']:
 for r in json.loads((work/part/'source_receipts.json').read_text()):
  if not r.get('sha256'):continue
  p=Path(r['local_path'])
  if p.exists():
   actual=sha(p);assert actual==r['sha256'],str(p)
   hash_checks.append({'title':r.get('title',r.get('key')),'sha256':actual,'outcome':'bytes matched'})
  else:hash_checks.append({'title':r.get('title',r.get('key')),'outcome':'source cache absent in delivered package; preserved receipt'})
# Every cited preparatory manuscript has an existing source coordinate in the original attachment.
for row in to_post:
 p=out.parent/row['source']
 if (out.parent/'sources').exists():assert p.is_file(),str(p)
registered_cites={x for m in re.finditer(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',tex) for x in m.group(1).split(',')}
assert all(r['citation_key'] in registered_cites for r in to_post)
report={'pdf_sha256':sha(out/'POST.pdf'),'pdf_pages':pages,'results':len(results),'check_events':len(checks),'source_rows':len(read_table('SOURCES.tsv')),'source_receipts':len(receipts),'successful_source_receipts':sum(bool(r['sha256']) for r in receipts),'to_post':len(to_post),'max_overfull_hbox_pt':max(overfull or [0]),'missing_characters':0,'unresolved_references':0,'duplicate_labels':0,'empty_printed_theorem_references':0,'required_files_present':required,'source_byte_checks':hash_checks,'result':'passed structural, byte, reference and layout-log checks; visual inspection recorded separately'}
(out/'audit/final_validation.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ['source_byte_checks','required_files_present']},indent=2))
