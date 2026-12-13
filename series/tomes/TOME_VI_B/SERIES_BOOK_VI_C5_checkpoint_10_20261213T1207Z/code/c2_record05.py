from c2_ch36 import *
from c2_labels import aux_labels
import shutil
R=Path('run');D=A/'C2_production38b';old=A/'C2_production37';draft=A/'C2_production38'
inv,ev,pr,lit,ti,mc,links,fl=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS','READING_FLAGS')
def annotation(t):return t.replace('10 November 2026, XIV p.3, cube argument','10 November 2026, XIV p.3, cube argument and p.6, converse Hom test').replace('Reversing the order of pasting gives the fourth-component assertion from the first three rules.','Reversing pasting gives the fourth-component assertion. The commentary also evaluates on the source corner for the converse Hom test.')
for v in [mc,pr,ev]:
 for x in v:
  for field,text in x.items():x[field]=annotation(text)
for x in pr[1912:1959]:
 name=x['statement'];k=name.rsplit('[',1)[-1].rstrip(']')
 if 'xiv-'in k:
  where='GATES_R.md' if k in ['prop:xiv-paste','thm:xiv-discrete','par:xiv-replacement'] else 'GATES_CC.md'
  worker='blind37'if where=='GATES_R.md'else'coherent37'
  if 'Additional' not in x['checked_by']:x['checked_by']+=' / Additional chapter checks by '+worker+', scope in records/C2_XIV/'+where
 if k=='thm:xiii-countable' and (A/'C2_Q_MORE/GATES.md').exists() and 'Additional' not in x['checked_by']:
  x['checked_by']+=' / Additional chapter check by blind31, scope in records/C2_Q_MORE/GATES.md'
for rows,nm in [(pr,'PROVENANCE'),(ev,'CHECK_EVENTS'),(mc,'METHOD_CREDITS')]:
 write(B/(nm+'.tsv'),rows)
 path=A/'C2_XIV'/('INSERTED_'+nm+'.tsv');path.write_text(annotation(path.read_text()))
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=len(ts)-len(pending)-len(op)
oldids={x['source_id']for x in read(old/'AWAITING.tsv')};changes=[x for x in ts if x['source_id']in oldids and x['status']]
act=[x for x in ideas if x['source_id']in {'T26','T27'}]
assert (len(ts),len(ideas),len(changes),len(act),done,len(op),len(pending))==(4623,106,63,2,2571,18,2034)
for k,a0 in [('AWAITING',pending),('OPEN',op),('IDEAS_PENDING',[x for x in ideas if not x['status']]),('DECISIONS',changes),('IDEAS_ADDED',act),('NEW_EVENTS',ev[9206:]),('NEW_METHODS',mc[326:]),('NEW_PROVENANCE',pr[1912:]),('FLAGS_ADDED',fl[149:])]:write(D/(k+'.tsv'),a0)
ed=[aux_labels((B/(t+'.aux')).read_text()) for t in ['TOME','TOME_WITH_HIS_TEXT']]
pairs=[]
for x in changes+act:
 if x['printed_label']=='not printed':continue
 for lab in x['printed_components'].split('; '):assert all(lab in v for v in ed),(x['row_id'],lab)
for x in inv[-10:]:
 k=x['printed_label'];u,v=(a[k]for a in ed)
 assert u[0]==v[0] and u[0]==x['place'].split(', ')[-1],(k,u,v)
 pairs.append(dict(number=u[0],label=k,CC0=u[1],reader=v[1],title=x['source_title']))
write(D/'STATEMENTS.tsv',pairs)
def put(p,block,first=False):
 p=Path(p);old=p.read_text() if p.exists()else''
 marker='<!-- C2 05 -->'
 p.write_text(block.strip()+'\n\n'+marker+'\n\n'+old.split(marker)[-1].lstrip()if first else old.split(marker)[0].rstrip()+'\n\n'+marker+'\n\n'+block.strip()+'\n')
def ids(rows):
 ns=sorted(int(x['row_id'][2:])for x in rows);runs=[]
 for n in ns:
  if runs and runs[-1][1]+1==n:runs[-1][1]=n
  else:runs.append([n,n])
 return ', '.join('B-%05d'%a+('–B-%05d'%b if b!=a else '') for a,b in runs)
def group(x):
 s=x['status']
 return 'Nonmathematical records' if s.startswith('not printed')else 'Corrected or refuted source assertions' if s.startswith('false')else 'Known and cited' if s.startswith('known')else 'Proved or verified at the stated scope'
summary='\n'.join('* '+g+' — '+ids([x for x in changes if group(x)==g])+'.' for g in sorted(set(map(group,changes))))
print(summary)
msg="""SERIES_BOOK_VI_C2 • 11 December 2026 • checkpoint 05

INCOMPLETE. Incoming 001–006 taken in. Message 006 supplied seven companion files for SA32 agent c. All hashes and all 234 + 42 scalar results match new computations. Of 122 direct links, 50 already had decisions, 34 now have decisions and 38 remain for individual work. See C2_006/CROSSWALK.tsv. Tome B has 2,571 determinate entries, 18 open or partial and 2,034 awaiting examination. 48 of 106 ideas are placed. Tome A remains unopened.

## Decisions since 04

"""+summary+"""

These are the inventory IDs. The corresponding source identifiers and individual tests are in records/C2_production38b/DECISIONS.tsv. T26 and T27 are placed. B-02571 and B-03177 gain the countable version, 36.25. The nine numbered statements of Chapter 37 and all page numbers are in STATEMENTS.tsv. The negative statements in the later audit correctly describe failures of the earlier positive assertions. The refutations refer to those earlier assertions.

## Corrections and falsification tests

* XIII p.29. The finite parity obstruction uses Meier’s reduced-class test, crediting discussion with Szumiło. With countable sums or countable products weak maps are saturated in Quillen’s original convention. A shift is both weak by the path test and a cofibration by a single pushout. The truncated shift fails the extension test. Testing only over zero works additively but fails for the pointed family example. In Rădulescu-Banu Definition 7.2.6 and Theorem 7.2.7 use identity on the smaller object of the split pair.
* XIV pp.1–8. Read the second leg on scan 117 as p₂. The three-face assertion is Grothendieck’s own margin, reproduced on p.3 n.1. The count on 110 is unsettled. The edge comparison of 112 can fail to be an isomorphism. A monic leg suffices for uniqueness. Without products, Tull's group and sign quotients admit distinct lifts. Composition survives passage to ordinary diagrams. Cancellation, (5b) and Proposition 1 fail by the editors’ loop example. The C₂ comparison is constant on two points. In the chain test transport gives minus one, with the wrong sign failing the differential equation. The two recognition assertions hold exactly for 0-truncated mapping spaces. Additivity fails on discrete abelian groups. Read quillénisable on 124 with the uniform qualification cancelled. The missing SM7 condition in the Quillen retypesetting is supplied explicitly by Hovey Lemma 4.2.2.
* XV p.3. The first map must be indexed by the original input f. The successor applies the first step to the current right factor, as checked by domains and (1.14). At a limit use the colimit in the slice. The contextual and spelling readings, including the four reused typescripts, are in C2_Q_BLIND/reading/FINDINGS.tsv.
* 157-2 scans 338, 340, 354. Glue at one joint numbered n, type the composite by both words and preserve order under reversal. Two one-edge paths have three vertices. On 157-4 scan 335 the first comparison is weakest. Boolean implications admit sixteen assignments, without a categorical realization claim. A connected double cover with two-point fibres disproves the factorization converse. The bare minimum is filtered closed. Order pairs componentwise, since the other order admits 513 extra comparisons. On scan 358 transport a chosen representative forward from a stage. Closed cofinal intersection needs increasing suprema.
* XVI. Reverse gluing fails on the two-cone test. The full list is incompatible with the stated containment. The subdivision triangle has 456 reverse maps, all of degree zero. Accessibility alone fails to give right properness by integral homology. The arrow with fixed endpoints fails in the two-element chain. Arbitrary relative categories need not admit the indicated decomposition. A constant presheaf integral uses the opposite category. The empty-source and two cover counterexamples differ. The fork has no common successor and invalidates the unrestricted low-truncation corollary. Further qualifications and tests are in C2_006/COMPARISON.md.

## Material that would help

Please supply SA32 agent b, 27 November 2026, code/ninth_checks.py and ninth_checks_output.txt referenced at B18, if available. I independently reconstructed the four naturality equations. The original agent c computation programs corresponding to c2_computations_output.json and c4_computations_output.json would allow direct comparison with the new implementations. The requests for a small selection theorem inside the intrinsic classes of XIII pp.17–21 and for closed image on the Moore-probe quotients of F.14 remain active. Work continues independently.
"""
(R/'SERIES_BOOK_VI_C2_checkpoint_05_out.md').write_text(msg)
for root in [draft,D]:
 v=[]
 for stem,edition in [('TOME','CC0'),('TOME_WITH_HIS_TEXT','READER')]:
  file=root/(stem+'.json')
  if not file.exists():continue
  j=json.loads(file.read_text());assert not any(j[k]for k in ['bad_log','overfull','violations','missing_labels','no_text']),j['bad_log'][:5]
  assert digest(root/(stem+'.pdf'))==j['sha256']
  if root==D:assert digest(B/(stem+'.pdf'))==j['sha256']
  assert all(digest(root/im['file'])==im['sha256']for im in j['images'])
  v.append(dict(checkpoint='SERIES_BOOK_VI_C2_checkpoint_05.zip',edition=edition,review=root.name,sha256=j['sha256'],pages=j['pages'],lines=j['lines'],sheets=len(j['images']),manifest=stem+'.json',receipt='VISUAL_'+edition+'.md'if(root/('VISUAL_'+edition+'.md')).exists()else'pending'))
 if v:write(root/'REVIEW_LOCATOR.tsv',v)
 print(root,v)
ledger="""## Checkpoint 05 · 11 December 2026

This is the checkpoint ledger, between reviews. At review 1 there were 2,508 determinate index entries, 18 open or partial and 2,097 pending. Now there are 2,571, 18 and 2,034. T26 and T27 bring the placed ideas to 48 of 106. See TOME_VI_B/records/C2_production38b for 63 entries decided, the open and pending rows, and the ten added numbered statements. Chapter 37 and the countable supplement in Chapter 36 are integrated. The movement review is due at 17:01:05 UTC.

Message 006 has been reconciled in TOME_VI_B/records/C2_006. Of the 122 direct links 38 are still pending with precise reasons. The current scope includes the earlier corrections in 001–005. The 276 matching scalar values came from new programs after the historical outputs had been read. No original program was supplied in 006. The corresponding documentary evidence, the earlier mathematical registers and the new events have separate records. The central reasons supersede repeated working rationales for associated claims. Resources at each intensive step are in TOME_VI_B/records/C2_RESOURCES.log, incorporated here with their dates.
"""
for root in [B,R]:put(root/'PROGRESS_LEDGER.md',ledger.replace('TOME_VI_B/','')if root==B else ledger)
intro="""## C2 checkpoint 05 · INCOMPLETE

Join all binary parts of checkpoint 05 in ascending order, then extract the single ZIP. Continue Tome B first. The two current editions have 1,827 and 1,848 pages through Chapter 37. The report, ledger, inventory and production38b records give the live state. Production38 and 38b review images are in this point. Superseded production37 images are in 04. Earlier counts below are historical. Next review at 17:01:05 UTC. Next checkpoint at 17:31:05 UTC. Tome A is still unopened."""
for root in [R,B]:put(root/'README.md',intro,True)
report="""## Production 38 and 38b · 11 December 2026

Both editions use the same main source. Passes 36–38 included the bibliography refresh. Pass 39 identifies the author of the marginal three-face assertion explicitly. The source, labels, log and PDF receipts are under records/C2_production38 and records/C2_production38b. The first visual pass covers the entire page sequence at thumbnail scale and 58 and 61 distinct enlarged pages respectively. The CC0 edition has a one-word continuation on physical page 854. The delta check uses equal rendered images where available. Current receipt status at this writing is """+', '.join(z['edition']+' '+z['receipt']for z in v)+""". Verification of line ends and log diagnostics is separate from inspection of page images.

The 1,609 numbered statements comprise 83 tier a and 1,526 tier d records. There are """+f"{len(ev):,}"+""" events including historical records, 1,988 human provenance rows, 418 method entries including earlier AI contributions, 169 reading flags, 556 bibliography records and 464 current results-library links. The new links are 573.12, 573.19 and 573.20. The expanded edition contains the comparison of ordinary and coherent diagrams at 157-4 scan 118, lines 5–9. These counts do not certify the inherited credits. Older entries with mixed human and project fields and legacy role names still need reconciliation before final release. The six checker diagnostics concern 2,092 rows lacking five fields and 2,088 lacking reasons. A provisional seventh warning on repeated rationales for four accessibility statements was resolved with their separate mathematical arguments.

"""+msg
put(B/'REPORT.md',report)
put(B/'TOME_PLAN.md','## XIV and the transition to XV\n\nThe text places T26–T27. Continue with the first-step and transfinite factorization claims in 157-4 XV. Also retain the 38 deferred 006 links, the earlier thirteen open or partial rows and five intrinsic selection problems. See records/C2_production38b/OPEN.tsv and AWAITING.tsv.')
put(B/'BUILD.md','## Production 38 and 38b\n\nThe admission scripts c2_37_count, c2_37_ch, c2_37_add, c2_38_align, c2_38_note and the three C2_006 insertions are historical. Do not replay. On restoration, for a fresh build use a fresh output record directory in a copy of code/c2_final38b.sh, with arguments 40 bib 41 42. Then python b/code/build_statement_status.py and bash b/code/c2_done.sh NAME 464, from a working root with b pointing to the tome and input/B to the supplied material. Recompute image receipts for any changed PDF.')
put(B/'DECISIVE_STEPS.md',r"""## Sections 36.25 and 37

For the countable theorem the shift is an ordinary pushout of one copy, before it is known to be weak. The two evaluations provide the weak test. The separate relative cylinder and extension arguments check it again. The merged-tail control fails the free extension property. The finite obstruction is a two-dimensional object retracting onto a line. Testing at the zero base alone misses the pointed family obstruction. See C2_Q_MORE/REVIEW.md.

For 37.3 the kernel pair and a variable test object independently turn weak universality into uniqueness along a monomorphism. The graph proof uses just two products. Dropping them allows two distinct lifts in the sign category. The general test of 41,050 rectangles includes 574 cones with nonunique lifts, with the terminal family checked separately. The four naturality equations in the translation example fail for zero components. For 37.8 the diagonal test and the graph at a chosen map both detect the based loop space. In a discrete enrichment taking components preserves the pullback. With two points in the fibre the constant comparison is not an equivalence. In the independent chain calculation the incorrect sign gives a nonzero composite with the differential over the integers, including when characteristic two would mask the error. See C2_XIV/REVIEW.md and C2_Q_MORE/CONTROLS.txt.""")
put(B/'NOTATION.md',r"""## Chapter 37

\(Z(u)\) denotes the fibre over zero. A mark on an ordinary square concerns existence of a coherent realization. For a chosen coherent square the unit \(Q\to j_*j^*Q\) is tested instead. \(M_T(Y)\) denotes a derived space of maps from \(T\) to \(Y\). Complexes are cohomological with \(V[r]^n=V^{n+r}\) and sign \((-1)^r\).""")
put(B/'OPEN_DECISIONS.md','## Scope and records at point 05\n\nThe uniform word at XIV 8 is cancelled. The weaker editor reading is supported by the cross-reference, and the strengthened hypothesis is separately tested. Keep both. Parity and the shift have different size assumptions. The method records for 37.3 assign the monic case to the November commentary. C2_006/integrate.py and C2_Q_BLIND/reading contain candidate text and proposed rows. The main registers incorporate the individualized reasons, actual TeX and amended attributions. Original computation programs for B18 and the C2/C4 companion outputs are still requested. No availability of these files is presumed. Older mixed-source fields in the inherited provenance file are an outstanding final reconciliation issue.')
