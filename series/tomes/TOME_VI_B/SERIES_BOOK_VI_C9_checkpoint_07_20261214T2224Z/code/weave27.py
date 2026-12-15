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











F=B/'records/independent_weights26';G=B/'records/independent_weightblind27';V=B/'records/weights26'
V.mkdir(exist_ok=True)
ks=(F/'weight_support.tex').read_text()
sub=(G/'alternatives.tex').read_text()
parts={l:'\n'.join(z for z in x.splitlines() if not z.startswith('%')).strip() for l,x in re.findall(r'(?ms)^% ([A-G])\.[^\n]*\n(.*?)(?=^% [A-G]\.|\Z)',sub)}
assert len(parts)==7
def add(needle,addition):
 global ks
 assert ks.count(needle)==1
 ks=ks.replace(needle,addition.strip()+'\n\n'+needle)
a=parts['A'].replace('Conversely, given $p$,','Given $p$,').replace('(the degeneracies are subcomplex inclusions).',r'\cite[IV.3.6.1, chapter p.~29]{WeibelKBook}.')
a=a.replace('Cellular approximation now gives both assertions, including the',r'Approximating paths by edge paths gives both assertions, including the')
a=a.replace('By Eilenberg--Zilber\nand the first-quadrant filtration, finite in each total degree,',r'''Here we can use the cellular chains of products of
nondegenerate simplices in the two directions. Their boundary
is the horizontal boundary plus $(-1)^s$ times the vertical
one by the product orientation. Thus the first-quadrant filtration,
finite in each degree, shows that''')
a=a.replace('thus gives isomorphisms','gives isomorphisms')
add(r'\subsection{Two labels on the base}',r'\begin{proof}[A second proof of sufficiency by simultaneous realization]'+'\n'+a+'\n'+r'\end{proof}')
add(r'\begin{theorem}[Termination on the support]',r'\begin{proof}[Sufficiency by common successors]'+'\n'+parts['B'].replace('Conversely, $E$',r'Under the subterminality and support conditions, $E$').replace('lie in finite subcomplexes.',r'lie in finite subcomplexes \cite[Proposition~A.1, p.~520]{Hatcher2002}.')+'\n'+r'\end{proof}')
add(r'\paragraph{A proof by primitive factorizations.}',r'''\paragraph{A cocycle in place of the retraction.}
Keep the maximal failure $a$ and the terminal object $(b,t)$ of
the strict part in the preceding proof.
'''+parts['C'])
add(r'\paragraph{Restriction to the endomorphisms of $[2]$.}',r'''\paragraph{The two comparisons on chains.}
We give the maps directly.
'''+parts['D'].replace('with degeneracies subcomplex inclusions.',r'by \cite[IV.3.6.1, chapter p.~29]{WeibelKBook}.').replace('by\ndegreewise realization, by','by\ndegreewise realization, using')+'\n\n'+parts['E'].replace('Conversely, a projective','For the other direction, a projective').replace('labeled','labelled'))
g=parts['G']
assert 'away from the center' in g
g=g[g.index('For a direct obstruction'):]
g=g.replace('center','centre').replace('labeled','labelled')
add(r'\endgroup',r'''\paragraph{A loop detected on the element category itself.}
We keep the radial edges directed from the centre to the boundary.
'''+g)
assert r'$\wZ[0]' in ks and len(ks)>20000
(V/'working_weights.tex').write_text(ks)
print(len(ks),len(g))

