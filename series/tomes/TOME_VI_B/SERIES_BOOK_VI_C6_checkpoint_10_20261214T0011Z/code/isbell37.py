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











N=B/'records/telegram009'
data=json.loads((N/'ATTRIBUTION.json').read_text())
p=B/'chapters/total_action_criterion.tex';s=p.read_text()
t=B/'TOME.tex';o=t.read_text()
b=B/'TOME_references.bib';h=b.read_text()
m=B/'chapters/predimension.tex';y=m.read_text()
def change(s,a,z):
 if z in s:return s
 assert s.count(a)==1,a
 return s.replace(a,z)
for k,a in data['previous'].items():
 d=data['changes'][k][1]
 o=change(o,a[:-1]+' (proved, \\ref{'+k+'}',d[:-1]+' (proved, \\ref{'+k+'}')
s=change(s,r"""We give the argument for \(R\) and identify the finite relations
that produce an equalizer.""",r"""The coefficient form used here is also due to Isbell and Mitchell.
Their integral criterion and its reformulation by finite families
\cite[Theorem~3.1, pp.~294--295, and Proposition~3.3, p.~295]{IsbellMitchell1976Exact}
extend to nonzero commutative rings by their remark on
p.~296. We give the two explicit constructions of the equalizer
used below.""")
s=change(s,r"""To implement the affine criterion we give explicit integer cones
and a bound on their target ordinal.""",r"""Mitchell proposed this example to Isbell, who proved the
assertion and regarded it as joint work
\cite[Introduction, p.~633]{Isbell1974ExactI}
\cite[Abstract, p.~289]{IsbellMitchell1976Exact}.
For a source of \(m\) elements Isbell takes the ordered set of
sign words of length less than \(m\). Its \(2^m-1\) elements give
our target \([2^{n+1}-2]\) when \(m=n+1\).
His signed sum over subsets uses the parity of the number of
absent prefixes. After an omission the two corrections at a
defective prefix cancel. At a permitted gap there is one insertion
or there are three with relative signs \(+,+,-\). Thus every
omission gives the same lower cone
\cite[pp.~634--636, equation~\textup{(*)} on p.~635]{Isbell1974ExactI}.
Discarding the empty source leaves these identities in positive
cardinalities unchanged. We obtain the same target size by
polynomial interpolation.""")
y=change(y,r"""\cite[Theorem~1, p.~994]{IsbellMitchell1973Direct}""",r"""\cite[Theorem~1, p.~994]{IsbellMitchell1973Direct}
\cite[Theorem~3.1, p.~294, and Proposition~3.3, p.~295]{IsbellMitchell1976Exact}""")
if 'Isbell1974ExactI,' not in h:h+='\n'+(N/'direct.bib').read_text()+'\n'
txt={p:s,t:o,m:y,b:h}
if '--admit' in __import__('sys').argv:
 for f,w in txt.items():f.write_text(w)
 js(N/'TEXT.json',dict(at=NOW,who=WHO,files={f.name:sha(f) for f in txt},movement=False))
print({f.name:len(w) for f,w in txt.items()})

