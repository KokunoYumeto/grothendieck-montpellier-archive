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

V=R.parent/'paths'
P=Path('/tmp/rigid_insp')
raw='https://raw.githubusercontent.com/KokunoYumeto/grothendieck-derivateurs/0a67baefdb41dc2778c50d6d171ed2c46dfc882b/raw/pro_returns/'
files=[('2_TOTAL_ASPHERICITY/TOTASPH/sections/G.tex','p17_G.tex','G.1 and G:components, in particular ll.19–32'),('6_PATHS/sections/A_definitions.tex','p17_A_definitions.tex','A.P1–2'),('6_PATHS/sections/A_colimits.tex','p17_A_colimits.tex','A.1–4, related claims kept separate'),('6_PATHS/sections/C.tex','p17_C.tex','C.1'),('6_PATHS/sections/E.tex','p17_E.tex','E.1,2,8'),('6_PATHS/sections/C_paths.tex','PATHS_C_paths.tex','C.P1–4; for C.P5 see separate work'),('1_CATHOT/CATHOT/sections/E_path.tex','E_path.tex','E.20–27')]
a=[dict(url=raw+x,sha256=sha(P/n),scope=sc) for x,n,sc in files]
for z in rows(R.parent/'independent_separation/compared_sources.tsv'):
 if 'B.tex' in z['url'] or 'INDLOCAL/sections' in z['url']:a.append(dict(url=z['url'],sha256=z['sha256'],scope='B.1' if 'B.tex' in z['url'] else 'C.1–4, especially the action and descent arguments'))
save(V/'PRIOR_FILES.tsv',a)
p=B/'LITERATURE.tsv';w=rows(p)
for z in w:
 if z['key'] in ('GrothendieckDerivateursVIIEdition','GrothendieckPaths'):
  z.update(access_tier='a',reading_record='records/independent_paths_scans/WITNESS.md; records/paths/COMPARISON.md; records/independent_paths_match/mapping.tsv',scope='Chapter VII, 2001 provisional edition p.42, second contraction, pp.78–80.' if z['key'].endswith('Edition') else 'Manuscript locators as printed. Direct image check is limited to the pages identified in the witness records.')
save(p,w)

doc=json.loads((H/'root_production_review/v17/sheet_index.json').read_text())
doc.update(reviewed_utc=NOW,by=WHO,sample_fr='Contrôle visuel : 50 pages de l’édition principale et 60 de l’édition commentée, dont les sections nouvelles ; vérification rapprochée des deux diagrammes de VII p. 63 aux pages physiques 278–279 de la seconde.',scope='Layout review on all ten sheets cs0–4 and rs0–4; larger rn278–279. Text and displays within margins; no missing diagram or clipping detected. The odd arrow directions reproduce the text of record with an adjacent explicit correction. No claim to a second full reading of the book.')
for x in rows(R.parent/'independent_paths_scans/TESTS.tsv'):
 assert sha(B/'his'/(x['id']+'.tex'))==x['projected_tex_sha256'],x
js(V/'PRODUCTION.json',doc)

