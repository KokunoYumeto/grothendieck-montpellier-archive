from c2_ch36 import *
from c2_labels import aux_labels
import shutil
R=Path('run');D=A/'C2_production40b';old=A/'C2_production39b';draft=A/'C2_production40'
inv,ev,pr,lit,ti,mc,links,fl=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS','READING_FLAGS')
chapter=(B/'chapters/39_bounded.tex').read_text()
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=len(ts)-len(pending)-len(op)
oldids={x['source_id']for x in read(old/'AWAITING.tsv')};changes=[x for x in ts if x['source_id']in oldids and x['status']]
act=[x for x in ideas if x['source_id']in {'T34'}]
assert (len(ts),len(ideas),len(changes),len(act),done,len(op),len(pending))==(4623,106,47,1,2671,18,1934)
for k,a0 in [('AWAITING',pending),('OPEN',op),('IDEAS_PENDING',[x for x in ideas if not x['status']]),('DECISIONS',changes),('IDEAS_ADDED',act),('NEW_EVENTS',ev[9714:]),('NEW_METHODS',mc[495:]),('NEW_PROVENANCE',pr[2049:]),('FLAGS_ADDED',fl[192:])]:write(D/(k+'.tsv'),a0)
ed=[aux_labels((B/(t+'.aux')).read_text()) for t in ['TOME','TOME_WITH_HIS_TEXT']]
pairs=[]
for x in changes+act:
 if x['printed_label']=='not printed':continue
 assert x['statement']in chapter,x['row_id']
 for lab in x['printed_components'].split('; '):assert all(lab in v for v in ed),(x['row_id'],lab)
for x in inv[-18:]:
 assert x['statement']in chapter
 k=x['printed_label'];u,v=(a[k]for a in ed)
 assert u[0]==v[0] and u[0]==x['place'].split(', ')[-1],(k,u,v)
 pairs.append(dict(number=u[0],label=k,CC0=u[1],reader=v[1],title=x['source_title']))
write(D/'STATEMENTS.tsv',pairs)
def put(p,block,first=False):
 p=Path(p);old=p.read_text() if p.exists()else''
 marker='<!-- C2 07 -->'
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
msg="""SERIES_BOOK_VI_C2 • 11 December 2026 • checkpoint 07

INCOMPLETE. Through Chapter 39, messages 001–007 taken in. Relative to point 06 there are 47 further decisions on Tome B and T34. Totals here are 2,671 determinate, 18 open or partial, 1,934 pending, 50 of 106 ideas. Tome A unopened.

## XV, pp.44–73, with related items on pp.76–98

"""+summary+"""

See records/C2_production40b/DECISIONS.tsv for original identifiers and reasons, STATEMENTS.tsv for 39.1–18 and FLAGS_ADDED.tsv for nine contextual readings. Negative verdicts apply to the assertions tested, retaining earlier correct objections.

* On pp.44–51 take images in the direction fixed by the zigzag. The second lift equation may hold only later. Exactness or an appropriate accessibility assumption supplies the inverse to the union map. Quotient closure alone does not bound intersections, as the conormal basis shows. Finite limit closure alone does not bound quotients. Use the finite support ideal in an infinite product of fields. The two coordinate copies amalgamated over that ideal test the undirected case.
* On pp.51–59 a span of inclusions need not be directed. A countable telescope of a projector gives a retract, with the image inserted at unattained nonzero limits for continuity. Take cofinality in the lattice after passing to monic stages. A closed family can have nonclosed image. Use (5.1) there. The formulas on scan 182 require the common upper index and the reversed inclusion. Count finite paths after identifying objects in Cat.
* On pp.59–73 include transport in the total category and restrict the slice to the good bounded objects. Test the empty subobject of a singleton. Keep a common bound, and distinguish an accessible functor from a functor preserving monos. A new name at a missed limit and the full-support construction test the two failures. In the latter the unrestricted colimit of the idempotent can lose its last ordinary point. For intersections include the final ordinal in the induction. Point conditions on a power set test the successor bound. Cyclic groups of growing order distinguish bounded exponent from primary torsion. T34 is placed here and in Chapters 36 and 38. Use Lieberman, Rosický and Vasey, Definition 2.1(5) and Fact 2.11, pp.5,7 as in Chapter 36, for the earlier reindexing reference.

## Human source test

The numbered census through Chapter 39 is (a) 88, (b) 0, (c) 0, (d) 1,552. At point 06 it was 85, 0, 0, 1,537. No tier (c) entry is stated in a human text held or accessible here. There are no such entries and no searches to report for that tier. No entry's human provenance rests on AI material. AI antecedents are credited for their contributions. Historical mixed credit fields and the final check of all components remain under review.

The request at point 06 for the remaining SA32 agent b scripts and outputs including tenth_checks and twelfth_checks, and the outstanding pages of 005, stands unless overtaken by a later message. The proof work continues independently of those requests.
"""
(R/'SERIES_BOOK_VI_C2_checkpoint_07_out.md').write_text(msg)
ledger="""## Tome B through Chapter 39 · 11 December 2026

47 more determinate decisions since checkpoint 06 and T34. Current totals 2,671 determinate, 18 open or partial, 1,934 awaiting a decision and 50 ideas placed. Both editions through Chapter 39 compiled and inspected. See TOME_VI_B/records/C2_production40b for the state and the changes. Messages 001–007 remain in force. The three programs received in 007 were compared at the preceding checkpoint. Chapter 39 uses the supplement sent in 005 for B22 and B23. No new result rests on an unreceived attachment. No Tome A material opened. Resource measurements at heavy steps and saves are part of this ledger in TOME_VI_B/records/C2_RESOURCES.log."""
for root in [B,R]:put(root/'PROGRESS_LEDGER.md',ledger.replace('TOME_VI_B/','')if root==B else ledger)
intro="""## C2 checkpoint 07 · INCOMPLETE

Concatenate the parts in number order to obtain one ZIP. Continue Tome B. Both editions through Chapter 39 have 1,863 and 1,885 pages. Production40b is the reviewed build. Its preceding test is Production40. Images of Production39 and 39b are in checkpoint 06. Prior blocks below are historical. Tome A remains unopened."""
for root in [R,B]:put(root/'README.md',intro,True)
report="""INCOMPLETE

## Chapter 39 · C2 checkpoint 07

Pass 45 and the incomplete pass 46 had no overfull boxes. The 27th author and year collision in the Stacks references caused the bibliography to fail in both editions. The short edition aux file and its counterpart were restored from pass 45. After giving the new reference its date of consultation, rebuilding the bibliography and recovering the contents on pass 48, pass 49 had just the changed label warning. Pass 50 is clean. Zero overflows, missing characters, undefined references, missing labels, pages without text and margin violations in either edition. Production40 is the pass 49 machine review. Production40b has 1,863 and 1,885 pages, 98,073 and 99,360 lines. Two readers viewed all pages at overview scale and 98 and 73 distinct pages more closely, respectively, including all Chapter 39 pages. No layout blocker. The one-word ending on physical page 854 remains. The reader heading on physical page 1833 repeats a single line number. Entry 531 in the short bibliography has three missing spaces in its note. See VISUAL_CC0.md and VISUAL_READER.md for the precise scales and limitations. Review locators identify checkpoint 07.

1,640 numbered statements, 9,887 events, 2,090 provenance rows, 555 method credits, 201 readings, 568 bibliography records and 464 current links. Status includes two open paragraphs, giving 88 known, 729 refinements and 825 project entries. No human expert review recorded. The six remaining diagnostics at this stage are inventory fields, five with 1,990 blanks each and the reason field with 1,986. See C2_XV39/REVIEW.md and C2_production40b/tome_done.out. Older counts below are historical.

"""+msg
put(B/'REPORT.md',report,True)
put(B/'TOME_PLAN.md','## XV, pp.44–73\n\nChapter 39 places T34, the 47 entries in records/C2_production40b/DECISIONS.tsv and their extensions, including B-03336, B-03395 and B-03405. Follow with the monomorphism questions of §§6–7, the two separate tests on p.85 and the change of rank in §8. Retain all 18 open questions.')
put(B/'BUILD.md','## Production 40 and 40b\n\nThe Lurie additions to Chapter 38, and c2_39_prepare, c2_39_print and c2_39_apply have been applied. Do not replay. Select an unused record directory in a copy of code/c2_final40b.sh. The normal sequence is a numbered pass, bib and two further numbered passes. Check references again before visual inspection. Regenerate statement status and run c2_done.sh NAME 464. Use distinct consulted dates in the bibliography where plainnat would run past the 26th letter. Recovery record in c2_rebuild40.sh.')
put(B/'DECISIVE_STEPS.md',(A/'C2_XV39/REVIEW.md').read_text().split('## Mathematical and textual decisions')[1].strip().replace('1. For 39.1','## Chapter 39\n\n1. For 39.1'))
put(B/'NOTATION.md',r"""## Chapter 39

A matching rank bounds the accessibility of its terms. The subscript on the bounded diagram category controls both ends of an arrow. The total category in the comparison includes transport. The two image conditions control different ends of an image factorization, as in the examples over rings.""")
put(B/'OPEN_DECISIONS.md','## Review through Chapter 39\n\nThe nine new flags are readings from the equations or their context. The continuous counterpart of the telescope is qualified in the book. The rougher earlier reference for T34 is superseded by the exact statement and proof locators. Lurie’s accessibility criteria are now cited in 38.12–13. Draft candidate rows are not decisions. Only registrations in the central tables count. The full provenance audit and both final readings remain outstanding.')
