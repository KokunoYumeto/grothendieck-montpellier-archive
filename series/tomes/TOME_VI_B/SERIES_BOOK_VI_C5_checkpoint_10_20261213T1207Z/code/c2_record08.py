from c2_ch36 import *
from c2_labels import aux_labels
import shutil
R=Path('run');D=A/'C2_production43';old=A/'C2_production41b';draft=A/'C2_production42b'
inv,ev,pr,lit,ti,mc,links,fl=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS','READING_FLAGS')
chapter=(B/'chapters/41_intrinsic.tex').read_text()+(B/'chapters/42_presheaves.tex').read_text()
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=len(ts)-len(pending)-len(op)
oldids={x['source_id']for x in read(old/'AWAITING.tsv')};changes=[x for x in ts if x['source_id']in oldids and x['status']]
act=[x for x in ideas if x['source_id']in set()]
assert (len(ts),len(ideas),len(changes),len(act),done,len(op),len(pending))==(4623,106,10,0,2715,18,1890)
for k,a0 in [('AWAITING',pending),('OPEN',op),('IDEAS_PENDING',[x for x in ideas if not x['status']]),('DECISIONS',changes),('NEW_EVENTS',ev[10064:]),('NEW_METHODS',mc[629:]),('NEW_PROVENANCE',pr[2144:]),('FLAGS_ADDED',fl[209:])]:write(D/(k+'.tsv'),a0)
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
 marker='<!-- C2 08 final tables -->'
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
  v.append(dict(checkpoint='SERIES_BOOK_VI_C2_checkpoint_08.zip',edition=edition,review=root.name,sha256=j['sha256'],pages=j['pages'],lines=j['lines'],sheets=len(j['images']),manifest=stem+'.json',receipt='VISUAL_'+edition+'.md'if(root/('VISUAL_'+edition+'.md')).exists()else('machine review only'if root==draft else'pending')))
 if v:write(root/'REVIEW_LOCATOR.tsv',v)
 print(root,v)
assert len(v)==2
q=R/'SERIES_BOOK_VI_C2_checkpoint_08_out.md'
assert len(ev)==10191 and len(pr)==2233 and len(mc)==690 and len(ti)==1670 and len(links)==464 and len(fl)==217
assert collections.Counter(x['tier']for x in ti)=={'a':90,'d':1580}
pages=' and '.join(f"{x['pages']:,}" for x in v)
lines=' and '.join(f"{x['lines']:,}" for x in v)
msg="""SERIES_BOOK_VI_C2 · 11 December 2026 · checkpoint 08

INCOMPLETE. Messages 001–008 taken in. Ten more Tome B decisions. Totals through Chapter 42 are 2,715 determinate entries, 18 open or partial, 1,890 awaiting individual examination and 50 of 106 ideas placed. Tome A unopened.

"""+summary+"""

The full identifiers and tests are in records/C2_production43/DECISIONS.tsv. In SA32 these are C-SA32-200145–146 and items 200753, 200757, 200770, 200783–785, 200788, 200790. The additional results are 41.1–9 and 42.1–6. Existing B-03423 also has a second treatment in 42.5.

* Montpellier 157-4, XV pp.76 and 85. For 200757 read Definition 5.12(2) at scans 192–193. Corollary 5.11 is about cofinality. In 200753 read both raised signs as the couniversal class, by comparison with scan 166 and the 2010 edition. The XV-b commentary already has this reading. Both historical classes are accessible at ordinary equivalences. Neither admits the proposed small family of cells, by the sphere tests. For the variant with W itself, inclusion holds by one finite covering test, while equality fails. The universal accessibility assertions have the strength of Vopěnka’s principle. The separate intersection assertion fails by 40.15.
* XV pp.97–100. The first lifting pair gives the two marginal equalities but need not give the second pair. Test the marked diamond. At (7.4.3) the endpoint counterexample corrects the 2010 edition p.55. It does not invalidate the manuscript on scan 225, where q points left. The fibration must be the original vertical map.
* XV pp.100–104. Use W(6), contravariant presheaves and SGA 4 I 9.24, pp.176–178, with the conclusion on 177, not 172. Distinguish formula (5.3) from Proposition 5.3. In the supplied SGA 4 I 9.12(c) compare line 6256 with 6421–28 and 7355–59 for the two-rank form. The inverse-image result is XV 8.1. SGA 4 I 9.14 bounds the functor. A fixed large target obstructs retaining the original rank without a matching bound. Count a target element, giving nine arrows instead of six in the small example. In (8.2.4) the two converses use extra excision, as the acyclic complex shows. Read the missing subscript A at (8.3.1) and keep right properness distinct from model recognition.

Numbered source census (a) 90, (b) 0, (c) 0, (d) 1,580. There are no tier (c) searches to list. No tier (c) entry is stated in a human text we hold or could open. No entry's human provenance rests on AI material. AI contributions are credited separately. The inherited credit audit continues.

The outside files named in 005 remain useful for comparisons, namely Jech chapter 11, Kallel–Karoui at d-nb.info/1328192814/34 and Hochster L10.18.pdf. Also useful would be any later correction to arXiv:2606.11030v1, Corollary 3.4, Proposition 3.7 and Corollary 5.5, an intrinsic selection theorem for XIII pp.17–21, or an image-closure result on the finite Moore-probe quotients of F.14. Work continues independently.
"""
q.write_text(msg)
ledger="""## C2 checkpoint 08 · 11 December 2026

Tome B, Chapters 41–42. Since checkpoint 07 there are ten new decisions, 127 check events, 89 provenance rows, 61 method entries and eight reading flags. The 15 new numbered results are located in TOME_VI_B/records/C2_production43/STATEMENTS.tsv. Totals 2,715 determinate, 18 open or partial, 1,890 pending, 50 ideas placed. The two intermediate PDFs and their receipts are in C2_production42b, the two current ones in C2_production43. Work on (8.3.3), test categories and Lemma 8.7 remains separate. Messages 001–008 taken in. No work on Tome A. See TOME_VI_B/records/C2_RESOURCES.log for the timed measurements. Next checkpoint 19:46:05 UTC and review 20:01:05 UTC."""
for root in [B,R]:put(root/'PROGRESS_LEDGER.md',ledger.replace('TOME_VI_B/','')if root==B else ledger)
intro="""## C2 checkpoint 08 · INCOMPLETE · Tome B through Chapter 42

Join the parts in order to obtain one archive. The two editions have """+pages+""" pages. C2_production43 holds the latest PDF review. Point 08 also includes the preceding review at C2_production42b. Continue with XV (8.3.3) and ms. pp.104 onward, and the earlier open questions. The ledger and the registers give the current totals. All older totals below are historical. No Tome A material opened."""
for root in [R,B]:put(root/'README.md',intro,True)
report="""INCOMPLETE

## Point 08 · through Chapter 42

The intermediate build for 41.1–8 had zero recorded overflows. The first reader pass 57 stopped on a math delimiter while its input was changing. A fresh build from frozen inputs succeeds. Pass 59 for the CC0 edition and pass 62 for the reader give 1,896 and 1,920 pages. The logs and page measurements in C2_production42b have no remaining errors, overflows, missing characters or lines beyond tolerance. After adding 41.9 and Chapter 42, passes 63–65 gave zero overflows. Both final pass 65 logs are clear of undefined references, changing labels and missing characters. C2_production43 records """+pages+""" pages, """+lines+""" measured lines, no margin violations, no missing chapter labels and no blank pages. Both review directories identify point 08 in REVIEW_LOCATOR.tsv. For coverage, image hashes and editorial observations see each edition's VISUAL receipt. The classifier and cylinder work is outside these builds. The crossing page reference for B-03391 has been brought into agreement with the printed paragraph. The former duplicate Cisinski–Tabuada key has been merged, with old locators retained for continuity. See C2_XV41/MERGED_BIB_KEY.tsv.

There are 1,670 numbered statements and two open paragraphs, with 90 known, 744 refining a known result and 838 project entries. The registers have 10,191 check events, 2,233 provenance entries, 690 method attributions, 217 reading flags, """+str(len(lit))+""" bibliography rows and 464 current links. No human review recorded. The six remaining official diagnostics are 1,946 empty fields in each of five columns and 1,942 missing reasons, see C2_production43/tome_done.out. These counts concern inventory completeness. See C2_XV41/REVIEW.md, C2_XV42/REFEREE.md and both C2_XV42 comparison records for the separate derivations, their limitations and the checks of the printed arguments.

"""+msg
put(B/'REPORT.md',report,True)
put(B/'TOME_PLAN.md','## XV, §§6–8\n\nChapters 41 and 42 answer the questions of p.85 and continue the argument through model recognition in (8.3). Continue from (8.3.3) with the local tests and cylinder question. The five open XIII entries concern selection and are separate from the full-polar obstruction of 41.5.')
put(B/'NOTATION.md','## Chapters 41 and 42\n\nP and Q mean preservation of weak maps by pushout and pullback, L and U weakness after every such change of base. The left polar of the right polar of a family concerns equality as a left class unless containment is specified. In XV §8, the subscript A refers to testing a presheaf map on its category of elements.')
put(B/'BUILD.md','## Production 42b and 43\n\nThe Chapter 41 and 42 programs have been applied, including final changes to repleteness, page references and coverage of containment. Do not replay. The chapters and TOME.tex are authoritative. Freeze before starting the two compilers. See C2_production43/FROZEN.sha256. For this build use c2_final43.sh with passes 63 bib 64 65 after creating the review directory. Recompute the status and official test. Use an unused directory for the next review. Point 08 holds the 42b and 43 review images and PDF pairs.')
put(B/'OPEN_DECISIONS.md','## Chapters 41 and 42\n\nEight further contextual readings. No replacement of the diplomatic text. The signs on XV p.85 are read with p.40 and both meanings are treated. The fibration condition of p.99 is evaluated on the original arrow. At p.100 the elements construction fixes the variance and the notation is left untouched. The test in (8.3.3) belongs to the following chapter. The reader inset for scan 225 crosses a page boundary with diagrams intact. Review the break with the next build.')
put(B/'DECISIVE_STEPS.md','## Chapter 41\n\n'+(A/'C2_XV41/REVIEW.md').read_text().split('## Decisive checks')[1].split('## Reproduction')[0].strip()+'\n\n## Chapter 42\n\n'+'\n\n'.join((A/('C2_XV42_'+n)/'DECISIVE.md').read_text().split('\n',1)[1].split('The detached fragment')[0].strip() for n in ('PROPER','INV')))
put(B/'REFEREE.md','## Chapters 41 and 42\n\nThe nonwriter readings in records/C2_XV41/REFEREE_CC.md and records/C2_XV42/REFEREE.md give the detailed verdicts. The first led to the repleteness qualification and a new distinction between inclusion and equality. For the latter see CONTAINMENT.md and WEAK_CONTAINMENT.md. The referee contributed the four tests, so that reading of the insertion is an author check. Separate derivations and prior access are recorded in the chapter reviews. These are same-model reports only, GPT-6 Astra (OpenAI), ChatGPT Pro mode.')
put(B/'GATES.md','\n\n'.join((A/('C2_XV'+i)/'ADMISSION.md').read_text().strip() for i in ('41','42'))+'\n\nFinal production for these chapters in records/C2_production43. Consult the two receipts for the scope of the image review.')
print('current records',len(ev),len(pr),len(mc),len(ti),len(lit),len(links))
