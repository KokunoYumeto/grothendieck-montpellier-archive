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

V=B/'records/acts27';F=B/'records/independent_acts27';G=B/'records/independent_actsblind27'
rec=json.loads((V/'ACTS_RECEIPT.json').read_text());ex=rec['original_changes']
assert sha(F/'acts.tex')==sha(B/'chapters/ordinal_acts.tex')
head='Monotone maps, small weights and the converse in Chapter XII'
review=(V/'COMPARISON.md').read_text().split('\n',1)[1].strip()
add('TOME_PLAN',head,review.split('\n\n')[0])
add('REFEREE',head,re.sub(r'^## ',r'### ',review,flags=re.M))
add('DECISIVE_STEPS',head,re.sub(r'^#','##',(F/'DECISIVE_STEPS.md').read_text()+'\n\n'+(G/'DECISIVE_STEPS.md').read_text(),flags=re.M))
add('NOTATION',head,(F/'NOTATION.md').read_text().split('\n',1)[1].strip()+'\n\n| Number | Label | Index entries |\n|---|---|---|\n'+'\n'.join('| 1.'+j+' | '+l+' | '+', '.join(k for k,z in ex.items() if z['label']==l)+' |' for j,l in rec['labels'].items()))
add('OPEN_DECISIONS',head,review.split('## Previous checks and scope of reproof')[1].split('## Further reading')[0].strip()+'\n\nThe manuscript and edition give different formulas for the pushout. The square of the switch generates the normal subgroup and the quotient keeps the image of the original switch. The book gives tests in cyclic groups and in the symmetric group on four letters. The three uncertain readings remain unchanged and are individually recorded in READING_FLAGS.tsv. The additional reader passage uses scan 147, line 4, which aligns in both languages.')
print('Proof and notation records reconciled.')
if not (H/'root_production_review/v27d/sheet_index.json').is_file():quit()
v=json.loads((H/'root_production_review/v27d/sheet_index.json').read_text())
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 a=(B/(stem+'.aux')).read_text()
 for n,l in rec['labels'].items():assert r'\newlabel{'+l+'}{{1.'+n+'}' in a,l
 assert r'\newlabel{sec:act27}{{1.36}' in a
 for n,l in json.loads((B/'records/endpoint27/ENDPOINT_RECEIPT.json').read_text())['labels'].items():assert r'\newlabel{'+l+'}{{4.'+n+'}' in a,l
 assert sha(B/(stem+'.pdf'))==v['after'][stem]['pdf_sha256']
v.update(at_check=datetime.now(timezone.utc).isoformat(),who=WHO,review='Reviewed the first rendered editions and the final sheets. The earlier short final page of the second gluing proof was corrected by printing the exact composite more briefly. The group and endpoint tables and the bilingual passage were checked visually. The previous renders are recorded separately. All printed status numbers, marks and target sets checked against the current build.',final_source_sha256={k:sha(B/k) for k in ['chapters/ordinal_acts.tex','chapters/strict_endpoints.tex','HIS_PASSAGES.tsv','READING_FLAGS.tsv','TOME.tex','TOME_references.bib']})
js(V/'PRODUCTION.json',v)
js(B/'records/endpoint27/FINAL_AFTER_ACTS.json',v)
print({k:[r['length'],r['count']] for k,r in v['reviewed'].items()})

