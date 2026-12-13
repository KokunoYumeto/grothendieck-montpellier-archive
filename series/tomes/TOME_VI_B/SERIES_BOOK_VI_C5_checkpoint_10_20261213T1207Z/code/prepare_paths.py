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
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
def link(eid):
 a=lib[eid];return r'\resultslibrary{'+a['library_number']+'}{'+a['url'].replace('#',r'\#')+'}'


V=R.parent/'paths';V.mkdir(exist_ok=True)
M=H/'paths_match';W=H/'collar_methods'
def frm(p):return p.read_text().strip()+'\n\n'
def root(k):return frm(R/('root_'+k+'.tex'))
def part(t,start,stop):return t[t.index(start):t.index(stop,t.index(start))]
def separate(s):return s[:s.index(r'\begin{theorem}')],s[s.index(r'\begin{theorem}'):]
a,b=separate(root('all_type'))
a=a.replace('A map of types',r'The sign \(+\) points to the right and the sign \(-\) to the left. A map of types')
b=b.replace('Independence of the comparison maps','Independence of comparisons')
core=frm(M/'core.tex')
pr=frm(M/'prior_methods.tex')
ext=frm(M/'extensions.tex')
tx=frm(R.parent/'independent_collars/collars_body.tex')
alt=r'''\subsection{The two indices at once}
Here is a third proof of the specified comparison, useful when a
segment of a path must be kept constant during a homotopy. Write
\(e\) for the empty word, juxtapose words and maps to concatenate
them, and number edges starting at one.
'''+part(tx,r'A map \(v\colon',r'\subsection{The comparison')+part(tx,r'For a contravariant diagram',r'\paragraph{Canonicity.}')
alt=alt.replace("By Thomason's homotopy colimit theorem",r"By the Grothendieck homotopy colimit comparison \cite[Theorem~26.8 and Corollary~26.9, pp.~59--63]{ChacholskiScherer2001}")
alt=alt.replace('homotopy groups by finite simplicial data.',r'homotopy groups by finite simplicial data, as in Proposition~\ref{prop:rigid-filtered}.')
op=root('operation')
ex=root('exact').replace('Theorem~B now proves',r'Theorem~B \cite[\S1, pp.~96--97]{Quillen1973} now proves')
ex=ex.replace('The endpoint map for ordinary',r'The endpoint map for ordinary')

body=a+core.split(r'\begin{proposition}')[0]+part(pr,r'\paragraph{Contraction by runs.}',r'\paragraph{Testing')+r'''\subsection{The specified comparison}
'''+b+core[core.index(r'\begin{proposition}'):]+alt+r'''\subsection{Translation, gluing and evaluation}
In the left system the copies lie to the left of the joint.
The added copies are at the far left. In the right system both
conventions are reversed. Write \(L,R,P\) for the two half
colimits and the symmetric one. Padding on the empty half gives
\(q_L:L\to P\) and \(q_R:R\to P\). At a common stage gluing
gives \(\kappa\). The alternating example below has block
\((+,-)\), source vertices the even integers, and joint zero.

'''+op+ex+frm(W/'collar_methods.tex')+frm(M/'consequences.tex')+ext
body=body.replace(r'\(R^{\rm op}\) is filtered',r'the opposite of the reachability preorder is filtered')
body=body.replace(r'Here \(L,R,P\)',r'Here \(L,R,P\)')
body=body.replace('This gives a second proof',r'This gives a second proof')
for label,eid in [('lem:all-type-order','E:FINMON:F:type-contraction'),('thm:all-type-integral','E:CATHOT:E.26'),('thm:all-type-operation','E:CATHOT:E.27'),('cor:all-type-components','E:TOTAL_ASPHERICITY:G:components'),('cor:all-type-marked-interval','E:FINMON:F:relative-interval')]:
 i=body.index(r'\begin{proof}',body.index(r'\label{'+label+'}'))
 body=body[:i]+link(eid)+'\n'+body[i:]
(V/'assembly.tex').write_text(body)
print(len(body),re.findall(r'\\label\{([^}]+)\}',body))

