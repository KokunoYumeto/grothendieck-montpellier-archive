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










F=H/'uniform_blind24';V=B/'records/uniform24'
assert sha(F/'BEFORE.md')=='b0170aa8e8a0f81672d14b26931b63d2bccc0dc1e4c509ac5bbd2d94cfc2215e'
ks=(V/'uniform.tex').read_text()
ks=ks.replace('We give a proof of necessity which also','We give a proof of necessity which also')
cyclic=r"""
\paragraph{The argument with a cyclic list.}
There is also a direct bound in terms of the quasi-filter
of \cite[Part B.2, pp.~373--374]{AKR1981Action}.
Take a cyclic list \(v_i:X\to Z\) with
\(v_i h_{\epsilon_i}=v_{i+1}h_{\eta_i}\), where
\(h_0=f,h_1=g\) and the two subscripts take values in
\(\{0,1\}\). We may take
\(\sum_i(\epsilon_i-\eta_i)=1\).
Indeed expand \(tf=tg\) with positive and negative terms
on opposite sides. Give each positive occurrence a directed
edge from \(u_j f\) to \(u_j g\) and each negative occurrence
the opposite direction. The finite graph has equal in- and
out-degree at each vertex, hence decomposes into closed walks.
List the arrows in each walk in succession, recording the
equality of consecutive endpoints. A positive edge contributes
one to the excess, a negative edge minus one. Choose a starting
vertex in each walk. These vertices are arrows from \(Y\).
Complete the resulting finite family of spans successively
to postcompose the walks into a common object with coincident
starting vertices. Concatenate them there.

If the resulting list has length \(n\), a walk of length at
least \(2n\) is impossible. Start at \(r_n\). On moving
from \(v_i\) to \(v_{i+1}\) change the subscript of \(r\)
by \(\eta_i-\epsilon_i\). At each step the two composites
agree, by applying the displayed equality to the lift of
the incident edge. Before the final step the subscript is
between \(1\) and \(2n-1\), so both incident edges exist.
At the end we have \(v_0r_n=v_0r_{n-1}\), contrary to
monicity and distinctness.
"""
alt=r'''
\paragraph{Opening the zigzag.}
For a second reduction to a pair, regard the two endpoint
copies of \(X\) as distinct and put a cocone on this open
string in the receiving category. Start with the identity.
At a backward step compose the last leg with the new arrow.
At a forward step complete the span of the last leg and
the new arrow and postcompose the previous legs.
Write \(h,k\) for the two resulting legs on \(X\), with
the image functor understood. Every step \(r\to r'\)
now gives \(hr=kr'\). With \(th=tk\), the sum \(thr\)
is constant along any walk. On a cycle the two formal sums
\(th,tk\) evaluated on the full list of vertices give tuples
differing by a rotation. The same divisibility and support
arguments apply.

The construction can also be made in presheaves, beginning
with the representables. Use the two chains objectwise,
with one choice of \(k\) for all sections. This choice is
possible precisely because the bound is uniform in the
test object. The quotient of the copies is functorial
under restriction by its universal property, and each
copy map is pointwise injective. As above, retain only the
generated arrows into the new objects. The disjoint unions
and the replacements of partial transitions work on every
section with the same words, so the stage argument goes
through unchanged.'''
mk='In Montpellier 157-1'
ks=ks.replace(mk,alt+'\n'+cyclic+'\n'+mk)
ks=ks.replace('the lift of\nthe incident edge','the corresponding edge lift in the span')
ks=ks.replace(r'For the remaining span',r'For a one-span loop, write the remaining span as').replace(r'For a one-span loop, write the remaining span as \(f,g:Y\rightrightarrows X\), take',r'For the remaining span \(f,g:Y\rightrightarrows X\), take')
chap=B/'chapters/uniform_embedding.tex'
assert not chap.exists()
inv,prov,tiers,events=[rows(B/k) for k in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(tiers)==591 and len(inv)==5320
lab='thm:uniform24';eid='VI-col-akr';rec='records/uniform24/COMPARISON.md'
old=next(r for r in inv if r['source_id']==eid);assert not old['status']
st=ks.split(r'\label{thm:uniform24}')[1].split(r'\end{theorem}')[0].strip()
where='Chapter 1, Section 1.24, A common bound for embeddings'
aim='A small category of monomorphisms embeds fully into a quasi-filtered category of monomorphisms exactly when each closed zigzag has a walk bound uniform over the sources.'
ref='Jiří Adámek, Václav Koubek and Jan Reiterman'
who=BASE+'uniform_blind24'
cred='Correction from earlier project, draft COL-AKR-uniform, Theorem 26.1. '+ref+', 1981, corrected quantifier at 372–375. '+rec
check=WHO+' '+NOW+' targeted derivation and computation. '+who+' independent reconstruction on the stated premises recorded in records/independent_uniform_blind24/BEFORE.md. '+rec
for i,r in enumerate((old,dict(row_id='B-PRINTED-UNIFORM24',source='printed statement',source_id=lab,kind='theorem',source_title='One bound per closed zigzag'))):
 r.update(place=where,printed_label=lab,printed_components=lab,status='proved',statement=st,reason=('The first draft distinguishes separate and common bounds. Its uniform criterion is proved with the countable finite-Hom counterexample.' if not i else aim),credited_to=cred,checks=check,processing_state='mathematics admitted; production tracked separately')
 if i:inv.append(r)

prov.append(dict(statement='Theorem 1.243 ['+lab+']',role='corrects',names=ref+'; Alexander Grothendieck',sources='AKR1981Action; GrothendieckPredimension23',locators='B.1, definition and Embedding Theorem pp. 372–373, B.2, pp. 373–375, B.3 p. 375, B.4–5 pp. 375–378. Montpellier 157-1, 140–141, 174–177, 190–192, comparison only.',new_and_whose=cred,read=rec,checked_by=WHO,checked_at=NOW))
tiers.append(dict(printed_label=lab,tier='d',scope='Uniform corrected statement and direct necessity argument',human_inputs_access='a: AKR1981Action, B.1–5, see '+rec,basis=aim,search_record=rec))
def event(w,t,s,at=NOW,orig=eid):
 events.append(dict(statement_id=lab,date=at,who=w,type=t,outcome=s,original_statement_id=orig))
event(WHO,'targeted proof check',aim+' See '+rec)
event(WHO,'computation or formal certificate','Uniform replacement of every change of copies. See code/uniform24_test.py and records/uniform24/TESTS.json.')
event(who,'independent re-proof','From statement and the supplied two-chain lemma. The proof via a cocone and the presheaf form of sufficiency are included.')

hist=next(l for l in next((H/'source_b/draft').glob('*/CHECK_EVENTS.tsv')).read_text().splitlines() if l.startswith('COL-AKR-uniform\t')).split('\t')
event(hist[2],hist[3],hist[4],hist[1],hist[0])
assert all(set(x)==set(a[0]) for a in (prov,inv,events,tiers) for x in a)
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
t=B/'TOME.tex';u=t.read_text()
mk=r'\input{chapters/ordered_vectors}';title=r'\noindent\textit{Ordinary base change.}'
assert mk in u and title in u
u=u.replace(mk,mk+'\n'+r'\input{chapters/uniform_embedding}')
u=u.replace(title,r'\noindent\textit{A common bound for embeddings.}'+'\n'+aim.rstrip('.')+r' (proved, \ref{thm:uniform24}, p.~\pageref{thm:uniform24}).'+'\n\n'+title)
chap.write_text(ks);t.write_text(u);s.write_text(v.replace(marker,'\n'+lab+'|r|'+aim+marker))
for a,p in zip((inv,prov,tiers,events),['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']):save(B/p,a)
def append(p,text):
 with (B/p).open('a') as h:h.write('\n\n'+text+'\n')
append('NEW_FINDINGS.md','### One bound per zigzag\n\nTheorem 1.243, thm:uniform24, proved. '+aim+' '+cred)
append('NOTATION.md','### The embedding test\n\nVI-col-akr, sec:col-embedding, proof:col-AKR-uniform, and the earlier Theorem 26.1 are at sec:uniform24 and thm:uniform24. A walk may repeat vertices. Delete the diagonal of the graph of the partial bijection. Its adjacency set is the relation R of Part B.1 of AKR. The bound depends on the closed zigzag and must work for every source.')
append('TOME_PLAN.md','### The uniform embedding criterion\n\n1.24 places VI-col-akr at thm:uniform24. The earlier quotient 1.85 supplies the finite path calculation. The corrected necessary and sufficient bound and the counterexample to the pointwise reading belong together.')
append('DECISIVE_STEPS.md','### Uniform bound, Theorem 1.243\n\nThe unit sum on a cycle induces a rotation-invariant signed measure on tuples with distinct entries. Testing rotations in lengths two through seven gives full orbit size, while a constant tuple has orbit size one. Checked walks from length one to 160 occur over different sources for the very same pair. Sufficiency needs a single shift for the entire partial map between any two copies. A disjoint-set construction using only edge and end relations verified 1,370,736 overlaps at 30,362 ordered pairs of distinct indices, across k=3 to 21. Using the initial gluing shift at the final join produces 76,152 failures. See records/uniform24/TESTS.json, code/uniform24_test.py and the independent derivation from 1.85 in records/independent_uniform_blind24/BEFORE.md.')
js(V/'UNIFORM_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels={243:lab},original_changes={eid:dict(row=old['row_id'],label=lab,status='proved')},whole_chapter=False,whole_tome=False,sha256=sha(chap)))
print(NOW,len(inv),len(tiers),len(events))

