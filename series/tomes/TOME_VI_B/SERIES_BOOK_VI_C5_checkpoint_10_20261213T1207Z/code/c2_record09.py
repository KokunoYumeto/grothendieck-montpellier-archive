from c2_ch36 import *
from c2_labels import aux_labels
import shutil
R=Path('run');D=A/'C2_production45';old=A/'C2_production43';draft=A/'C2_production44'
inv,ev,pr,lit,ti,mc,links,fl=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS','READING_FLAGS')
chapter='\n'.join((B/'chapters'/p).read_text() for p in ('42_presheaves.tex','43_tests.tex','44_constants.tex'))
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=len(ts)-len(pending)-len(op)
oldids={x['source_id']for x in read(old/'AWAITING.tsv')};changes=[x for x in ts if x['source_id']in oldids and x['status']]
act=[x for x in ideas if x['source_id']in set()]
assert (len(ts),len(ideas),len(changes),len(act),done,len(op),len(pending))==(4623,106,46,0,2761,18,1844)
for k,a0 in [('AWAITING',pending),('OPEN',op),('IDEAS_PENDING',[x for x in ideas if not x['status']]),('DECISIONS',changes),('NEW_EVENTS',ev[10191:]),('NEW_METHODS',mc[690:]),('NEW_PROVENANCE',pr[2233:]),('FLAGS_ADDED',fl[217:])]:write(D/(k+'.tsv'),a0)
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
 marker='<!-- C2 09 final tables -->'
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
if '--preflight' in sys.argv:print(pairs[-1]);sys.exit(0)
for root in [draft,D]:
 v=[]
 for stem,edition in [('TOME','CC0'),('TOME_WITH_HIS_TEXT','READER')]:
  file=root/(stem+'.json')
  if not file.exists():continue
  j=json.loads(file.read_text());assert (not j['bad_log'] or (root==draft and j['bad_log']==['LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.'])) and not any(j[k]for k in ['overfull','violations','missing_labels','no_text']),j['bad_log'][:5]
  assert digest(root/(stem+'.pdf'))==j['sha256']
  if root==D:assert digest(B/(stem+'.pdf'))==j['sha256']
  assert all(digest(root/im['file'])==im['sha256']for im in j['images'])
  v.append(dict(checkpoint='SERIES_BOOK_VI_C2_checkpoint_09.zip',edition=edition,review=root.name,sha256=j['sha256'],pages=j['pages'],lines=j['lines'],sheets=len(j['images']),manifest=stem+'.json',receipt='VISUAL_'+edition+'.md'if(root/('VISUAL_'+edition+'.md')).exists()else('machine review only'if root==draft else'pending')))
 if v:write(root/'REVIEW_LOCATOR.tsv',v)
 print(root,v)
assert len(v)==2
q=R/'SERIES_BOOK_VI_C2_checkpoint_09_out.md'
assert len(ev)==10270 and len(pr)==2300 and len(mc)==781 and len(ti)==1685 and len(links)==464 and len(fl)==251
assert collections.Counter(x['tier']for x in ti)=={'a':93,'d':1592}
pages=' and '.join(f"{x['pages']:,}" for x in v)
lines=' and '.join(f"{x['lines']:,}" for x in v)
msg="""SERIES_BOOK_VI_C2 · checkpoint 09 · 11 December 2026

INCOMPLETE. Received 001–009. Message 009 arrived as point 08 was being made. The check on Cox, Kamsma and Rosický is confined to arXiv:2606.11030v1. The request about a later version is closed.

Tome B has 2,761 determinate entries, 18 open or partial, 1,844 awaiting examination. 50 of 106 ideas placed. Tome A unopened. Chapters 43–44 have 15 new numbered results with proofs or source comparisons. Since point 08 the 46 index decisions are

"""+summary+"""

SA32 identifiers are C-SA32-200147–150 and B items 200786, 200791–796, 200799–805, 200807–811, 200821–838, 200842, 200845, 200846, 200848, 200850. See TOME_VI_B/records/C2_production45/DECISIONS.tsv by exact eid, including checks and credits. The tests below distinguish manuscript and edition errors from errors of interpretation.

* XV 8.3–5. In (8.3.3) require right properness. Under reverse sieve excision this fails for every nontotal class and nonempty local test base admitting the specified model. Pull back the bouquet mapping torus along the universal covering. The quotient has two independent deck generators as an abelian group. In (8.4.2–3) the slice unit is in W_B. The universal variant in n. 38 fails even for functors with both adjoints, by the middle object of [2]. The singular reading on scan 234 restricts the last product claim to the enlarged cubes. For ordinary simplices and cubes the interval square gives 10 and 8 maps against the required 9. The revised proof on scan 235 has different letters in the transcription and edition. Either has a separating interval.
* XV 8.6–7. The retract is f, not the cofibration. The comparison is the projection from the X-cylinder and its section is the pushout of the attaching end. Without stability the selected factorization may fail. Componentwise injections of pairs of finite sets and the product test can even preclude all factorizations. See 43.7–9 and the 2,495 pushouts.
* XV §9. The component axiom is 8, decomposition 5, fibre tests 6 after renumbering. On scan 245, 7 suffices with the forward square for the stated saturation, whereas the small-generation proof uses 7 bis. At pp. 121–122 factor X→Y and end the restriction at X′₀. In 9.4 allow arbitrary functors and take both implications. The 2010 edition corrects (a),(c). Nonemptiness and nonzero circle degrees separate the directions. Use reflection at scan 252. Keep the same product order, indices i₁ in I₁, faces with superscript X, and equality in Hot_W. The product needs justification. The merger of 7.14 refutes collapse even with arbitrary sum detection. In 9.8 fix the objects and their distinct component counts. In 9.9 read f₁ from X₁ to Y₁ and end at Z(X₁). The fold violates injectivity, as the edition gives for 9.10. The two shifts of 7.15 refute either reading under the bare assertions.
* XV 10.1. The marginal right adjoint applies to arbitrary shapes under the model hypotheses, as in XIX 2.9, pp. 28–29. Use presheaf variance and retain all of the shift. The marginal weakening in n. 60 fails on a degree-two sphere via a constant circle, and on degree two between circles by either label construction. The old 5b is the fibre variant. The later coproduct reading is false for rational homology and the regular action of a group of order two.

Numbered source census (a) 93, (b) 0, (c) 0, (d) 1,592. No tier (c) searches to list. No tier (c) entry is stated in a human text we hold or could open. No entry's human provenance rests on AI material. The cumulative project and section checks are not human certification.

Still useful for the comparisons from 005 are Jech chapter 11, Kallel–Karoui at d-nb.info/1328192814/34 and Hochster L10.18.pdf. The remaining gates are recorded separately for the 18 open or partial rows.
"""
q.write_text(msg)
ledger="""## C2 checkpoint 09 · 11 December 2026

Tome B through Chapter 44. Since point 08, 46 new source decisions, 79 check events, 67 provenance lines, 91 method attributions, 34 reading flags and 15 numbered results. 2,761 determinate entries, 18 open or partial and 1,844 awaiting examination. 50 ideas placed. See TOME_VI_B/records/C2_production45/ for AWAITING.tsv, OPEN.tsv, IDEAS_PENDING.tsv, STATEMENTS.tsv, DECISIONS.tsv and the deltas. The last scheduled hourly review is 04. No consecutive reviews without movement. Tome A untouched. New work on the transition to XVI is being checked. It is outside these counts."""
for root in [B,R]:put(root/'PROGRESS_LEDGER.md',ledger.replace('TOME_VI_B/','')if root==B else ledger)
intro="""## C2 checkpoint 09 · INCOMPLETE · Tome B through Chapter 44

Concatenate the numbered parts in order. The editions have """+pages+""" pages. Review receipts and current images are in C2_production45, the previous reviewed state with Chapter 43 in C2_production44. Prior reviews 42b and 43 have their images in point 08. The two PDFs at the top of the tome are the current ones. Start with REPORT.md and the new state tables. Continue into XVI from the records in progress. Keep the frozen Tome B source and central tables together."""
for root in [R,B]:put(root/'README.md',intro,True)
report="""INCOMPLETE

## Point 09 · Chapters 43 and 44

After Chapter 43 the two builds had 1,916 and 1,942 pages, zero overfull boxes and no textless pages. The reader edition had a split heading and the short edition repeated a folio. The next build moves the reader inset and shortens the reference. Pass 69 stopped at a macro confined to Chapter 7, then the notation was expanded. A session reset cut off a short-edition pass 72 and a reader pass 71. Complete earlier auxiliary files, the bibliography and the workspace survived. The recovery script reconstructed contents and subsequent passes rebuilt the PDFs. The final reviewed editions have """+pages+""" pages and """+lines+""" checked text lines. Zero overfull boxes, missing recorded labels, measured margin exceptions, missing glyph reports or textless pages in the reviewed pair. Review scale, observed minor issues and exact pages are given in both pairs of signed-by-role visual records. Overview inspection does not certify individual glyphs.

1,685 numbered statements and two open paragraphs. The origin counts over those combined objects are 94 known, 752 refining a known result and 841 attributed to the project. 10,270 check events, 2,300 provenance entries, 781 method credits, 251 reading flags, """+str(len(lit))+""" bibliography records and 464 links. The completeness test still reports the unprocessed mandatory inventory fields. See records/C2_production45/tome_done.out.

"""+msg
put(B/'REPORT.md',report,True)
put(B/'TOME_PLAN.md','## XV, §§8–10\n\nChapter 43 gives the properness obstruction, tests and cylinders. Chapter 44 distinguishes the absolute and relative assumptions at the end of XV. Continue from XVI, returning to the earlier placement of results in Chapter 7 before deciding each remaining entry.')
put(B/'NOTATION.md','## Chapters 43–44\n\nThe enlarged cubes allow constants and repeated variables in any order. The shift by I retains the entire coefficient diagram on I. D_W(S) uses presheaf variance. Labels on a component and labels on the whole category have distinct rules in the two proofs of 44.4. Read the fibre variant in 44.5 before the later interpretation tested in 44.6.')
put(B/'BUILD.md','## Productions 44 and 45\n\nChapters 43 and 44 and their register edits have been applied. Do not replay these migrations. Compile both current editions with c2_build.sh from the workspace root using fresh pass numbers, bibliography and stabilization passes. The interrupted-pass restore in c2_resume_45.py was for that incident only. Production 44 used pass 68. Production 45 used pass 74. The two review locators record the editions, digests and checkpoint containing these renders.')
put(B/'OPEN_DECISIONS.md','## Chapters 43 and 44\n\nSeparate claims about the editorial text from readings of the original. The adjacent repetition on scan 245 has no mathematical content. The first and revised numbers of the fibre conditions are recorded together. No inference of original ink follows from a necessary type correction. Program state was restored after a process reset, with no loss of the workspace. Expanded two local commands in the source. The new label argument proves necessity only for the indicated larger classes. No open item has been withdrawn.')
put(B/'DECISIVE_STEPS.md','## Chapter 43\n\n'+'\n\n'.join((A/('C2_XV43_'+n)/'DECISIVE.md').read_text().split('\n',1)[1].strip()for n in ('RIGHT','TEST','CYL'))+'\n\n## Chapter 44\n\n'+(A/'C2_XV44_SYN/DECISIVE.md').read_text().split('\n',1)[1].strip()+'\n\n'+(A/'C2_XV44/COMPARISON.md').read_text().split('## Vulnerable steps')[1])
put(B/'REFEREE.md','## Chapters 43 and 44\n\nSee records/C2_XV43/REVIEW.md and records/C2_XV44/COMPARISON.md with the linked section reports. The extra sources at 43.6, the corrected factorization argument at XV pp. 121–122, the tests using preassigned objects and the alternative retraction at 44.4 arose from these checks. Every reviewer is a project worker. There is no external human certificate.')
put(B/'GATES.md','\n\n'.join((A/('C2_XV'+i)/'ADMISSION.md').read_text().strip()for i in ('43','44'))+'\n\nFor production see records/C2_production44 and records/C2_production45. The visual reports specify the pages and scale.')
print('current records',len(ev),len(pr),len(mc),len(ti),len(lit),len(links))
