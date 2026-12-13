from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')



stage=H/'stage_hot30'
v=json.loads((stage/'build/BUILD_AUDIT.json').read_text())
assert v['build_success'] and v['typesetting_log_gate']
assert (B/'records/hot30/COMPARISON.md').exists()
assert sha(H/'hot30/checks.json')==sha(H/'roothot30.json')
assert sha(H/'hotblind30/hot_controls.out')==sha(H/'roothotblind30.out')
import subprocess,sys
assert sha(H/'hot30/hot_fibrations.tex')==sha(B/'records/independent_hot30/hot_fibrations.tex')
for p in ('TOME.tex','TOME_references.bib','chapters/spectral_tests.tex','chapters/hot_fibrations.tex','code/build_statement_status.py','TOME_WITH_HIS_TEXT.tex','HIS_PASSAGES.tsv','HIS_ALIGNMENTS.tsv','HIS_FRONT.tex','code/build_editions.py'):
 if p in ['TOME.tex','TOME_references.bib','chapters/spectral_tests.tex','chapters/hot_fibrations.tex','code/build_statement_status.py']:continue
 assert sha(B/p)==sha(stage/p),p
for p in (B/'chapters').glob('*.tex'):
 if p.name not in ['hot_fibrations.tex','spectral_tests.tex']:assert sha(p)==sha(stage/'chapters'/p.name),p
assert not (B/'records/hot30/HOT_RECEIPT.json').exists()
subprocess.run([sys.executable,'code/hot30.py','hot30','--admit'],check=True,cwd=B)
for p in ['TOME.tex','TOME_references.bib','chapters/spectral_tests.tex','chapters/hot_fibrations.tex','code/build_statement_status.py','READING_FLAGS.tsv']:
 assert sha(B/p)==sha(stage/p),p
for f in ['build_statement_status','sync_literature_metadata']:
 subprocess.run([sys.executable,'code/'+f+'.py'],check=True,cwd=B)
for f in (stage/'his').glob('*.tex'):assert sha(f)==sha(B/'his'/f.name),f
for d in ('TOME','TOME_WITH_HIS_TEXT'):
 for ext in ('pdf','log','aux','blg','bbl','toc','out'):
  p=stage/(d+'.'+ext)
  assert p.exists(),p
  shutil.copy2(p,B/p.name)
 assert sha(B/(d+'.pdf'))==v['final'][d]['pdf_sha256']
for p in (stage/'build').glob('*'):
 if p.is_file():shutil.copy2(p,B/'build'/p.name)
for p in (stage/'records').glob('HIS_ALIGNMENT_RECEIPT.json'):shutil.copy2(p,B/'records'/p.name)
subprocess.run([sys.executable,'code/relations_links.py'],check=True,cwd=B)
js(B/'records/hot30/BUILD_SOURCE_MATCH.json',dict(at=NOW,build=stage.name,edition_hashes_verified=True,chapters_and_sources_checked=True,edition_sources_identical=True))
print('checked full production inputs against delivered book')
