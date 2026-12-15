from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,re,csv
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');S=H/'source_b';I=S/'index'
Q=B/'records';C=Q/'companion26'
def r(f):return list(csv.DictReader(f.open(),delimiter='\t'))
def sha(b):return hashlib.sha256(b).hexdigest()
idx={o['eid']:o for o in r(I/'ENTRIES_TOME.tsv')}
p=H/'companion26';reg={}
for eid,src in [('E:FREX:F:companion-table','F.tex'),('E:FREX:F:companion-chain','F.tex'),('E:FREX:F.1','F_audit.tex'),('E:DER_FOLLOWUP:D:interval','D.tex')]:
 x=idx[eid];m=re.search(r':(\d+)-(\d+)$',x['statement_at']);ln=(p/src).read_text().splitlines();t=' '.join(' '.join(ln[int(m[1])-1:int(m[2])]).split())
 assert t[:len(x['text'])]==x['text']
 reg[eid]=dict(source=x['statement_at'],index_chars=len(x['text']),chars=len(t),normalized_sha256=sha(t.encode()),file_sha256=sha((p/src).read_bytes()),normalized_prefix_exact=True,full_record_match=len(t)==len(x['text']))
 if x['proof_at']:
  a,b=map(int,re.search(r':(\d+)-(\d+)$',x['proof_at']).groups());reg[eid].update(proof_at=x['proof_at'],lf_proof_sha256=sha(('\n'.join(ln[a-1:b])+'\n').encode()))
(C/'normalized_joins.json').write_text(json.dumps(reg,indent=2))
p=H/'vector23/comparison/exact_colimits_ordered_binary_spaces.pdf'
article=next((S/'our_papers/public/2611.01430v1').glob('*.tex'))
assert sha(p.read_bytes())=='8e4c13cc7c3d65c5cd412b406d867e59b14603a4dfd8f38691d7648b49da9ff6'
d=dict(source='https://hexagonmath.org/pdf/2611.01430v1',verified_pdf=sha(p.read_bytes()),source_tex=str(article.relative_to(S)),tex_sha256=sha(article.read_bytes()),sections=['Theorems 1.5 and 1.6 pp. 3–4','Sections 7–8 pp. 15–20','Proposition 8.1 p. 18','Corollary 8.2 p. 20'],draft_post='lines 2744–2761',archival_comparison='157-1 scans 140–141, 174–177, 190–192. The manuscripts concern filtered indices. Attribution for the later existence theorem belongs to the research text.')
(Q/'hulls26'/'source_match.json').write_text(json.dumps(d,indent=2,ensure_ascii=False))
for path in [C,Q/'hulls26',Q/'orders26']:
 v=json.loads(next(path.glob('*_RECEIPT.json')).read_text())
 s=(B/'TOME.aux').read_text()
 assert all(('\\newlabel{'+label+'}{{1.'+n+'}') in s for n,label in v['labels'].items())
 print(path.name,len(v['original_changes']))

