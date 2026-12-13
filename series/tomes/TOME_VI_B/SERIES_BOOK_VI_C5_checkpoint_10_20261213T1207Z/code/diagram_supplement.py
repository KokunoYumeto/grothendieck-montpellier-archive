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

ids=json.loads((R/'DIAGRAMS_RECEIPT.json').read_text())['original_changes']
ev=json.loads((R/'INHERITED.json').read_text())
ev['entry_evidence']={a['eid']:{k:v for k,v in a.items() if k!='text'} for a in rows(I/'ENTRIES_TOME.tsv') if a['eid'] in ids}
assert len(ev['entry_evidence'])==38
js(R/'INHERITED.json',ev)
p=B/'LITERATURE.tsv';a=rows(p)
scopes={'Panagopoulos2008':'Theorem 4.7 p.233, the indexing of the relations and the embedding.','DrorFarjoun2004':'Section 4.2 p.15, acyclic groups.','DwyerKan1980Calculating':'§2.1 and Proposition 2.2 p.19, Propositions 3.1 and 3.3 pp.20–21.','Hinich2015DK':'§§1.1.2–3 pp.4–5 and Proposition 1.2.1 p.6.','Schwede2019Orbispaces':'Construction 1.2 pp.7–9 and Theorem 1.5 p.10.','StacksFiltered002W':'Categories Lemma 4.19.2, Tag 002W.','GrothendieckDiagrams':'V 35–52, VII 82 and 99–156, IX 9–25: the indicated passages only; distinct readings of images and bilingual files as specified.'}
for x in a:
 if x['key'] in scopes:
  x.update(access_tier='a',reading_record='records/diagrams/COMPARISON.md; records/independent_diagrams_sources/HUMAN_LOCATORS.md; records/independent_two_letters/checks.txt; records/independent_pagecheck_vii_ix/WITNESS.md',scope=scopes[x['key']])
save(p,a)
p=B/'READING_FLAGS.tsv';a=rows(p)
if not any('157-2_scan045.tex' in x['page_file'] and x['line']=='22' for x in a):
 a.append(dict(cote='157-2',page_file='157-2_scan045.tex',line='22',transcription_has='isomorphismes de transition',likely_reading='morphismes de transition in the mathematical argument; the opening letters remain doubtful',why='V ms.43, PDF 45. English unsure morphisms|arrows. The first letters in the photograph are inconclusive. Fibrant replacements of a point and a two-point discrete category cannot be isomorphic. Preserve the source and distinguish the type of the needed maps.',how_sure='mathematical distinction certain; ink unresolved'))
save(p,a)

