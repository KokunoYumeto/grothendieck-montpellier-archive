from c2_ch36 import *
from c2_labels import aux_labels
import shutil
R=Path('run');D=A/'C2_production41b';old=A/'C2_production40b';draft=A/'C2_production41'
inv,ev,pr,lit,ti,mc,links,fl=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS','READING_FLAGS')
chapter=(B/'chapters/40_mono.tex').read_text()
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=len(ts)-len(pending)-len(op)
oldids={x['source_id']for x in read(old/'AWAITING.tsv')};changes=[x for x in ts if x['source_id']in oldids and x['status']]
act=[x for x in ideas if x['source_id']in set()]
assert (len(ts),len(ideas),len(changes),len(act),done,len(op),len(pending))==(4623,106,34,0,2705,18,1900)
for k,a0 in [('AWAITING',pending),('OPEN',op),('IDEAS_PENDING',[x for x in ideas if not x['status']]),('DECISIONS',changes),('NEW_EVENTS',ev[9887:]),('NEW_METHODS',mc[555:]),('NEW_PROVENANCE',pr[2090:]),('FLAGS_ADDED',fl[201:])]:write(D/(k+'.tsv'),a0)
ed=[aux_labels((B/(t+'.aux')).read_text()) for t in ['TOME','TOME_WITH_HIS_TEXT']]
pairs=[]
for x in changes+act:
 if x['printed_label']=='not printed':continue
 assert x['statement']in chapter,x['row_id']
 for lab in x['printed_components'].split('; '):assert all(lab in v for v in ed),(x['row_id'],lab)
for x in inv[-15:]:
 assert x['statement']in chapter
 k=x['printed_label'];u,v=(a[k]for a in ed)
 assert u[0]==v[0] and u[0]==x['place'].split(', ')[-1],(k,u,v)
 pairs.append(dict(number=u[0],label=k,CC0=u[1],reader=v[1],title=x['source_title']))
write(D/'STATEMENTS.tsv',pairs)
def put(p,block,first=False):
 p=Path(p);old=p.read_text() if p.exists()else''
 marker='<!-- C2 07 final tables -->'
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
for root in [draft,D]:
 v=[]
 for stem,edition in [('TOME','CC0'),('TOME_WITH_HIS_TEXT','READER')]:
  file=root/(stem+'.json')
  if not file.exists():continue
  j=json.loads(file.read_text());assert (not j['bad_log'] or (root==draft and j['bad_log']==['LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.'])) and not any(j[k]for k in ['overfull','violations','missing_labels','no_text']),j['bad_log'][:5]
  assert digest(root/(stem+'.pdf'))==j['sha256']
  if root==D:assert digest(B/(stem+'.pdf'))==j['sha256']
  assert all(digest(root/im['file'])==im['sha256']for im in j['images'])
  v.append(dict(checkpoint='SERIES_BOOK_VI_C2_checkpoint_07.zip',edition=edition,review=root.name,sha256=j['sha256'],pages=j['pages'],lines=j['lines'],sheets=len(j['images']),manifest=stem+'.json',receipt='VISUAL_'+edition+'.md'if(root/('VISUAL_'+edition+'.md')).exists()else('machine review only'if root==draft else'pending')))
 if v:write(root/'REVIEW_LOCATOR.tsv',v)
 print(root,v)
assert len(v)==2
q=R/'SERIES_BOOK_VI_C2_checkpoint_07_out.md'
a=q.read_text().split('## Update through Chapter 40')[0].strip()
a=a.split('The request at point 06')[0].strip()
if 'INCOMPLETE. Messages 001–008' not in a:a=a.replace('INCOMPLETE. Through Chapter 39, messages 001–007 taken in.', 'INCOMPLETE. Messages 001–008 taken in. The total through Chapter 40 is 2,705 determinate entries, 18 open or partial and 1,900 pending. The first block gives the intermediate Chapter 39 count.')

msg="""## Update through Chapter 40

INCOMPLETE. This is the state at point 07. Add 34 decisions to the preceding Chapter 39 figures. Total change since checkpoint 06 is 81 more determinate entries and T34, bringing Tome B to 2,705 determinate, 18 open or partial and 1,900 pending. 50 of 106 ideas placed. Messages 001–008 taken in. All 25 source hashes in 008 agree. Eleven programs rerun, all with byte-exact matches. The seventh also prints a set in the opposite order on some seeds. All six seed tests agree as sets. B21, B23, B27 and B29 are linked in records/C2_008. No change of decision. Tome A unopened. The final numbered tier census for this point is (a) 88, (b) 0, (c) 0, (d) 1,567. No tier (c) entry is stated in a human text we hold or can open. There are no tier (c) searches to list. No entry's human provenance rests on AI material. Project work is credited separately. The inherited credit audit remains in progress.

"""+summary+"""

See records/C2_production41b/DECISIONS.tsv for the additional identifiers and reasons. B-03380 uses the last intersection step of Chapter 39 too. The page 85 localizer question B-03387 remains separate. The plain intersection question on that page has a negative answer even in Cat with two out of three, by 40.15. The generator adding a discrete point passes the distinct-pair test, its self-pushout fails it. With object injections use the bicyclic monoid and the core test.

* XV pp.76–84. The labels 5.1 and 5.1.1 refer to 6.1 and 6.1.1 in the later argument. Bound the index ordinal on p.80. Take a directed subset of J on p.82. The withdrawn argument uses a constant large codomain on p.83. Even the colimit of proper subsets can be the identity. In directed multigraphs require all edges with old target to be old. Arbitrary filtered recognition and both lifting polars hold, but no small family suffices. Test a complete graph beyond the bound, or a star with old leaves. A new edge with old source and new target distinguishes amalgamation from composition. Loopless summands distinguish composition from lifting. The earlier negative comments on the attempted proof stand. The general assertion itself is false. For pure maps use the two right vertices with more old neighbours than allowed at birth.
* XV pp.86–98. Use the common target B for intersections. Distinguish the two formulas numbered 7.2.5. For cancellation on p.96 read (7.1.4)(b). Effective unions in a fixed object do not ensure arbitrary pushouts preserve monos. A reflected pair collapses two points. The class-sized extension claim needs a size condition, as shown by labelled ordinal extensions. The two obstructions in B27 agree with the permutation and idempotent controls. Count the intersection among the bounded objects in the weak case. With solution sets it may be necessary to alternate as far as the regular ordinal. The graph control has twelve consecutive unsuccessful stages.
* External comparisons. For Cisinski 2002 Lemma 1.27(c), take both subobjects in Y as in its proof and the 2006 version. In Beke's 17 September 2000 author copy, Proposition 1.12 needs pushout stability for the reverse inclusion. Compare Lieberman, Positselski, Rosický and Vasey, Example 4.1 with the two different conventions for effective unions. For Cox, Kamsma and Rosický, arXiv:2606.11030v1 only, Corollary 5.5 needs the effective-square accessibility of Lemma 5.16. The explicit language bound of Corollary 3.4 and Proposition 3.7 fails for the cellular class generated by adjoining ℵ₁ points in sets. The smaller cells are invertible. The eventual conclusion is distinct. These issues are stated here to delimit the external comparisons.

The request for agent b programs is closed. The three outstanding external pages of 005 remain useful. If a later version or author correction of arXiv:2606.11030v1 is available to you, please supply the affected pages on the two cardinal bounds. Only version 1 was found here.
"""
q.write_text(a+'\n\n'+msg)
ledger="""## C2 checkpoint 07 · 11 December 2026

Both editions through Chapter 40. The 18:01:05 UTC review already counts these 34 additional determinate rows, 81 since point 06 including Chapter 39. Totals 2,705 determinate, 18 open or partial, 1,900 still to examine and 50 of 106 ideas placed. Current changes and physical review records in TOME_VI_B/records/C2_production41b, the preceding chapter in C2_production40b. The review counts no preparation. The work on B-03387 in progress is outside these decisions. Message 008 supplied all other agent b check programs. Twenty-five digests match, eleven original programs rerun, including B21 and B27. See TOME_VI_B/records/C2_008 for the set-order qualification and the four supplemental events. No more scripts are requested. No work on Tome A. The next hourly review and scheduled checkpoint 08 fall at 19:01:05 UTC. TOME_VI_B/records/C2_RESOURCES.log records the heavy steps and saves by time."""
for root in [B,R]:put(root/'PROGRESS_LEDGER.md',ledger.replace('TOME_VI_B/','')if root==B else ledger)
pages=' and '.join(f"{x['pages']:,}" for x in v)
lines=' and '.join(f"{x['lines']:,}" for x in v)
intro="""## C2 checkpoint 07 · INCOMPLETE · Tome B through Chapter 40

Join the parts in order to obtain one archive. The two editions have """+pages+""" pages. C2_production41b holds the latest PDF review. This point includes the earlier 40, 40b and 41 review materials too. Continue from the 18:01:05 UTC review with B-03387, its class and generation questions, then XV pp.99 onward. The earlier figures below are historical. No Tome A material opened."""
for root in [R,B]:put(root/'README.md',intro,True)
report="""INCOMPLETE

## Point 07 · through Chapter 40

Passes 51–53 gave zero overflows in both editions. The two test builds of pass 53 are reviewed automatically in C2_production41. After the corrections of attribution, notation and the two-object quotient map, passes 54–56 have zero overflows. Both final logs are clear of missing characters, undefined or changing references. The two page counts are """+pages+""". Across """+lines+""" lines there are no margin violations at the recorded tolerance, missing chapter labels or blank pages. C2_production41b contains the final inspection with the samples, limitations and coverage stated in the two receipts. The earlier spacing issue in StacksInd05PW has been corrected. The reviewers found no clipping or overlap. All pages were inspected in overview, with 100 and 104 pages enlarged respectively, including all of Chapter 40. The CC0 reader records the one-word ending, the ambiguous backward reference in 40.3, apparent duplicate entries 157–158 and missing spaces in entries 51, 363 and 392. Both Chapter 40 comparisons are recorded in C2_XV40/REVIEW.md and the named gate files. The latter include the limitations of the same-model checks.

1,655 numbered statements and two open paragraphs with 88 known entries, 738 refinements and 831 project entries. There are 10,064 check events, 2,144 provenance rows, 629 method records, 209 flagged readings, 582 bibliography records, and 464 current links. No expert review recorded. Official remaining diagnostics at this point concern 1,956 missing records for five fields and 1,952 missing individual reasons. See C2_production41b/tome_done.out. No claim of completion. Tables for Chapter 39 and 40 are consecutive change sets. The main inventory is cumulative.

"""+msg
put(B/'REPORT.md',report,True)
put(B/'TOME_PLAN.md','## XV, §§6–7\n\nChapter 40 covers 34 further index entries, including B-02603–B-02606. See records/C2_production41b/DECISIONS.tsv. For B-03387 combine 40.15 with the pending analysis of the intrinsic classes in Chapter 41. Then continue with §§7–8 and retain the open entries.')
put(B/'NOTATION.md','## Chapter 40\n\nA graph has sets of vertices and edges. Parallel edges and loops are allowed. The old part of a mono means its image. A cell denotes an attachment by pushout. Retracts are taken separately. For the powers of a monoid generator and the permutation tests composition acts on the rightmost input first.')
put(B/'BUILD.md','## Production 41 and 41b\n\nThe Chapter 40 assembly, print, candidate import and notes have been applied. Do not replay. The source of record is chapters/40_mono.tex, including the changes from c2_40_finish and removal of two internal identifiers from the attribution dated 27 November. The 41b command used passes 54 bib 55 56. Choose an unused review directory on the next build. Recompute the status, comparison and official check. Source materials in temporary directories are excluded. Review locator files for 40, 40b, 41 and 41b identify point 07.')
put(B/'OPEN_DECISIONS.md','## Chapter 40\n\nEight contextual readings added in XV. The two numbering systems are preserved for identification. The variable fix in the earlier human source has been checked against its own proof and later book. The scope of the two objections to the modern cardinal bounds is version 1. The intrinsic classes on p.85 require separate proofs. See records/C2_XV41 for preliminary arguments. Message 008 closes the remaining agent b script requests. See C2_008.')
put(B/'DECISIVE_STEPS.md','## Chapter 40\n\n'+(A/'C2_XV40/REVIEW.md').read_text().split('## What the comparisons test')[1].split('The initial application')[0].strip())
print('current records',len(ev),len(pr),len(mc),len(ti),len(lit),len(links))
