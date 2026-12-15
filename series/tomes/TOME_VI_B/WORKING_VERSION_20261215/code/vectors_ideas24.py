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










F=H/'fields_blind24';V=B/'records/vector23';dest=B/'records/independent_fields_blind24'
dest.mkdir(exist_ok=True)
for p in F.iterdir():
 if p.suffix in ('.md','.py','.json','.tsv','.tex','.out','.sha256','.bak') or p.name in ('theorems.txt','premises.txt'):shutil.copy2(p,dest/p.name)
assert sha(dest/'BEFORE.md') in (dest/'BEFORE.sha256').read_text()
assert sha(dest/'natural.tex') in (dest/'NATURAL.sha256').read_text()
js(dest/'REGISTER.json',dict(utc=NOW,sha={f.name:sha(f) for f in dest.iterdir() if f.is_file() and f.name!='REGISTER.json'}))
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(tiers)==589 and len(inv)==5318
orig={x['source_id']:x for x in inv}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
updates={}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
def append(p,s):
 updates[p]=(updates.get(p) or p.read_text()).rstrip()+'\n\n'+s.strip()+'\n'
c=B/'chapters';d=c/'ordered_vectors.tex';t=B/'TOME.tex'
alt1,alt2=(F/'alternatives.tex').read_text().split('% Alternative extension')
for m,r in [('Completeness is stronger than injectivity.',alt1),(r'\subsection{Three finite mass calculations}',alt2)]:
 edit(d,m,r[r.index(r'\paragraph'):].strip()+'\n\n'+m)
edit(d,r'be checked over the integers, giving smaller sufficient masses.',r'''be checked over the integers. The subspace Ramsey theorem
then lifts measures on natural orders, giving the exact minima
for the seven plane maps.''')
edit(d, 'We shall use two changes of viewpoint. First we retain the','We retain the')
bounds=(F/'bounds.tex').read_text().replace('Mass two for every binary three-space','A second finite certificate').replace('the minimum for actual embeddings is undecided\nby this argument.',r'''this calculation alone does not give the minimum. These
are \(1234567\), \(1234576\), \(1245637\), \(1246375\),
\(1247563\) and \(1247653\).''')
natural=(F/'natural.tex').read_text().replace('For a finite family',r'For a finite parallel family').replace('integral signed measures on',r'integral signed measures on').replace('An empty family is immediate, so',r'''For an empty family take a multiple of a point mass and the
same multiple of an identity. Otherwise''').replace('Otherwise\nwrite','Otherwise\nwrite').replace('the errata on pp.~326--327','the 1973 errata on pp.~326--327')
natural=natural.replace('morphism Ramsey assertion for the category of standard naturally\nordered spaces. Its hom-sets are finite.',r'''morphism Ramsey assertion for the category of standard naturally
ordered spaces. See also the argument preceding
\cite[Theorem~6.12, pp.~33--34]{KPTFb23}. Its hom-sets are finite.''')
append(d,bounds+'\n'+r'''\subsection{What the order alone determines}\label{subsec:ov24-lift}

There is a reason to use a second Ramsey category. An increasing
map between naturally ordered spaces is determined by its image.
We can therefore average over subspaces before constructing any
embeddings that respect the given reference orders.

'''+natural)
vwhere='records/independent_fields_blind24/'
for n in [225,233,234,237,240]:
 lab=json.loads((V/'VECTOR_RECEIPT.json').read_text())['labels'][str(n)]
 event(lab,lab,'independent re-proof','Separate same-model re-proof; statement extraction and precise premises in '+vwhere+'BEFORE.md, comparison and right-factor correction in COMPARISON.md. Distinct finite test for the last assertion.',BASE+'fields_blind24')
 orig[lab]['checks']+=' Additional independent theorem check with scope in '+vwhere+'COMPARISON.md.'
rec='records/vector23/LIFT.md'
ps=list(re.finditer(r'\\begin\{theorem\}\[([^\]]+)\]\\label\{([^}]+)\}\s*(.*?)\\end\{theorem\}',bounds+natural,re.S))
assert len(ps)==2
labels={};notes=[];status=[];lead=[]
for n,m in enumerate(ps,241):
 title,lab,st=m.groups();labels[n]=lab
 aim={241:'Integer weights on permutations of the seven functionals, combined with mass sixteen, give actual mass two through dimension three and mass one in two specified cases.',242:'For every binary family the possible integral masses of equalizing sums of embeddings are exactly those of compatible measures on natural orders. For the seven planes the minimum is one on eight types and two on twenty-two.'}[n]
 loc='Hexagon 2611.01430v1, Theorems 1.3–1.4, p. 3 and §11 pp. 22–24 (precursor bounds and marginal count only).'
 src='DyadicFx22';name='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
 if n==242:
  name+='; R. L. Graham, K. Leeb and B. L. Rothschild; Alexander S. Kechris, Vladimir G. Pestov and Stevo Todorcevic'
  src+='; GLR1972Ov24; KPTFb23'
  loc+=' Corollary 2 p. 428, definitions pp. 418–419, correction to p. 429 in Errata p. 327; preprint pp. 33–34 before Theorem 6.12.'
 what='Theorem 1.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-LIFT24-'+str(n),source='printed statement',source_id=lab,kind='theorem',statement=st.strip(),place='Chapter 1, Section 1.23',printed_label=lab,status='proved',checks=WHO+' '+NOW+' proof check and finite controls. '+rec,credited_to='ours; this run, '+BASE+'fields_blind24; inputs: '+name+'. '+rec,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))

 prov.append(dict(statement=what,role='uses',names=name,sources=src,locators=loc,new_and_whose=aim+' '+BASE+'fields_blind24, with comparisons at '+rec,read=rec+'; records/vector23/FANO_COMPARISON.md',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: exact human inputs recorded in '+rec,basis=aim,search_record=rec))
 event(lab,lab,'targeted proof check',aim+' '+rec)
 event(lab,lab,'computation or formal certificate','Root: '+('code/kernel_check.py (integer verification, not discovery).' if n==241 else 'code/dual_support24.py (finite identity and negative controls, not Ramsey existence).'))
 event(lab,lab,'computation or formal certificate',vwhere+('verify.py, replay.py and 30 list certificates.' if n==241 else 'natural_test.py; 7,056 finite comparisons.'),BASE+'fields_blind24')
 notes.append('- '+what+' — proved. '+aim+' '+loc)
 lead.append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
 status.append(lab+'|o|'+aim)
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path):'
edit(p,marker,'\n'+'\n'.join(status)+marker)
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,'\n\n'.join(lead)+'\n\n'+mk)
append(B/'NEW_FINDINGS.md','## Natural orders and actual equalizers — '+NOW+'\n\n'+'\n\n'.join(notes))
append(B/'TOME_references.bib',r"""
@article{GLR1972Ov24,
 author={Graham, R. L. and Leeb, K. and Rothschild, B. L.},
 title={Ramsey's theorem for a class of categories},
 journal={Advances in Mathematics}, volume={8},year={1972},pages={417--433},
 note={Errata, volume 10 (1973), pp. 326--327},
 url={https://fanchung.ucsd.edu/ron/papers/72_09_ramsey_categories.pdf},
 keywords={verified}}
@misc{GrothendieckLocFour24,
 author={Grothendieck, Alexander}, title={Les D\'erivateurs},
 year={ca. 1990}, note={Montpellier 157-4, scans 226--243, especially manuscript p. 117},
 url={https://grothendieck.umontpellier.fr/archives-grothendieck/},keywords={verified}}
@misc{GKRPL24,
 author={Grunert, Romain and K{\"u}hnel, Wolfgang and Rote, G{\"u}nter},
 title={{PL} Morse theory in low dimensions},
 year={2019}, howpublished={arXiv:1912.05054v1},
 url={https://arxiv.org/abs/1912.05054v1},keywords={verified}}
""")
edit(B/'TOME_references.bib','keywords={verified}, annotation={Section1 Proposition3, TheoremsA andB with corollaries, pp92–93 and97; primary text and scan checked at these loci.}',r'''note={Pages in citations follow the book. The linked scan has numbers eight lower: Theorem A on p.~85 and Theorem B on p.~89}, keywords={verified}''')
edit(c/'strict_bifibration_answer.tex',r'Theorem~A \cite[\S1, p.~95]{Quillen1973}',r'Theorem~A \cite[\S1, p.~93, proof pp.~94--96]{Quillen1973}')
for name,a,b in [('total_action_criterion',r'\S1, Proposition~1',r'\S1, Proposition~1, p.~90'),('total_action_criterion',r'\S1, Theorem~A',r'\S1, Theorem~A, p.~93'),('total_asphericity','Theorem~A','Theorem~A, p.~93')]:
 edit(c/(name+'.tex'),r'\cite['+a+']{Quillen1973}',r'\cite['+b+']{Quillen1973}')
d30=r"""\paragraph{Two different uses of a cone.}\label{par:loc4-two-cones}
The revision of the axioms in Montpellier 157-4, scans
226--243, ends this part of the discussion with the two
directions of \(\mathrm{Loc}\,4\)
\cite[manuscript p.~117, scan~243]{GrothendieckLocFour24}.
Here the opens are sieves. With \(X=U\cup V\) and
\(A=U\cap V\), the proposed equivalence for \(W=W_\infty\)
is
\[
       (A\hookrightarrow U)\in W
       \quad\Longleftrightarrow\quad
       (V\hookrightarrow X)\in W .
\] The forward implication follows
from Proposition~\ref{prop:forward-sieve-gluing}. Reversal
fails by Proposition~\ref{prop:finite-failure-reverse-excision}.
For the later numbering of the clauses see
Proposition~\ref{prop:corrected-axiom-dependencies}.
There is a manifold version of the latter example. In the
Poincar\'e homology three-sphere remove the open star of a
vertex in the triangulation of Bj\"orner and Lutz. The
remaining finite complex is acyclic, with nontrivial
fundamental group
\cite[\S9, Example~2, p.~17]{GKRPL24}.
Indeed the orientation class maps to the local generator of
the removed ball and the attaching sphere is simply connected,
so the homology sequence of the pair and van Kampen give
these two assertions. Take the face poset of the remaining
complex, omitting the empty face. The preceding suspension
proof applies to it. In the map to the cover by two cones
on one point, both pieces and their union give equivalences,
but the intersection does not.

Even the forward statement has to retain its hypotheses.
Let \(Z\) be the category of the group \(\mathbb Z\). In
\(X\) adjoin to \(Z\) two cone vertices \(p,q\), with one
arrow from the old object to each and no arrows between
the two vertices. Let \(U\) be the cone with vertex \(p\).
This is a full sieve in \(X\). The nerve is the union of
the two cones, so \(BX\simeq\Sigma BZ\simeq S^2\).
Push the equivalence \(U\to *\) out along \(U\hookrightarrow X\).
A functor from the pushout consists of two objects and a
single arrow between them: the action of every old loop
has been killed, and there is just the arrow towards \(q\).
Hence the pushout is \([1]\), and the induced map out of
\(X\) is not an equivalence on classifying spaces. There is
no conflict with forward gluing of covers. On the second
cone the comparison is an equivalence, but on the common
base it is \(Z\to *\), which is not. Nor is this sieve
inclusion a Dwyer map: its cosieve closure is all of \(X\),
and \(U/q\) is the group category \(Z\), without a terminal
object. See also Proposition~\ref{prop:reverse-excision-dwyer}."""
d30+=r'''

There is a reason a similar test on presheaves can succeed.
For a presheaf \(S\) on \(C\), an \(n\)-simplex of the nerve
of its category of elements consists of a chain
\(x_0\to\cdots\to x_n\) and an element of \(S(x_n)\).
All earlier labels are determined by restriction. This
description preserves pushouts, since evaluation does so
and the coproduct runs over a fixed set of chains. It also
sends monomorphisms to inclusions of simplicial sets. After
realization these are inclusions of subcomplexes, so the
gluing argument in Proposition~\ref{prop:forward-sieve-gluing}
applies. A map inducing a weak equivalence on categories of
elements thus retains this property on pushout along a
monomorphism of presheaves. An arbitrary inclusion of a
sieve need not arise in such a pushout of presheaves.'''
mk=r'\subsection{The homological form}'
edit(c/'excision.tex',mk,d30+'\n\n'+mk)
trunc=r'''\paragraph{Where to impose filteredness.}\label{par:trunc-archival}
The change of index in Montpellier 157-1
\cite[scans 140--141, 174--177 and 190--192]{GrothendieckPredimension23}
concerns filtered presentations of the terminal presheaf and
the effect of a final functor from a filtered source. In the
positive levels of Theorem~\ref{thm:limits-positive-truncations}
the filtered categories are instead the \(C_a\). A nonidentity
group element and the identity in \(G\) have no common
postcomposition making them equal, since every morphism is
invertible. Thus the group category itself need not be
filtered, even though every such pair of tests on the cover
has a cocone. The one-point action has homotopy colimit \(BG\),
with fundamental group \(G\).'''
append(c/'compact_patterns.tex',trunc)

V2=B/'records/ideas24';V2.mkdir(exist_ok=True)
admitted={}
rec='records/ideas24/COMPARISON.md'
for eid,lab,extras,why,credit,text in [
 ('D30','prop:finite-failure-reverse-excision',['prop:forward-sieve-gluing','par:loc4-two-cones','prop:corrected-axiom-dependencies','prop:reverse-excision-dwyer'],'The correction reported in D30 is proved, for its 157-4 part: the implication for a cover has a valid forward direction and an invalid converse for weak homotopy equivalences; even a full sieve need not allow arbitrary cobase change. The 118 part belongs to its own subject.','Montpellier 157-4, 226–243, ms. 117; draft D30; GKRPL24, Example 2, p. 17 and cited sieve proofs',d30),
 ('VI-col-trunc','thm:limits-positive-truncations',['prop:limits-truncation-test','par:trunc-archival'],'Positive truncation depends on filtering the universal covers, not the whole base. The join, sectioned Eilenberg–Mac Lane, smash-product and covering arguments are printed at the joint proof.','Montpellier 157-1/140–141,174–177,190–192; draft VI-col-trunc; sources and exact checks for the positive-truncation theorem',trunc)]:
 x=orig[eid];target=orig[lab if lab in orig else 'printed:'+lab];assert not x['status'] and x['source']=='idea'
 st='proved'
 x.update(place=target['place'],printed_label=lab,printed_components='; '.join([lab]+extras),status=st,statement=target['statement']+'\n'+text,reason=why,credited_to=credit+'. '+rec,checks=WHO+' '+NOW+' '+why+' '+rec,processing_state='mathematics admitted; production tracked separately')
 admitted[eid]=dict(row=x['row_id'],label=lab,status=st)
 event(lab,eid,'targeted proof check',why+' '+rec)
 prov.append(dict(statement=lab+' — '+eid,role='uses',names='Alexander Grothendieck'+('; Romain Grunert, Wolfgang Kühnel and Günter Rote' if eid=='D30' else ''),sources=('GrothendieckLocFour24; GKRPL24' if eid=='D30' else 'GrothendieckPredimension23'),locators=credit,new_and_whose=why,read=rec,checked_by=WHO,checked_at=NOW))
flags=rows(B/'READING_FLAGS.tsv')
flags.append(dict(cote='157-4',page_file='157-4_scan243.tex',line='6',transcription_has='Soit $X$ dans $X$',likely_reading=r'Soit $X$ dans $\mathrm{Cat}$',why='The ambient category of the object forming the union of two sieves is Cat later in the same sentence. The repetition might also be an authorial slip. No claim about the pen stroke; supplied text retained.',how_sure='possible'))
for a in [flags,inv,prov,tiers,events]:assert all(set(x)==set(a[0]) for x in a)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['READING_FLAGS.tsv','INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[flags,inv,prov,tiers,events]):save(B/n,a)
js(V2/'IDEAS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers),admitted)

