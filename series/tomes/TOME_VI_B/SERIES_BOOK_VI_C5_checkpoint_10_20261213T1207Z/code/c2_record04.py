from c2_source48 import *
R=Path('run');A=B/'records';D=A/'C2_production37';old=A/'C2_production36b'
inv,ev,pr,lit,ti,mc,links,fl=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS','READING_FLAGS')
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=4623-len(pending)-len(op)
oldids={x['source_id']for x in read(old/'AWAITING.tsv')};changes=[x for x in ts if x['source_id']in oldids and x['status']]
act=[x for x in ideas if x['source_id']in {'R26','R28','R29','R59','T33'}]
assert (len(ts),len(ideas),len(changes),len(act),done,len(op),len(pending))==(4623,106,214,5,2508,18,2097)
assert len(ti)==1599 and len(ev)==9206
for k,a in [('AWAITING',pending),('OPEN',op),('IDEAS_PENDING',[x for x in ideas if not x['status']]),('DECISIONS',changes),('IDEAS_ADDED',act),('NEW_EVENTS',ev[8773:]),('NEW_METHODS',mc[194:]),('NEW_PROVENANCE',pr[1801:]),('FLAGS_ADDED',fl[123:])]:write(D/(k+'.tsv'),a)
stamp='2026-12-11 16:01:05 UTC'
review=A/'C2_review01';review.mkdir(exist_ok=True)
write(review/'ALL_OPEN_ROWS.tsv',[dict(review=stamp,state=x['status']or'Awaiting individual adjudication',**x)for x in inv if not x['status'] or x['status'].startswith('open')])
titles={z['label']:z for z in read(D/'TOME.labels.tsv')}
ra={z['label']:z for z in read(D/'TOME_WITH_HIS_TEXT.labels.tsv')}
from c2_labels import aux_labels
for target,stem in [(titles,"TOME"),(ra,"TOME_WITH_HIS_TEXT")]:
 for k,(n,p0) in aux_labels((B/(stem+".aux")).read_text()).items():target[k]=dict(number=n,page=p0)
print('unlabelled',[(x['row_id'],x['printed_label'])for x in act+changes if x['printed_label']!='not printed'and not(x['printed_label']in titles and x['printed_label']in ra)])
pairs=[]
for x in inv[-28:]:
 k=x['printed_label'];u=titles[k];v=ra[k]
 assert u['number']==v['number'] and u['number']==x['place'].split(', ')[-1]
 pairs.append(dict(number=u['number'],label=k,CC0=u['page'],reader=v['page'],title=x['source_title']))
write(D/'STATEMENTS.tsv',pairs)
def put(p,block,first=False):
 p=Path(p);old=p.read_text() if p.exists()else''
 marker='<!-- C2 04 -->'
 p.write_text(block.strip()+'\n\n'+marker+'\n\n'+old.split(marker)[-1].lstrip()if first else old.split(marker)[0].rstrip()+'\n\n'+marker+'\n\n'+block.strip()+'\n')
def ids(rows):
 ns=sorted(int(x['row_id'][2:])for x in rows);runs=[]
 for n in ns:
  if runs and runs[-1][1]+1==n:runs[-1][1]=n
  else:runs.append([n,n])
 return ', '.join('B-%05d'%a+('–B-%05d'%b if b!=a else '') for a,b in runs)
def group(x):
 s=x['status']
 return 'Open with a reduction' if s.startswith('open')else 'Nonmathematical records' if s.startswith('not printed')else 'Corrected or refuted' if s.startswith('false')else 'Known and cited' if s.startswith('known')else 'Proved or verified at the printed scope'
summary='\n'.join('* '+g+' — '+ids([x for x in changes if group(x)==g])+'.' for g in sorted(set(map(group,changes))))
print(summary)
write(review/'GATES.tsv',[dict(review=stamp,row_id=x['row_id'],source_id=x['source_id'],status=x['status'],label=x['printed_label'],gate='Depth one. Closed image on finite Moore-probe quotients, equivalently zero derived limit of the kernel tower for every required extension.'if x['row_id']=='B-01681'else x['reason']or x['statement'],components=x['printed_components'])for x in op])
ledger=f"""## C2 formal review 1 · {stamp}

Tome B is the main question. Starting point at 13:01:05 UTC was checkpoint 41, 1,889 determinate index entries, 13 open or partial, 2,721 awaiting and 33 of 106 ideas placed. Today the corresponding counts are 2,508, 18, 2,097 and 46. Therefore 624 previously pending rows have a disposition, 619 determinate and five with the precise selection or transfer question left open. Movement (a) is positive. Movement (b) is also positive. Chapters 31–36 are integrated, together with new sections and corrections in the earlier chapters. I have not added further units for checks or stricter reductions of those same entries. The count excludes preparation, visual checks, register synchronization, transfers and archives. There are zero consecutive reviews without movement. Continue Tome B. Next review at 17:01:05 UTC.

Every open or unexamined row is dated in records/C2_review01/ALL_OPEN_ROWS.tsv. GATES.tsv keeps the precise status, printed anchors and reductions of the 18 open index entries. The gate on completion is full adjudication of the remaining 2,097 index entries and 60 ideas, the unresolved proofs, and the final book-wide passes. The unrestricted rank-two space question remains a condition of the printed result rather than an additional index decision. The two more specific gates reached this period are the closed image for the finite Moore-probe towers in F.14 and small selection inside the two intrinsic classes in XIII. The power-set test settles the rank comparison at all pairs of ranks as a uniform criterion.

""" + '\n'.join('* '+x['row_id']+' ('+x['source_id']+') at '+x['printed_label']+' — '+x['status'].replace('\n',' ') for x in op)
put(B/'PROGRESS_LEDGER.md',ledger)
(review/'REVIEW.md').write_text(ledger+'\n')
errors="""* At 157-3 sheet 157 line 23 the first cube uses (6c), since (6b) there repeats the premise. Retain (6b) at line 25. The last sign is not optically settled. For B-02857 only the reversible edge gives the opposite comparison. The idempotent test and the two cubes are recorded separately. Among the cross-references, 0166 points to XV 9.12 and the XII pointer needs pp.20–22, not p.31. For 0194 use 4.4.15 with its relative conditions. For B-03665 use Thomason Definition 4.1 p.313. None licenses unrestricted change of variance or scope.
* XIII pp.7–26. Distinguish the two Proposition numbers at pp.4 and 8, the inserted Proposition 4 on pp.10–11, and the axioms on pp.7–8. The repeated inverse-limit sign is present at M0. The finite correction uses both kinds of base change. The first polar bound already gives universality by pullback. In the maximal construction read TC on p.24, put the star inside the union on p.25 and take the left polar in II(c) on p.26. A discrete pair passes both right lifts and fails the component test. The singleton is not a counterexample. The empty category fails the extension test. These distinctions leave the general selection questions open.
* XIII pp.27–34. A two-point fibre retracts from an infinite fibre but may be omitted, refuting the margin. Completion keeps the ordinary classes. The two ordinary polar equalities alone on p.29 do not imply saturation under the finite convention. In finite vector spaces dimension parity is lost by the retract from dimension two to one. Do not apply XIIIa-B051 or XV4-030 on that basis. The stronger closed hypotheses used for the diagrams stand. XIV.052 needs separate attention before a conclusion about actual weak arrows. For the two path conventions the three-vertex example has seven designated pairs and nine broad ones. Kurz and Rosický Example 3.6 needs lifts of prescribed edges, witnessed by the extra loop. Quillen's 2022 retypesetting repeats the change-of-base clause on p.15. Use a cofibration on p.20, a trivial cofibration into the fibrant replacement on p.27, the fibrant source of right fractions on p.30 and a trivial fibration for the right retract on p.71. Use left homotopies in the dual quotient of XIII p.31.
* XIII and XIX. A pointwise functorial factorization can miss even the arrow lift. A group action with no fixed vertex separates objectwise fibrancy from diagram fibrancy. On XIII p.74 use F intersect W for the trivial right class. The free generator test and the literal cofree image equality of XIX fail on groups of orders three and two respectively. The needed inclusions survive. The retract in the projective argument in Higher Topos Theory p.831 concerns a trivial cofibration. A cyclic group of order two disproves both bounded adjoints in characteristic two by nonvanishing Ext in every degree. Noetherian sober Alexandrov finiteness at 12.27 is known by π-Base 929–930. Its classification, citations and findings have been corrected.
* XIII pp.77–98 and XV. GCH does not give the power equality at countable cofinality. Use the diagonal test and the successor for the ordinal bound. The sizes in the argument on pp.80–83 need the larger starting family, and p.85 requires a direct colimit. On p.88 use systems in the ambient category. Keep strict generation and filteredness distinct. A finite-subset family plus its full union defeats the converse. On p.93 count the arrows, since the domain image of the finite injections into an uncountable set is countable. Keep the index bound in the glossary and the prime on p.97. An ordinal interval refutes the same-rank test. The larger-rank comparison is uniform precisely under the cofinal-family bound. For SGA 4 I 9.18(a) restrict the necessary Hom test to diagrams in C, as in 8.7.5(a). The singleton top object refutes the stronger reading. Part (b) is unchanged.
* In the powers filtration of Dwyer and Palmieri Lemma 4.1 p.420 use the ring for the union with the new index. The printed first factor fails at the last exponent. The corrected module is free over the added factor and gives both endpoints. For the new spectral argument test actual scalar maps, permit empty blocks and discard finitely many overflow stages only on passing to a tail. Coefficient vectors retain cancellations. Successive products and height descent have a method precedent in Bass. In the space question adjoining free unique roots fails by the Prüfer retract in first homology. Neither universal problem is settled."""
msg="""SERIES_BOOK_VI_C2 • 11 December 2026 • scheduled checkpoint 04

INCOMPLETE. Messages 001–006 taken in. The three-hour review found movement. B has 2,508 determinate entries, 18 open or partial, 2,097 still to examine and 46 of 106 ideas placed. The two editions now have 1,804 and 1,825 pages. The checker still reports six inventory field failures. A remains unopened.

## New adjudications by inventory ID

"""+summary+"""

DECISIONS.tsv in records/C2_production37 gives the exact associated source IDs and caveats. The added ideas are R26, R28, R29, T33, R59. B-00018 is reclassified as known. B-02566, B-03154 and B-03181 already had decisions. B-01681 now includes the Moore-probe reduction and agreement on the quotient telescopes, 29.23–28. See STATEMENTS.tsv for all 28 numbered additions and pages, and C2_XIII/ADJUDICATIONS.tsv for the exact XIII family.

## Corrections and tests

"""+errors+"""

## What could help

A theorem supplying small subfamilies inside the two intrinsic classes on XIII, pp.17–21, or a counterexample satisfying both polar bounds would bear on the five new open entries. For F.14 an image-closure result on the finite Moore-probe quotients at par:f14-closed-gate would suffice. For the cover in §32.18 a realization of the required acyclic cover or an obstruction remains useful. Message 006 supplies both Agent C check files and companion records. Their reconciliation continues after this cut. The external requests identified in 005 remain useful. No request for the lost power.tex is outstanding. Work continues independently.
"""
p=R/'SERIES_BOOK_VI_C2_checkpoint_04_out.md';p.write_text(msg)
v=[]
for stem,edition in [('TOME','CC0'),('TOME_WITH_HIS_TEXT','READER')]:
 j=json.loads((D/(stem+'.json')).read_text());assert not any(j[k]for k in ['bad_log','overfull','violations','missing_labels','no_text'])
 v.append(dict(checkpoint='SERIES_BOOK_VI_C2_checkpoint_04.zip',edition=edition,review=D.name,sha256=j['sha256'],pages=j['pages'],lines=j['lines'],sheets=len(j['images']),manifest=stem+'.json',receipt='VISUAL_'+edition+'.md'if(D/('VISUAL_'+edition+'.md')).exists()else'pending'))
write(D/'REVIEW_LOCATOR.tsv',v)
report="""## Tome B · progress review 1 and checkpoint 04

State at """+now+""". Reconciled through incoming 005. The checkpoint has 214 additional index outcomes, 209 determinate and five open, and five additional ideas since 03. Their precise IDs and findings are below. For this run the review compares against checkpoint 41. See PROGRESS_LEDGER.md, records/C2_review01 and records/C2_production37. There are 1,599 numbered results, 82 tier a and 1,517 tier d. The 9,206 check events include historical checks, distinct methods and repeated controls. They are not independent human reviews. There are 1,912 provenance rows, 326 method rows (318 human-source and eight project entries), 149 reading flags, 546 bibliography entries and 461 results-library links. Added a reader passage at 157-4 scan 056, lines 8–22. Superseded images and PDFs of production36 and 36b are in checkpoint 03. Their receipts remain here.

### Production 37

Pass 31 ran before bibliography refresh. In pass 32 BibTeX's twenty-seventh identical author/year suffix produced an unbalanced label for StacksYoneda. The Ext record now uses its actual access date. Regenerated the bibliography and ran passes 33–35. No overfull boxes or missing characters in either initial log or either final log. No unresolved references or missing chapter labels in either final build. No line beyond the four-point supplementary edge probe. These summaries are distinct from visual review. The current review has 95,113 and 96,309 lines. Its image manifests and receipts are under records/C2_production37. Only signed image inspections count. Receipt state at this writing is """+', '.join(x['edition']+' '+x['receipt']for x in v)+""". The six remaining checker messages are the five fields empty in 2,157 rows and the reason empty in 2,151. QUOTE_CANDIDATES.tsv is checked separately.

"""+msg
put(B/'REPORT.md',report)
put(B/'README.md','## C2 checkpoint 04 · 11 December 2026\n\nINCOMPLETE. Resume Tome B at 2,508 determinate, 18 open and 2,097 pending, with 46 of 106 ideas placed. Chapter 36 and Chapters 29 and 32 additions in production 37. Review 1 positive, next review 17:01:05 UTC. Next checkpoint 16:46:05 UTC. See PROGRESS_LEDGER.md, REPORT.md and records/C2_production37. No Tome A work yet.',True)
put(B/'TOME_PLAN.md','## Chapter 36 · Lifting, diagrams and size\n\nSee records/C2_XIII/ADJUDICATIONS.tsv and records/C2_production37/DECISIONS.tsv. The powerset and successor comparisons resolve the last larger-rank claim with a sharp uniform criterion. Five recognition entries remain open in the final section. Next address the countable-colimit reading of XIII p.29, verify its downstream consequences and continue the unplaced XIV claims. Continue testing the open spectral obstruction.')
put(B/'BUILD.md','## Production 37\n\nUse the current source. The c2_ch36, c2_revision36, c2_supp36, c2_bib37, c2_lrv36, c2_sga36 and register migrations are historical and must not be replayed on this state. From the working root use bash b/code/c2_final37.sh 31 bib 33 34 35 in a fresh restoration. Run python b/code/build_statement_status.py and bash b/code/c2_done.sh C2_production37 461. Review the individual logs and fresh output manifests. Do not reuse receipts for a changed PDF.')
put(B/'NOTATION.md',r'''## Chapter 36

The lower star is \(r\), right lifting against a class, and the upper star is \(l\). The tilde is \(lr\), the bar \(rl\). \(P,Q\) are the intrinsic cofibrations and fibrations, \(L,U\) the couniversal and universal weak arrows. \(TC,TF\) are designated, before completion. Subscripts d and g refer to right and left homotopies. Diagrams are presheaves. Large over \(\pi\) means any family of at most \(\pi\) elements has a bound, including the empty family. The rank in presentability notation is \(\pi^+\). See the definitions in the chapter for the ambient and restricted interpretations. In 29.25–28 the finite blocks use \(t_n\) for their top exponent and \(L_n\) for pending indices, unrelated to the earlier tower kernels.''')
put(B/'DECISIVE_STEPS.md',"""## Chapters 29 and 36 · tests that distinguish the hypotheses

The Brown–Peterson obstruction uses the actual product on a class. A test of supports alone can miss cancellation. For the converse, retaining all previous layers allows arbitrary delays until the first exponent below the top. Restrict the degree bound to one regraded summand. The last-use comparison must kill a kernel class at a finite stage even for unbounded delays. See C2_BP_BLIND/COMPARISON.md and the independent calculations there and in C2_F14_NEXT.

At 36.4 extending all labels needs only injectivity of components. The endpoint distance exceeds the proposed path length. At 36.5–8 a lift survives retraction even when membership does not. The two-element omitted fibre, parity and seven versus nine graph pairs test three distinct failures. For finite diagrams the corresponding leg matters. On 51 posets the tests check 30,795 maps and 8,656 relative comparisons. Pointwise tests alone gave 872 failures of the matching test. In the bounded adjoint calculation the periodic Ext groups must be nonzero in arbitrarily high degrees. For ranks, insertion of a new apex prevents unwanted endomorphisms. All earlier equations must hold at a limit. The independent tests in C2_XIII_SHIFT include 393,216 comparisons and 2,816 failed controls with a limit equation removed. The singleton index forces cofinality in the large-subset example. Finite tests check the equations only. The cardinal proof is in 36.24 and par:xiii-sharp.""")
print(v)
