from c2_ch36 import *
from c2_labels import aux_labels
import shutil
R=Path('run');D=A/'C2_production46b';old=A/'C2_production45';draft=A/'C2_production46';D.mkdir(exist_ok=True)
inv,ev,pr,lit,ti,mc,links,fl=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS','READING_FLAGS')
chapter='\n'.join((B/'chapters'/p).read_text() for p in ('slices.tex','44_constants.tex','45_descent.tex'))
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=len(ts)-len(pending)-len(op)
oldids={x['source_id']for x in read(old/'AWAITING.tsv')};changes=[x for x in ts if x['source_id']in oldids and x['status']]
act=[x for x in ideas if x['source_id']in {'R35','R36'}]
assert (len(ts),len(ideas),len(changes),len(act),done,len(op),len(pending))==(4623,106,98,2,2859,18,1746)
for k,a0 in [('AWAITING',pending),('OPEN',op),('IDEAS_PENDING',[x for x in ideas if not x['status']]),('DECISIONS',changes),('IDEAS_PLACED',act),('NEW_EVENTS',ev[10270:]),('NEW_METHODS',mc[781:]),('NEW_PROVENANCE',pr[2300:]),('FLAGS_ADDED',fl[251:])]:write(D/(k+'.tsv'),a0)
ed=[aux_labels(((draft if '--preflight' in sys.argv else B)/(t+'.aux')).read_text()) for t in ['TOME','TOME_WITH_HIS_TEXT']]
pairs=[]
for x in changes+act:
 if x['printed_label']=='not printed':continue
 assert x['statement']in chapter,x['row_id']
 for lab in x['printed_components'].split('; '):assert all(lab in v for v in ed),(x['row_id'],lab)
for x in inv[-8:]:
 assert x['statement']in chapter
 k=x['printed_label'];u,v=(a[k]for a in ed)
 assert u[0]==v[0] and u[0]==x['place'].split(', ')[-1],(k,u,v)
 pairs.append(dict(number=u[0],label=k,CC0=u[1],reader=v[1],title=x['source_title']))
write(D/'STATEMENTS.tsv',pairs)
def put(p,block,first=False):
 p=Path(p);old=p.read_text() if p.exists()else''
 marker='<!-- C2 10 final tables -->'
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
if '--preflight' in sys.argv:print(pairs[-1])
for root in ([draft]if '--preflight' in sys.argv else [draft,D]):
 v=[]
 for stem,edition in [('TOME','CC0'),('TOME_WITH_HIS_TEXT','READER')]:
  file=root/(stem+'.json')
  if not file.exists():continue
  j=json.loads(file.read_text());assert (not j['bad_log'] or (root==draft and j['bad_log']==['LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.'])) and not any(j[k]for k in ['overfull','violations','missing_labels','no_text']),j['bad_log'][:5]
  assert digest(root/(stem+'.pdf'))==j['sha256']
  if root==D:assert digest(B/(stem+'.pdf'))==j['sha256']
  assert all(digest(root/im['file'])==im['sha256']for im in j['images'])
  v.append(dict(checkpoint='SERIES_BOOK_VI_C2_checkpoint_10.zip',edition=edition,review=root.name,sha256=j['sha256'],pages=j['pages'],lines=j['lines'],sheets=len(j['images']),manifest=stem+'.json',receipt='VISUAL_'+edition+'.md'if(root/('VISUAL_'+edition+'.md')).exists()else('machine review only'if root==draft else'pending')))
 if v:write(root/'REVIEW_LOCATOR.tsv',v)
 print(root,v)
assert len(v)==2
if '--preflight'in sys.argv:sys.exit()
q=R/'SERIES_BOOK_VI_C2_checkpoint_10_out.md'
assert len(ev)==10411 and len(pr)==2382 and len(mc)==895 and len(ti)==1693 and len(links)==467 and len(fl)==301
assert collections.Counter(x['tier']for x in ti)=={'a':93,'d':1600}
pages=' and '.join(f"{x['pages']:,}" for x in v)
lines=' and '.join(f"{x['lines']:,}" for x in v)
msg=r"""SERIES_BOOK_VI_C2 · checkpoint 10 · 11 December 2026

INCOMPLETE. Messages 001–009 taken in. Tome B has 2,859 determinate entries, 18 open or partial and 1,746 awaiting examination. Ideas R35 and R36 bring the count to 52 of 106. Tome A unopened.

Since point 09 there are 98 new index decisions and eight new numbered results, 44.7 and 45.1–7.

"""+summary+r"""

Identifiers in SA32 are A claims 100081–93, A items 100182–99 and 100201, B items 200840, 843, 847, 849, 851–52, 855, 857, 867–68, 870–74, 876–80, 887–88, 890, 892, 896–903, 905, 907–919 and 921–931 with the same 200 prefix, and C items 300301–02, 304, 307, 309, 312–13, 317 and 320. Exact eid, disposition and supporting passages in TOME_VI_B/records/C2_production46b/DECISIONS.tsv. The 50 textual observations are given individually with their locations, reasons and confidence in FLAGS_ADDED.tsv.

* II §§4–6. Read \(Y'\) in (4.10), the transpose on changing sides, retain both (5.14) numbers, read \(\beta_0(p),\alpha_0(q)\) by (5.17) and use \((i,p)\) for the square. Lifting quantifies over every square, as the continuation recognizes. At (5.20) take the principal lower set after closing the join. Two lines in the binary plane have three points in their union and four in the closed join. For infinite Galois extensions take Krull-closed subgroups. The powers of Frobenius are dense and proper. Composition on the right in (6.2) and closure under unions both fail. Use (6.7), with a fixed target for the transporter. Tests in 12.4–6 include the missing composite on the four-object chain. The last categorical stabilizer on p. 89 consists of isofibrations, by the walking isomorphism. The mixed question B-02297 remains separate.
* XV 10.1. The weakening in note 60 fails even for an ordinary equivalence of finite posets. A sweep of a torus detects a loop that does not extend. Reversal negates all 48 signed triangle coefficients.
* XVI through §3. Do not restore the erased cover hypothesis. One colimit and one limit are involved. Distinguish the two leaves numbered 16, and the Five Lemma from the axiom number 6. Proposition 2.1, the filtered extension and the adjunction lemma 2.6 have different jobs. The countable fence defeats the unqualified comparison on families. In the initial-object word use \(X_{2n-2}\), by strictness after the marked step. Use (5) directly in the empty case. The name on scan 296 is Kenneth Brown. Use the dual of the pullback lemma, and distinguish the question in the margin of scan 302 from the later 4.4.15.
* XVI §4. Split diagrams are contravariant. For the passage from contractible tests to arbitrary homotopy equivalences the relative axiom suffices. Under the absolute hypotheses even filtered closure and strong saturation can fail to give the passage. Add an isolated point to the degree-two test in 45.1. Read the heading as (7), saturation as (1 ter), retracts as (1 bis), and the structure as a category with fibrations. Identities are required to specialize B to C, by a single endpoint. In the factorization require the second map to lie in the class. Restore all six classes in the repeated (4.4.1), contracting the two perfect triples in the second reduction. Use Corollary 4.4.6 and on p. 50 inclusion in intrinsic fibrations, as a discrete pair shows. Separate comparisons in Lemma 4.4.9 do not transfer B. The pentagon and the finite fork give independent tests. The square in Corollary 4.4.10 suffices. Keep the marking of the unit and distinguish the two requirements for the reference class. The cover test and all eighteen conditions reduce to the ordinary or total alternatives even without the extra sequential hypothesis. All finite truncations separate the last arrow to enough fibrations.
* XVI §§5–6. The negative aside on p. 73 fails for both ordinary classes, by Quillen Proposition 3 and Maltsiniotis Proposition 3.2.18 with Remark 3.2.19. The cardinal reference is XVIII 4.13.35–36. Generate the image as a subcategory and include equality witnesses. A common stage need not keep all successful fibres. Alternating stages check the use of continuity. For connected generation retain the component condition, as totality shows. In §6.4 read the ordinary class as the exception. The proposed strictly smaller weak localizer violates minimality.

Numbered source census (a) 93, (b) 0, (c) 0, (d) 1,600. No tier (c) searches to list. No tier (c) entry is stated in a human text we hold or could open. No entry's provenance rests on AI material. The AI records identify contributions and checks. No human certification has been inferred.

Still useful for the comparisons from 005 are Jech chapter 11, Kallel–Karoui at d-nb.info/1328192814/34 and Hochster L10.18.pdf. See OPEN.tsv and the latest review for the other gates.
"""
q.write_text(msg)
ledger="""## C2 checkpoint 10 · 11 December 2026

Tome B through Chapter 45. Messages 001–009. Since point 09, 98 index decisions and two idea placements, 141 check events, 82 provenance entries, 114 method credits, 50 reading flags, eight numbered results. 2,859 determinate entries, 18 open or partial and 1,746 awaiting examination. 52 ideas placed. See TOME_VI_B/records/C2_production46b/ for the inventory deltas, open and awaiting files, exact statements and pages. The last scheduled hourly review is 05. No consecutive reviews without movement. Tome A untouched. Work in progress on the next part of XVI does not enter this census."""
for root in [B,R]:put(root/'PROGRESS_LEDGER.md',ledger.replace('TOME_VI_B/','')if root==B else ledger)
intro="""## C2 checkpoint 10 · INCOMPLETE · Tome B through Chapter 45

Concatenate the numbered parts in order. The editions have """+pages+""" pages. The two PDFs at the top of the tome are current. See C2_production46b for current review and state tables. C2_production46 has the preceding build, including the one-page displacement of 44.7. Images for productions 44 and 45 are in point 09. Start with REPORT.md. The remaining inventory and the work in progress on XVI come next."""
for root in [R,B]:put(root/'README.md',intro,True)
report="""INCOMPLETE

## Point 10 · Chapters 12, 44 and 45

The editions at pass 80 had 1,945 and 1,973 pages. The first link census identified three new results with numbers. The revision adds the three links in Chapter 45 and starts 44.7 explicitly on the new reader page, aligning its reference with the heading. The current editions have """+pages+""" pages, with """+lines+""" extracted lines. Both have zero overfull boxes, missing recorded labels, glyph reports, measured margin exceptions or textless pages. See C2_production46 and C2_production46b for the visual inspection records and exact limits on their coverage. Overview inspection does not verify each glyph.

1,693 numbered results and two open paragraphs. The separate origin totals are 94 known, 756 refining known results and 845 attributed to the project. There are 10,411 check events, 2,382 provenance entries, 895 method credits, 301 reading flags, 596 bibliography entries and 467 links. See records/C2_production46b/tome_done.out for the outstanding inventory check. Further work on simple homotopy, the intersection question and the mixed transporters remains outside the counts.

"""+msg
put(B/'REPORT.md',report,True)
put(B/'TOME_PLAN.md','## Chapters 12, 44 and 45\n\nR35–36 are placed with the duality of II. Counterexample 44.7 completes the finite marking argument. Chapter 45 treats the opening through XVI §6.4 with the earlier treatments in Chapters 7 and 12. Continue with the simple homotopy argument and the intersection in XVI §7, checking prior placements and library numbers.')
put(B/'NOTATION.md',r'''## Chapters 12, 44 and 45

The letter \(R\) for the transpose has reversed arguments. The stabilizer of \(A\) tests output in \(A\), the transporter \(T_W(A)\) tests output in \(W\). At 44.7 a nonzero support records the primes allowed by a face. In Chapter 45 the reference \(W_0\) becomes \(V\). The triple \(\mathrm A,\mathrm B,\mathrm C\) is measured at \(W\) throughout. Use \(\operatorname{Fibf}\) for the old weak test and \(\operatorname{Fib}\) for the intrinsic class. The support of a path is a bound on its nonconstant part and is not among its data.''')
put(B/'BUILD.md','## Productions 46 and 46b\n\nThe changes through c2_45_link3.py, c2_r35_place.py and c2_46_exact.py are applied. Keep the explicit reader break at 44.7. Do not replay the migrations. Passes 75–80 include the bibliography and credit changes. The next passes incorporate the numbered links. Use c2_build.sh with new pass numbers, bibliography and stabilization runs. Code c2_pdf.py records both source label checks and the PDF census. The review locators in each folder point to checkpoint 10.')
put(B/'OPEN_DECISIONS.md','## Point 10\n\nThe two nonnumerical kinds of records in II are distinct. The named suggestion on inseparability has a passage in Chapter 12. The frequency comment is recorded only. A type correction is independent of the darkness of the glyph on scan 213. We distinguish the cover lists in XVI and leave erasures unresolved. The absolute counterexample is proved at the stated hypotheses. Extra tests in the investigative notes have narrower scopes and the recorded alternatives are under further comparison. No open row has been removed.')
put(B/'DECISIVE_STEPS.md','## Chapter 12, §§ on polarity\n\n'+(A/'C2_R35/INDEPENDENT.md').read_text().split('## R35')[1].strip()+'\n\n## Chapter 45\n\n'+(A/'C2_XVI_OPEN/DECISIVE.md').read_text()+'\n\n'+(A/'C2_XVI_CC/COMPARISON.md').read_text().split('## Decisive tests and limits')[-1]+'\n\n'+(A/'C2_XVI_FIB/COMPARISON.md').read_text().split('## Scope and source comparisons')[-1]+'\n\n'+(A/'C2_XVI_LIMITS/DECISIVE.md').read_text())
put(B/'REFEREE.md','## Point 10\n\nSee C2_R35/INDEPENDENT.md, C2_XV44_CONST_BLIND/SECOND.md, C2_XVI_OPEN/COORDINATOR.md, INDEPENDENT.md, BASE_OTHER.md and FILTERED_COMPARISON.md and the comparisons for SUMS, CC, FIB and LIMITS. These comparisons separate the earlier hints from independent work. The check changed the invocation of the relative result in 45.2, clarified the path convention and added the subcategory generation step in 45.5. All are project checks.')
put(B/'GATES.md',(A/'C2_XVI_OPEN/ADMISSION.md').read_text())
print('current records',len(ev),len(pr),len(mc),len(ti),len(lit),len(links))
