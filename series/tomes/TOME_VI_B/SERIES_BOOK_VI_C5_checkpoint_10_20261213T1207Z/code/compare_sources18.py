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



V=R.parent/'ordinal_extension';S=H/'source_b'
search={}
def related(t):
 return bool(re.search(r'local smallness|proper class|categor(?:y|ies) of paths|path categor(?:y|ies)|category of zigzags|hammock localization|interval generators|localisateurs fondamentaux|fundamental localizers|small fibrant replacement|cofinal sequence of types|total asphericity|presheaf localizers',t,re.I))
for p in [S/'field/HEXAGON.tsv',S/'ours/PAPERS.tsv',S/'our_papers/NEAREST.tsv',S/'our_papers/OUR_PAPERS.tsv',S/'our_papers/OUR_OTHER_WORK.tsv']:
 a=rows(p);search[str(p.relative_to(S))]=dict(n=len(a),digest=sha(p),relevant=[dict(row=i+2,key=r.get('id',r.get('key',r.get('our paper',''))),title=r.get('title','')[:165]) for i,r in enumerate(a) if related(str(r))])
search['library_hits']={}
for p in sorted((S/'library').rglob('*.txt')):
 t=p.read_text(errors='replace')
 hits=[i for i,line in enumerate(t.splitlines(),1) if related(line)]
 if hits:search['library_hits'][str(p.relative_to(S))]=dict(lines=hits[:24],count=len(hits),digest=sha(p))
search['at']=NOW
js(V/'RELATED_CORPUS.json',search)
for name,entries in [('b1_hom_verify',['intrinsic-utc.txt','intrinsic.tex','intrinsic.sha256']),('b1_wvp',['BIB_ADDITIONS.bib','relative.tex','mapping.tex','one_map.tex','wvp_scope.tex','graph.tex','SHA256SUMS']),('b1_nullity',['sources.tsv','simple_fibres.tex','status.md','persistent.tex','b1_nullity.tex','check.sh'])]:
 dest=R.parent/('independent_'+name);dest.mkdir(exist_ok=True)
 for entry in entries:
  p=H/name/entry
  if p.is_file():shutil.copy2(p,dest/entry)
papers=[Path('/tmp/rigid_insp/BCMR.pdf'),Path('/tmp/rigid_insp/157-2.pdf'),S/'library/Hovey1999/Hovey1999.txt']
for n in [360,361,362,363,370,373]:
 papers.extend(S/d/'157-2'/f'157-2_scan{n}.tex' for d in ('his_french','his_english') if (S/d/'157-2'/f'157-2_scan{n}.tex').exists())
js(V/'PRIMARY_DIGESTS.json',{str(p):dict(size=p.stat().st_size,sha256=sha(p)) for p in papers})
print(len(search['library_hits']),[k for k in search['library_hits'] if re.search(r'Cisinski|Hovey|Beke|Chachol|Dwyer|Ara',k)][:14])

