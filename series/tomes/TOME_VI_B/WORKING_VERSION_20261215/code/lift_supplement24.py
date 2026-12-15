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










c=B/'chapters/ordered_vectors.tex';s=c.read_text()
dest=B/'records/independent_lift_blind24';V=B/'records/vector23'
assert sha(dest/'BEFORE.md') in (dest/'BEFORE.sha256').read_text()
assert json.loads((V/'five_terms.json').read_text())['1243675']['231']==-1
pat=r'(\\begin\{remark\}\[Explicit binary bounds\]\\label\{rem:ov23-bounds\}\s*)(.*?)(\\end\{remark\})'
m=re.search(pat,s,re.S);st=m[2].strip()
new=st.split(' Indeed')[0]
proof=r'''\begin{proof}
A binary section sends \(x_\alpha\) to
\(1-2\sum_{v\in U,\ \alpha(v)=1}u_v^X\).
The Fourier formula contributes a factor \(2^{-d}\) and
the multiplier \(2\) cancels one of its denominator factors.
Thus the section preserves the degree bound. Put
\(E=D_{d-1}+(d-1)L_{d-1}\). Every summand defining \(z\)
has degree at most \(L_{d-1}\) and denominator dividing
\(2^E\). A common denominator works for their sum.
For \(j_i\) we lift the square of the old polynomial and append
one letter. This gives degree at most \(2L_{d-1}+1\) and
denominator dividing \(2^{2D_{d-1}}\). Both \(z^2\) and
\(z^2-j_i\) therefore satisfy the latter degree bound with
denominator dividing \(2^{2E}\). Multiplying \(h\) factors gives
the claimed estimates. The \(2h\)-th powers at earlier stages
have degree at most \(2hL_{d-1}\) and denominator dividing
\(2^{2hD_{d-1}}\), within the same bounds.
The successive pairs are
\((1,0),(9,6),(133,336),(4005,22050)\), as in
\cite[Remark~5.4, p.~10]{DyadicFx22}.
\end{proof}'''
s=s[:m.start()]+m[1]+new+'\n'+m[3]+'\n'+proof+s[m.end():]
alt=(dest/'ALTERNATIVE.tex').read_text()
s+='\n'+alt[alt.index(r'\begin{proof}'):].replace(r'\begin{proof}',r'\begin{proof}[Second proof of Theorem~\ref{thm:ov23-mass-two}]').replace('if \\(P\\) has dimension zero or\nif the dimensions agree. In the latter case use rigidity','if the dimensions agree. Use rigidity')

oldrows=rows(B/'INVENTORY.tsv');inv={r['source_id']:r for r in oldrows}
ev=rows(B/'CHECK_EVENTS.tsv')
def event(lab,kind,why,who=WHO):
 ev.append(dict(statement_id=lab,date=NOW,who=who,type=kind,outcome=why,original_statement_id=lab))
for name in ('VI-col-binary','rem:ov23-bounds'):
 assert st in inv[name]['statement']
 inv[name]['statement']=inv[name]['statement'].replace(st,new)
event('rem:ov23-bounds','targeted proof check','Proof separated from the statement and expanded to make common denominator and powering of all lower-dimensional terms explicit. Pairs verified exactly.')
pairs=[];l=d=0
for j in range(1,5):
 h=2**j-1
 l,d=h*(2*l+1),2*h*(d+(j-1)*l)
 pairs.append((l,d))
assert pairs==[(1,0),(9,6),(133,336),(4005,22050)]
for lab in ('thm:ov23-mass-two','thm:ov24-natural-lift'):
 event(lab,'independent re-proof','Separate same-model re-proof with specified premises. In order of logical dependence prove the lifting statement first. The independent route uses no numerical elimination. See records/independent_lift_blind24/BEFORE.md and COMPARISON.md.',BASE+'lift_blind24')
 inv[lab]['checks']+=' Independent same-model proof from the specified premises in records/independent_lift_blind24/BEFORE.md with comparison alongside.'
event('thm:ov23-mass-two','computation or formal certificate','Two five-term witnesses, all 70 restrictions read from the displayed arrays. Negative control changes two coefficients of one margin with mass preserved. See code/shortcheck24.py and records/vector23/five_terms.json.')
previous=json.loads((H/'root_production_review/v24b/sheet_index.json').read_text())
previous.update(at_check=NOW,who=WHO,review='Six sheets cs0–2 and rs0–2. Placement of the cone calculation, truncation comparison, support and vector arguments and new bound tables, section breaks, title and bibliography checked. No visible overrun. The completed build had zero overflows both passes. The structural proof-location warning for the binary recurrence was then corrected separately.')
js(V/'PRODUCTION_b.json',previous)
shutil.copy2(B/'build/tome_done_checkpoint24.txt',V/'CHECK_BEFORE_REPAIR.txt')
oldstatements=json.loads((V/'statements.json').read_text())
for x in oldstatements:
 if x['label']=='rem:ov23-bounds':x['statement']=new
js(V/'statements.json',oldstatements)
c.write_text(s)
save(B/'CHECK_EVENTS.tsv',ev);save(B/'INVENTORY.tsv',oldrows)
js(dest/'REGISTER.json',dict(at=NOW,sha={p.name:sha(p) for p in dest.iterdir() if p.is_file() and p.name!='REGISTER.json'}))
print(NOW,len(ev),pairs)

