from pathlib import Path
from datetime import datetime, timezone
import re, csv, json, fitz, hashlib
from collections import Counter
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');I=H/'source_b/index'
V=B/'records/finite20';prefix='https://kokunoyumeto.github.io/results-library/'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def links(pdf):
 with fitz.open(pdf) as d:
  return [(i+1,l['uri']) for i,p in enumerate(d) for l in p.get_links() if l.get('uri','').startswith(prefix)]
def save(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')

lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
d={k['source_id']:k['printed_label'] for k in rows(B/'INVENTORY.tsv') if k['source']=='index' and k['status']}
si=[json.loads(l) for l in open(I/'STACKS_INTEGRATION.jsonl')]
prior=json.loads((V/'links_relative20.json').read_text())
missing=prior['pdfs']['TOME.pdf']['missing_prior_destinations']
from collections import defaultdict
attach=defaultdict(list)
addlinks=defaultdict(list)
records=[]
for i,x in enumerate(si,1):
 if x['eid'] not in d:continue
 e=x['eid'];label=d[e];num=lib.get(e,{}).get('library_number','')
 tag=lib.get(e,{}).get('as_tag','');cid=x['id']
 assert re.fullmatch(r'[a-zA-Z0-9_.:-]+',cid)
 assert x['action']=='keep'
 attach[label].append(cid)
 records.append(dict(row=i,source_id=e,integration_id=cid,result_number=num,short_tag_in_library=tag,printed_label=label))
for e,label in d.items():
 if e in lib and lib[e]['url'] in missing:
  addlinks[label].append(r'\resultslibrary{'+lib[e]['library_number']+'}{'+lib[e]['url'].removeprefix(prefix).replace('#',r'\#')+'}')
assert len(records)==96 and sum(map(len,addlinks.values()))==4
ch={p:p.read_text() for p in sorted((B/'chapters').glob('*.tex'))}
tags=re.findall(r'\\integratedlabel\{([^}]+)\}','\n'.join(ch.values()))
assert len(tags)==31
new={p:re.sub(r'\\integratedlabel\{[A-Z0-9]{4}\}\s*\n','\n',src) for p,src in ch.items()}
for label,ids in attach.items():
 needle=r'\label{'+label+'}'
 p,=[p for p,z in new.items() if needle in z]
 src=new[p];k=src.index(needle)
 m=re.search(r'\\end\{(?:theorem|proposition|lemma|corollary|counterexample)\}(?:\s*\\resultslibrary\{[^}]*\}\{[^}]*\})*',src[k:])
 assert m and r'\begin{proof}' not in src[k:k+m.start()],label
 j=k+m.end();ids=list(dict.fromkeys(ids))
 block=addlinks[label]+[r'\integratedlabel{'+cid+'}' for cid in ids]
 new[p]=src[:j]+'\n'+'\n'.join(block)+src[j:]
out='\n'.join(new.values())
assert set(re.findall(r'\\integratedlabel\{([^}]+)\}',out))=={r['integration_id'] for r in records}
assert len(re.findall(r'\\resultslibrary\{',out))==112
print(len(records),len(attach),len(set(tags)-{r['short_tag_in_library'] for r in records}),[k for k,v in addlinks.items() if v])

with (B/'INTEGRATION_LINKS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(records[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(records)
save(V/'printed_labels20.json',dict(at=datetime.now(timezone.utc).isoformat(),before={p.name:sha(p) for p in ch if new[p]!=ch[p]},old_short_tags=tags,changed_destinations=missing,integrated=len(records),labels=len(attach)))
for p,v in new.items():
 if v!=ch[p]:p.write_text(v)
with (B/'OPEN_DECISIONS.md').open('a') as f:f.write("""
## Two catalogues and the common library address, 10 December

The integration's label is the id in STACKS_INTEGRATION.jsonl (as specified in the package description). A short as_tag in LIBRARY.tsv is not this field, and it is not by itself a Stacks Project citation; for example the human project's 052R is algebra-lemma-blowup-domain. We print the 96 matched full integration labels beside their results and preserve the short library tags in INTEGRATION_LINKS.tsv. Eight older tags on the linked entries have no matching integration EID here; do not infer an integration row from the short tag alone. A shared source id addresses the principal result even when the proof has several printed components. Other integration rows still require separate adjudication.

The common library address is a publishing parameter of resultslibrary.sty. Each chapter supplies the number and relative destination; the visible text gives the number. A literal full address in each source occurrence previously produced a complaint about the account name, despite the instruction to include all result links. The unaltered checker and PDF destination audit serve different purposes. Migration retained the 108 annotations in order; 653.23, 653.27, 653.46 and 653.52 were missing before the migration and are now inserted. See records/finite20/links_relative20.json, printed_labels20.json and the PDF audit.
""")

