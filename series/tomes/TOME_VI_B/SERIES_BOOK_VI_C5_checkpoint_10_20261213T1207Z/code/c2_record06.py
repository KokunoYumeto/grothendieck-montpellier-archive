from c2_ch36 import *
from c2_labels import aux_labels
import shutil
R=Path('run');D=A/'C2_production39b';old=A/'C2_production38b';draft=A/'C2_production39'
inv,ev,pr,lit,ti,mc,links,fl=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS','READING_FLAGS')
C=A/'C2_XV'
chapter=(B/'chapters/38_cells.tex').read_text()
byrow={x['row_id']:x for x in inv}
for name in ['Attachments','Diagrams_and_orbits','Recognition']:
 for key in ['INVENTORY','ADJUDICATIONS']:
  f=C/(name+'_'+key+'.tsv')
  if f.exists():write(f,[byrow[x['row_id']]for x in read(f)])
for x in pr[1988:]:
 k=x['statement'].rsplit('[',1)[-1].rstrip(']')
 if 'xv-' not in k:continue
 where='GATES_R.md' if k in ['sec:xv-retracts','prop:xv-retracts','par:xv-closures','ce:xv-three','sec:xv-selection','par:xv-diamond','prop:xv-second','thm:xv-selection','par:xv-iterated'] else 'GATES_CC.md'
 if (C/where).exists() and 'Additional chapter'not in x['checked_by']:
  x['checked_by']+=' / Additional chapter checks by '+('blind37'if where=='GATES_R.md'else'coherent37')+', scope in records/C2_XV/'+where
  x['checked_at']=now
write(B/'PROVENANCE.tsv',pr)
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=len(ts)-len(pending)-len(op)
oldids={x['source_id']for x in read(old/'AWAITING.tsv')};changes=[x for x in ts if x['source_id']in oldids and x['status']]
act=[x for x in ideas if x['source_id']in {'T35'}]
assert (len(ts),len(ideas),len(changes),len(act),done,len(op),len(pending))==(4623,106,53,1,2624,18,1981)
for k,a0 in [('AWAITING',pending),('OPEN',op),('IDEAS_PENDING',[x for x in ideas if not x['status']]),('DECISIONS',changes),('IDEAS_ADDED',act),('NEW_EVENTS',ev[9522:]),('NEW_METHODS',mc[418:]),('NEW_PROVENANCE',pr[1988:]),('FLAGS_ADDED',fl[169:])]:write(D/(k+'.tsv'),a0)
ed=[aux_labels((B/(t+'.aux')).read_text()) for t in ['TOME','TOME_WITH_HIS_TEXT']]
pairs=[]
for x in changes+act:
 if x['printed_label']=='not printed':continue
 assert x['statement']in chapter,x['row_id']
 for lab in x['printed_components'].split('; '):assert all(lab in v for v in ed),(x['row_id'],lab)
for x in inv[-13:]:
 assert x['statement']in chapter
 k=x['printed_label'];u,v=(a[k]for a in ed)
 assert u[0]==v[0] and u[0]==x['place'].split(', ')[-1],(k,u,v)
 pairs.append(dict(number=u[0],label=k,CC0=u[1],reader=v[1],title=x['source_title']))
write(D/'STATEMENTS.tsv',pairs)
def put(p,block,first=False):
 p=Path(p);old=p.read_text() if p.exists()else''
 marker='<!-- C2 06 -->'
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
  j=json.loads(file.read_text());assert not any(j[k]for k in ['bad_log','overfull','violations','missing_labels','no_text']),j['bad_log'][:5]
  assert digest(root/(stem+'.pdf'))==j['sha256']
  if root==D:assert digest(B/(stem+'.pdf'))==j['sha256']
  assert all(digest(root/im['file'])==im['sha256']for im in j['images'])
  v.append(dict(checkpoint='SERIES_BOOK_VI_C2_checkpoint_06.zip',edition=edition,review=root.name,sha256=j['sha256'],pages=j['pages'],lines=j['lines'],sheets=len(j['images']),manifest=stem+'.json',receipt='VISUAL_'+edition+'.md'if(root/('VISUAL_'+edition+'.md')).exists()else('machine review only'if root==draft else'pending')))
 if v:write(root/'REVIEW_LOCATOR.tsv',v)
 print(root,v)
msg="""SERIES_BOOK_VI_C2 • 11 December 2026 • checkpoint 06

INCOMPLETE. Messages 001–007 taken in. All four hashes in 007 verified. All three original programs ran and produced byte-identical results. See C2_007 for the four B18 equations, 234 and 42 computed values and two additional scope strings. No change to the associated decisions. The two unavailable references and the three external pages are recorded. Tome B has 2,624 determinate entries, 18 open or partial and 1,981 awaiting examination. T35 brings the ideas placed to 49 of 106. Tome A remains unopened.

## Since point 05

"""+summary+"""

The IDs above identify inventory entries. Their original identifiers, labels and individual reasons are in records/C2_production39b/DECISIONS.tsv. Earlier negative findings are credited as such. The false entries concern the positive statements tested. See also the thirteen statements and page pairs in STATEMENTS.tsv, the T35 record and 23 readings in FLAGS_ADDED.tsv.

## Errors and tests

* XV, pp.7–16. Index the lower right factor at the chosen successor, put the aggregate in the double-prime class, and use the left injection for membership. Allow the empty attachment, since no square need exist. Select a limit of adequate cofinality. The fold fails at a successor and the ordered-tuple graph fails when cofinality is too small. Target collapse invalidates the two-variable monicity claim with no hypothesis on the target map.
* XV, pp.16–26. Bound diagram size using free diagrams and equations. The starting level can fail for a single colimit of arrows. A fresh point appears at full support, although a second colimit can identify it. SGA 4 I, 9.21.9(i) needs control of the shape for the fixed-rank assertion. A discrete family of size d⁺ tests it. Small arrow classes do not bound actual squares. A large field and lines in its plane test the Hom, slice and first-step counts. Even the orbit estimate (3.7) fails by the countable restrictions of a coherent family with no global representative. Count actual arrows on a skeleton, exponentiate simultaneous choices and retain the generator count. For pairs use size at most the bound and (3.7 bis), where the suggested equality fails already at ℵ₁ under CH by counting the possible lists of fibre multiplicities.
* XV, pp.30–43. Read the lifting diagram as (4.2.3), swap the references to b and b prime, lift against F and retain both completed classes. Simultaneous parity requirements obstruct strict factorization. A chain separates cancellation from composition. The marginal Corollary 4 lacks closure. Before the right polar of I is weak the diamond defeats universal pushout stability even with filtered closure. Use inclusion in the intrinsic class, as in the manuscript. With that polar weak, solution sets at I are equivalent to small filtered presentations of weak arrows under the hypotheses of 38.13. This does not extract the initial I from the intrinsic class. See also the corrected retraction equations in Joyal and Tierney, pp.36–37, and the older proof references in Chapters 15, 24, 36 and 37.

## What would help

Please supply SA32 agent b, 27 November 2026, code/tenth_checks.py and its recorded output for B21, if present. Please also supply the twelfth_checks program and output for B27. The finite claims were checked from the definitions. Please include the scripts and outputs of the remaining SA32 agent b checks for XV–XVI if available, to avoid further requests one file at a time. The earlier requests for the ninth check and both agent c programs are closed. I continue to work directly on the intrinsic selection problem of XIII pp.17–21 and the closed-image question on the Moore-probe quotients of F.14. No further search of the same holdings for those two references is needed. The outstanding pages of 005 remain useful.
"""
(R/'SERIES_BOOK_VI_C2_checkpoint_06_out.md').write_text(msg)
ledger="""## Checkpoint 06 · 11 December 2026

Since checkpoint 05, 53 determinate index entries and T35 have been added. The 17:01:05 UTC review already includes the first three. The current state of Tome B is 2,624 determinate, 18 open or partial, 1,981 pending, 49 ideas placed. All rows, the corresponding increments and precise gates for pending judgments are carried forward in TOME_VI_B/records/C2_production39b and the preceding review. Review 3 is due at 18:01:05 UTC. Chapter 38 prints thirteen results. Its small choice theorem presupposes the first set of generators. The new work on intrinsic cofibrations in C2_XV/INTRINSIC_FIRST.md has no decision credit. Chapters in preparation have no credit for draft registrations. No work on Tome A.

Messages 001–006 remain in force. We took in message 007, verified the four-file manifest and ran the three original scripts. All three outputs agree byte for byte. TOME_VI_B/records/C2_007 gives the comparison including the distinction between computed fields and two scope notes. These checks address the previous requests for B18, C2 and C4. No result is promoted by a finite enumeration alone. Resources before heavy steps and at this checkpoint are recorded by UTC date in TOME_VI_B/records/C2_RESOURCES.log, incorporated here."""
for root in [B,R]:put(root/'PROGRESS_LEDGER.md',ledger.replace('TOME_VI_B/','')if root==B else ledger)
intro="""## C2 checkpoint 06 · INCOMPLETE

Join all parts of the single ZIP in ascending order before extraction. Continue Tome B. Both editions extend through Chapter 38, at 1,846 and 1,869 pages. The current review and preceding test build are in records/C2_production39b and C2_production39. The preceding review images for 38 and 38b are in checkpoint 05. Older counts below are historical. Review 3 falls at 18:01:05 UTC and checkpoint 07 at 18:16:05 UTC. Tome A is unopened."""
for root in [R,B]:put(root/'README.md',intro,True)
report="""INCOMPLETE

## Checkpoint 06 · Tome B through Chapter 38

The opening block supersedes earlier counts below. On 11 December 2026 production passes 40 and 41 each showed one overfull line of 13.04686 pt in the CC0 edition at the opening of 38.10 and none in the reader edition. After revision both editions had zero on pass 42. I qualified the generation assertion of 38.5 and added its two-step test. Pass 43 required refreshed labels. Pass 44 has zero overflows, missing characters, undefined references, unresolved labels, pages without text or margin violations in either edition. The PDF check reads 97,339 and 98,591 lines. Production39 is an automated comparison build. Production39b is the visual review of the final build. The review locator in each directory identifies the checkpoint retaining its images. Current review records are """+', '.join(z['edition']+' '+z['receipt']for z in v)+""". The CC0 check includes all pages in overview with 77 distinct pages enlarged. A one-word continuation remains at physical p.854. Both pages of the repaired 38.10 passage were checked. The reader check has all page positions in overview and 68 enlarged pages. Physical p.1791 has three closing lines and substantial space. All Chapter 38 pages in both editions received individual inspection. Both editions passed at the recorded scales. The support worker's old draft hashes are historical, as explained in C2_XV/GATES_CC.md. The revised text was checked on the final chapter.

There are 1,622 numbered statements, """+f'{len(ev):,}'+""" recorded events, 2,049 human provenance rows, 495 method records including AI antecedents, 565 references, 464 current result links and 192 reading flags. The status registry includes two open paragraphs beyond the numbered results. Its current categories total 85 known, 718 refinements and 821 project entries. The numbered tiers are (a) 85, (b) 0, (c) 0 and (d) 1,537. No tier (c) entry is stated in any human text held or accessible here. There are no such entries. The final attribution review remains outstanding, including inherited mixed fields, earlier method credits and the relation between recorded scopes and individual component sources. No human review is claimed. The official check has six outstanding diagnostics, all inventory omissions. There are 2,038 unfilled entries for five fields and 2,034 missing reasons. There are no quotation candidates. The comparative record for this chapter is C2_XV/REVIEW.md.

"""+msg
put(B/'REPORT.md',report,True)
put(B/'TOME_PLAN.md','## XV, pp.1–43\n\nChapter 38 places T35. DECISIONS.tsv in records/C2_production39b maps the 53 entries to their sections. Continue XV with size bounds on subobjects, correspondence with the two accessibility conditions, and testing monomorphisms. Compare T34, B-03336, B-03380 and the two readings on p.85 individually. Retain the eighteen unresolved rows plus remaining deferred 006 links. The first lifting set in XIII remains a separate question.')
put(B/'BUILD.md','## Production 39 and 39b\n\nThe insertions c2_38_i, ii, iii and final, c2_flags38 and c2_007 have been applied. Do not replay. With b pointing to the current folder and input/B to the original, choose a new record folder in a copy of code/c2_final39b.sh and invoke with 45 bib 46 47 for a fresh full build. Then run python b/code/build_statement_status.py and bash b/code/c2_done.sh NAME 464. Regenerate visual receipts after any PDF change. Application programs under code/record_programs mirror the paths in records. Message 007 controls use the original programs only in the supplied input tree.')
put(B/'DECISIVE_STEPS.md',r"""## Chapter 38

The empty partial family must have the old source as colimit. Test an entire pair of squares after the target map identifies two choices. The successor fold and the tuple at a cofinal family of new vertices defeat the two inadequate stopping rules. In 38.4 generate a chosen stage by terms of the initial level before counting equations. In 38.5 the fresh point is in the target only at the full support. The replacement coequalizer can already see both points. This is why a general second colimit changes the answer.

The lines in the plane of 38.6 do not settle the orbit claim. In 38.7 projection onto one basis coordinate gives a function with impossible fibres, even after finite errors at each stage. Decoding binary labels gives the second proof. The finite torsor checks verify translation and the direction of the difference. The use of uncountability is in the argument with the fibres.

In 38.10 a retract with the prescribed fixed end is the correct conclusion. The four small-category controls check both directions and both missing closure conditions. Parity is invariant under isomorphism, unlike a condition on a single chosen object. In 38.13 the right factor of the second factorization is tested by the first set of generators. Closing under bounds alone loses the diagonals and closing only under the diagonals loses directedness. Both defects occur in the finite controls. The diagonal argument needs no monic presentation terms. Iterated generation requires first expanding the small set. See C2_XV_REC/COMPARISON.md and C2_XV/REVIEW.md.""")
put(B/'NOTATION.md',r"""## Chapter 38

(l) and (r) are the left and right lifting polars. A prime in the recognition argument denotes the corresponding retract closure. (P) is the intrinsic cofibration class and (L) the class of weak arrows all of whose pushouts are weak. For a poset large over (d), each family of at most (d) indices has a bound. A skeleton counts actual arrows between representatives, which can outnumber the isomorphism classes in the arrow category.""")
put(B/'OPEN_DECISIONS.md','## Point 06\n\nThe 23 Chapter 38 readings concern mathematical or grammatical context. No ink judgment is inferred. T35 is placed with its tests. In 38.5 the first colimit is filtered, the coequalizer following it is unrestricted. Keep this distinct from the filtered iteration theorem in 38.13. Message 007 resolves the B18, C2 and C4 source requests. The B21 script remains requested. C2_XV_ORD/SUPPORT_CHECK.sha256 identifies previous drafts only. The final version is checked directly. C2_XV_SIZE and C2_XV_MONO contain further comparison drafts. Their candidate tables have no central status unless matched in the main inventory. The provisional proof on p.85 must distinguish the explicit text about W itself from the commentary on universal weak maps. Older credit normalization and the two full readings remain outstanding.')
