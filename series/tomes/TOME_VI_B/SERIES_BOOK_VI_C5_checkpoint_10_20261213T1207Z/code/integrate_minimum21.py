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





V=B/'records/small_sieve21';F=B/'records/independent_fewer21';shutil.copytree(H/'fewer21',F,dirs_exist_ok=True)
raw=(F/'fewer21.tex').read_text()
s=raw[raw.index(r'\begingroup'):raw.index(r'\paragraph{Independent finite checks.}')]
s=s.replace(r'\subsection*',r'\subsection')
s=s[:s.index('Let ')] +r"""The examples above admit a sharp improvement. The lower bound
concerns all right sets on this particular monoid.

\begin{theorem}[The minimum for the ordered triangle]\label{thm:least-ordered-triangle}
For $M$ as in Theorem~\ref{thm:tiny-sieve}, the least size of a
right $M$-set which is totally $W_{\mathbb Z}$-aspherical but not
totally $W_\infty$-aspherical is $16$. At this size there is an
example whose fundamental group maps onto $A_5$ and whose free
integral weight splits off five regular copies, optimally.
\end{theorem}
\begin{proof}
By Theorem~\ref{thm:tiny-sieve} the two tests reduce to integral
acyclicity and weak contractibility of the elements. Write $T=[2]$.

"""+s[s.index(r'\paragraph{Reduction'):]
s=s.replace(r'\mathcal W_',r'W_').replace('equivalence lemma for bisimplicial sets',r'equivalence lemma for bisimplicial sets \cite[IV.3.6.1(i), chapter PDF p.~29]{WeibelKBook}')
s=s.replace('Collapsing a maximal tree gives a','Collapsing a maximal tree gives a').replace('after the collapse. These observations',r'after the collapse \cite[Proposition~1.26, p.~50; Theorem~2.35, p.~139]{Hatcher2002}. These observations')
s=s.replace('By Hurewicz, a first',r'By \cite[Theorem~4.32, p.~366]{Hatcher2002}, a first')


s+=r"""\end{proof}

\paragraph{A check by multiplication and cancellation.}
Here are details of a separate finite verification of the small
presentation argument, so that it can be repeated. After shortening,
enumerate rows by their support modulo two; supports in the same
matrix must be distinct. For a singleton $i$ take
$(j,j,i)$ on signed letters, where $|j|\ne i$ and $i$ is positive.
For a triple $i<j<k$ take $(i,\pm j,\pm k)$ and also the reversed
cyclic ordering. This list is exhaustive up to inverting a whole
word and cyclic permutation. Retain exactly the matrices of determinant
$\pm1$ by the permutation formula, before ordering the letters.
For one and two generators there are none; for three and four there
are $48$ and $8280$, with $96$ and $38\,784$ choices including
the cyclic orders.

Use the partial table of products of signed letters and the identity,
entering the identity and inverse laws and, for each cyclic relation
$xyz=1$, all cyclic consequences $xy=z^{-1}$ and their inverses.
For a known product $ab=c$ also enter $a^{-1}c=b$, $cb^{-1}=a$
and their inverses. Identify different outputs of a common input
pair, and identify equal left or right quotients by cancellation,
including the induced identifications of inverses. Whenever $ab=d$
and $bc=e$, equate $dc$ and $ae$ if both are known and enter either
from the other if just one is known. Iterate to stability. Each step
is a group identity, and only finitely many entries or equalities
can be added. Every retained table in the two nonempty lists identifies
every generator with the identity.

The three extended categories in the preceding size calculation
can thus be taken with $27,30,66$ arrows, respectively. These are
counts for this construction; the minimum proved above is for the
number of labels over $M$.
\endgroup
"""
D=B/'chapters/least_triangle.tex'
label='thm:least-ordered-triangle'
title='The minimum for the ordered triangle'
scope='Sixteen is the least size of a right set on the ten monotone self-maps of the ordered triangle separating integral from weak totality. Its five-triangle example needs exactly five regular summands.'
stmt=s.split(r'\label{'+label+'}')[1].split(r'\end{theorem}')[0].strip()
rec='records/small_sieve21/MINIMUM.md'
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert (len(inv),len(tiers))==(5120,422)


check=WHO+' '+NOW+' proof check and independent enumeration of signed partial multiplication tables; '+BASE+'tiny_reproof, analytic proof and independent word verification; '+rec
inv.append(dict(row_id='B-PRINTED-LEAST-TRIANGLE',source='printed statement',source_id=label,kind='theorem',statement=stmt,place='Chapter 1, Sixteen labels are necessary and sufficient',printed_label=label,status='proved',checks=check,credited_to='ours; related literature and prior computations: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label))
prov.append(dict(statement='Theorem 1.74 ['+label+']',role='uses',names='Allen Hatcher; Charles Weibel',sources='Hatcher2002; WeibelKBook',locators='Proposition 1.26 p. 50; Theorem 2.35 p. 139; Theorem 4.32 p. 366; IV.3.6.1(i), chapter PDF p. 29.',new_and_whose=scope+' '+check,read=rec,checked_by=WHO,checked_at=NOW))
tiers.append(dict(printed_label=label,tier='d',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))


for who,tp,result in [(WHO,'targeted proof check',check),(WHO,'computation or formal certificate','All 38,784 ordered four-generator cases collapse under group identities, no bound on group order.'),(BASE+'tiny_reproof','computation or formal certificate','Independent bounded-word check after cyclic closure; five triangles, all 1,600 action laws and split pair.')]:
 events.append(dict(statement_id=label,date=NOW,who=who,type=tp,outcome=result,original_statement_id=label))
status=[label+'|o|'+scope]

fragment=s
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v if status[0] in v else v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'

updates[D]=fragment
mk=r'\input{chapters/acyclic_weights}'
edit(t,mk,mk+'\n'+r'\input{chapters/least_triangle}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,scope[:-1]+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).\n\n'+mk)
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events] for row in lst)
notes=['- Theorem 1.74 ['+label+'] — proved. '+scope+' Sources and checks: '+rec]
labels={74:label};admitted={}
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## The minimum for the ordered triangle — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'MINIMUM_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(D)))
print(NOW,len(inv),len(tiers))

