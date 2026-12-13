"""Third scheduled immutable checkpoint: all authored work, no source caches."""
from pathlib import Path
import os, csv, re, json, datetime, hashlib, shutil, zipfile, subprocess, sys
import fitz
b=Path(__file__).resolve().parents[1];root=b.parent
work=Path('/workspace/scratch/09f3b1492ff9/work')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

# The primary-name field contains surnames; the through-source qualification
# remains in the source/read fields, never silently converted into a direct read.
names={'Alexander Grothendieck':'Grothendieck','Allen Hatcher':'Hatcher','Denis-Charles Cisinski':'Cisinski','Robert W. Thomason':'Thomason','Wojciech Chachólski':'Chachólski','Jérôme Scherer':'Scherer','Greg Arone':'Arone','Mark Mahowald':'Mahowald','Tobias Barthel':'Barthel','Gijs Heuts':'Heuts','Lennart Meier':'Meier','A. K. Bousfield':'Bousfield','Michael J. Hopkins':'Hopkins','Jeffrey H. Smith':'Smith','Ishan Levy':'Levy','Natàlia Castellana':'Castellana','Juan A. Crespo':'Crespo','Albrecht Dold':'Dold','René Thom':'Thom'}
prov=tab(b/'PROVENANCE.tsv');pf=list(prov[0])
for r in prov:r['names']=';'.join(names.get(n.strip(),n.strip()) for n in r['names'].split(';'))
for label,role,ns,src,loc,novel,read,checker in [
 ('Proposition 4.1 (The degree-zero boundary) [prop:path-degree-zero]','uses','Shoikhet','On Evrard’s homotopy fibrant replacement of a functor, TAC31(2016),989–1015','§2.1pp1003–1004;§2.9p1007;Lem3.2pp1008–1010','Primary published comparison added after the original arXiv review; exact literal boundary only.','Published PDF at these definitions and full local Lem3.2 proof read10Dec2026; records/paths/chapter_review','GPT-6 Astra (OpenAI), ChatGPT Pro mode; derivator_primary_sources, distinct from chapter writer'),
 ('Proposition 4.8 (Filtered completion does not create the missing adjoint) [prop:path-ind-adjoint-obstruction]','uses','Kaledin','How to glue derived categories, Bulletin of Mathematical Sciences8(2018),477–602','Publisher HTML Lem4.12, lines851–863;§12.2/Lem12.1, lines3168–3197; HTML version has no PDF page labels','Comparison to an abstract criterion and extension of existing adjunctions, not a claim that the source proves our concrete obstruction.','Both local source arguments actually read by the distinct chapter reviewer; see chapter-level receipt.','GPT-6 Astra (OpenAI), ChatGPT Pro mode; derivator_primary_sources, distinct from chapter writer'),
 ('paper','rests_on','Levy;Bousfield;Arone;Mahowald;Barthel;Heuts;Meier','The primary spectral, nullification and odd-sphere papers cited in Chapter5','LevyTh1.5/Lem2.3;Bousfield1996Prop3.1/Th3.3;Arone–MahowaldTh4.1;Barthel–Heuts–MeierTh3.1','Consolidated application proofs, recognition and finite-addition deduction by the current AI workers; inherited AI deductions separately identified.','Exact primary statements and local proofs recorded per printed statement. All named principal inputs occur in the abstract and introduction.',who+', distinct from principal chapter writer')]:
 actual_label=label
 if '[' in label:
  key=label[label.rfind('['):]
  actual_label=next((r['statement'] for r in prov if r['statement'].endswith(key)),label)
 prov.append(dict(zip(pf,[actual_label,role,ns,src,loc,novel,read,checker,now])))
write(b/'PROVENANCE.tsv',prov)

audit=json.loads((b/'build/BUILD_AUDIT.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
pages={n:len(fitz.open(b/(n+'.pdf'))) for n in ['TOME','TOME_WITH_HIS_TEXT']}
assert set(pages.values())=={73}
visual={'reviewed_at_utc':now,'reviewer':who,'physical_pages':{'TOME':[40,47,50,51,54,56,57,60,63,65,66,67,68],'TOME_WITH_HIS_TEXT':[66]},'result':'Actual raster inspection: no clipping, collisions or illegibility in this distributed sample; both measured line overflows were corrected.','full_page_by_page_review':False,'pdf_hashes':{k:v['pdf_sha256'] for k,v in audit['final'].items()}}
(b/'records/CHECKPOINT_03_VISUAL_REVIEW.json').write_text(json.dumps(visual,indent=2)+'\n')
with (b/'records/VISUAL_REVIEW.md').open('a') as f:f.write(f'\n## Seventy-three-page editions — {now}\n\nRoot inspected the current CC0 physical pages40,47,50,51,54,56,57,60,63,65,66,67,68 and reader page66. No clipping, collision or illegibility was seen in this sample. The B7 credit paragraph and the finite-generation corollary heading were shortened or reflowed to remove measured15.27016pt and5.75752pt overflows. Both final logs have zero overflows, missing glyphs and undefined references. Full-page-by-page review is not claimed.\n')

search={'recorded_at_utc':now,'reviewer':who,'scope':'Bounded nearest-work search for Chapter5; no exhaustive-search or priority claim',
 'queries':['"localisateur" "réversible" "cofibre"','"fundamental localizer" "cofiber"','"acyclic classes" "cofiber" "two out of three"','site:mathoverflow.net nullification finite complex BCp','"nullification" "finite" "BCp" "Levy"','"reversible" "localizers" finite Bousfield','"Sullivan" "nullification" "finite complex" Moore Arone Mahowald','"nullification" "finite" "Levy" "Sullivan"','"BC_p" "finite" "nullification" "Moore"','"finite complex" "nullification" "Arone" "Mahowald"'],
 'primary_nearest_read':['Grothendieck XII75–78 and Cisinski4.2.19','Chacholski–Scherer26.8/26.9; full Section26 read by section writer','Levy2510.00262v1 first proof and Bousfield1996Prop3.1/Th3.3','Arone–Mahowald2.1/3.1/4.1 and their printed arguments; BHM3.1','Hopkins–Smith2.1; CCS7.1/7.2 with proof'],
 'additional_result_leads':[{'url':'https://mathoverflow.net/questions/328701/what-is-nullification-with-respect-to-an-eilenberg-maclane-space','read':'Search-result discussion read; Neisendorfer original not opened; no theorem imported from this lead'},{'url':'https://mathoverflow.net/questions/451947/proofs-of-serres-theorem-on-simply-connected-finite-cw-complexes','read':'Search-result discussion only; not an imported theorem'},{'url':'https://arxiv.org/abs/1612.02694','read':'Brantner–Heuts abstract lead; publisher PDF fetch failed; no full argument or exact theorem claimed read'}],
 'excluded_as_human_provenance':['TauCeti/Hexagon/AI project pages'],
 'comparison':'The human sources prove the individual periodicity, nullification, finite-CW and finiteness inputs. The printed text identifies the exact combinations used. No exact whole human theorem was found in these bounded searches; that observation is not a novelty claim.'}
(b/'records/reversible_recognition/ROOT_NEAREST_SEARCH.json').write_text(json.dumps(search,ensure_ascii=False,indent=2)+'\n')

# The single chapter-level reviews are admitted only after the present build
# and visual sample. Chapter3 remains pending its consolidated review.
g=b/'GATES.md'
assert '## Chapter 5 — Reversible recognition' not in g.read_text()
with g.open('a') as f:
 f.write('\n\n## Chapter 4 — Categorical paths: single whole-chapter admission\n\n'+now+'\n\n')
 f.write((work/'chapter4_review/CHAPTER4_GATES_REVIEW.md').read_text())
 f.write('\nThe proposed primary comparison is now printed. Both73-page editions pass the log gate and the new chapter pages were visually inspected as recorded in CHECKPOINT_03_VISUAL_REVIEW.json. Chapter4 is admitted as a whole at its nine-statement scope. The general strict-bifibration existence question remains open.\n')
 f.write(f'''

## Chapter 5 — Reversible recognition and primary acyclicity

Single whole-chapter review and admission: {now}. Principal writer:
GPT-6 Astra (OpenAI), ChatGPT Pro mode, supplementary_inventory.
Reviewer: {who}, distinct from that writer. The root's added
suspended-classifying-space countercontrol received a separate PASS from
supplementary_inventory. This is not human peer review or formal verification.

| Gate | Answer and evidence |
|---|---|
|0. Human provenance|All16 statements have exact provenance rows. The primary loci in Levy, Bousfield, Grothendieck, Cisinski, Thomason as proved by Chachólski–Scherer, Arone–Mahowald, Barthel–Heuts–Meier, Hopkins–Smith, Hatcher and Castellana–Crespo–Scherer were read at the recorded scope. Root checked the entire new application proofs and exact source statements/local arguments. The original Dold–Thom/Johnson/Mitchell–Priddy/André–Quillen papers were not thereby audited. Principal names occur in the abstract and introduction.|
|1. Useful result|The chapter identifies the categorical reversible closure by a usable pointed cofiber criterion, excludes every nonzero finite primary addition as a strict-intermediate construction, and replaces an unreliable ordinary-nullity exclusion by an exact bounded-suspension test. The unrestricted strict-intermediate question remains open.|
|2. Idea|Grothendieck constructions turn homotopy pushouts into sieve covers. Cofibers recover maps and relative Theorem A. Levy kills the positive primary infinite-loop layers of an odd-sphere Goodwillie tower; the periodic nullification comparison then forces a finite Moore space. Bousfield's suspension identity supplies exactly the missing desuspension closure.|
|3. Attacked step|Root checked empty-space cofibers, pointed versus unpointed colimits, the relative slice argument and the actual cube sequence. The earlier acyclic noncontractible example shows why contractible spaces alone do not satisfy reverse suspension. Ordinary homology classes and the total class are positive controls. The direct Moore-nullification argument checks the type-one case. All Goodwillie connectivity bounds and the arbitrary-finite-nullifier statement were checked. The separately reviewed A=Sigma BCp example proves why the unsuspended test fails.|
|4. Right statement|No accessibility assumption enters recognition. Every finite primary chromatic type is allowed. The finite-mod-p extraction permits divisible integral homology. The H-space clause requires finite Steenrod generation, not merely finite type. The bounded theorem retains its explicit GEM-nullity premise with no exponent/cardinality bound. Partial inherited entries were not promoted.|
|5. Nearest known work|The bounded external searches and inspected sources are in ROOT_NEAREST_SEARCH.json. The text explicitly compares the recognition with XIIProposition6, the finite result with the separate AM/BHM/Levy inputs, and the bounded test with Bousfield3.3. Their used local arguments were read; the original deep upstream inputs remain published imports. No novelty or exhaustive-search claim is made.|
|6. Reader usability|Sixteen quotable statements, definitions of cofibers, primary spaces, ordinary nullification, generated classes and R(L), full proofs and explicit boundaries are present. Both PDFs have73pages and no log defects; thirteen new CC0 pages and a reader page were actually viewed. The tome keeps its permitted subject title. The result-level abstract below states the findings.|
|7. Length|The chapter consolidates the recognition, spectral bridge and finite/bounded consequences in one proof dependency chain. It repeats only the short three-clause conclusion needed for one independently quotable inherited scope. It does not reproduce the full Goodwillie or nilpotence theories.|
|8. Reader cost|Keep this material in the consolidated tome. The strict-intermediate existence question is not solved, and the bounded search does not justify a novelty claim or a separate post. The proofs state the exact new deductions and their human inputs.|

### Result-level abstract

Reverse sieve excision for a fundamental localizer is equivalent to
detecting a functor by its pointed homotopy cofiber. The associated
aspherical classes are exactly the weak-equivalence-invariant classes
closed under pointed homotopy colimits and all three cofiber implications;
no accessibility hypothesis is required. Levy's connective theorem and
Bousfield's comparison place every connected primary infinite-loop space
in the reversible class generated by BCp. Combining this with
Arone–Mahowald's odd-sphere tower and Barthel–Heuts–Meier's finite-nullification
comparison shows that any nonzero finite primary addition generates the
entire primary homology class. Hatcher's finite-CW construction extends
this to spaces with nonzero finite total mod-p homology, and
Castellana–Crespo–Scherer's theorem gives the corresponding endpoint
alternative for the stated H-spaces. Finally, Bousfield's suspension
identity gives an exact bounded-suspension membership test whenever the
specified primary GEMs are ordinarily acyclic. The general existence of
a strict intermediate reversible localizer remains open.

Chapter5 is admitted as a whole at this16-statement scope. This admission
does not assert whole-tome completion or readiness to post.
''')
rows=tab(b/'INVENTORY.tsv')
for r in rows:
 if r['place'] in ['Chapter 4','Chapter 5'] and r['status']:
  r['processing_state']='admitted in whole chapter at exact printed scope '+now
write(b/'INVENTORY.tsv',rows)
(b/'records/CHAPTERS_4_5_ADMISSION.json').write_text(json.dumps({'at_utc':now,'chapters':{'4':9,'5':16},'review_records':['records/paths/chapter_review/CHAPTER4_GATES_REVIEW.md','records/reversible_recognition/ROOT_REVIEW.md','GATES.md'],'pdf_hashes':visual['pdf_hashes'],'ready_to_post':False},indent=2)+'\n')

# os.walk follows the explicitly retained cache symlinks, unlike Path.rglob.
# All human-source/extracted-input subtrees are pruned before visiting files.
excluded={'source_inspection','revloc_primary','recovered_originals','_check','__pycache__'}
for current,dirs,files in os.walk(work,followlinks=True):
 dirs[:]=[d for d in dirs if d not in excluded and 'preview' not in d]
 for name in files:
  p=Path(current)/name
  if p.suffix.lower() not in {'.py','.md','.tsv','.json','.tex','.bib','.log','.aux','.out'}:continue
  if name=='DER_LOCALIZERS_paper.tex' or '_preview' in name or name.startswith('review_fragment'):continue
  q=b/'records/work_in_progress'/p.relative_to(work);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
result=subprocess.run([sys.executable,'/tmp/SERIES_BOOK_VI/source_b/tools/tome_done.py','/tmp/SERIES_BOOK_VI/source_b'],cwd=b,capture_output=True,text=True)
(b/'build/COMPLETION_CHECK.txt').write_text(result.stdout+result.stderr)
status=(result.stdout+result.stderr).strip().splitlines()[-1]
resolved=[r for r in rows if r['source']=='index' and r['status']]
printed=[r for r in rows if r['source']!='index' and r['status'] and r['printed_label']!='not printed']
tiers=tab(b/'SOURCE_TIERS.tsv');census={k:sum(r['tier']==k for r in tiers) for k in 'abcd'}
assert len(resolved)==44 and len(printed)==74 and sum(census.values())==74
previous={'E:DER_LOCALIZERS:B5','E:DER_LOCALIZERS:B8','E:DER_LOCALIZERS:B10','E:DER_LOCALIZERS:B11','E:DER_LOCALIZERS:B7','E:DER_LOCALIZERS:B9','E:DER_LOCALIZERS:A2','E:REVLOC:C.2','E:REVLOC:D.3.3','E:DER_LOCALIZERS:A47','E:DER_LOCALIZERS:A341'}
movement='\n'.join('- '+r['source_id']+': '+r['reason'] for r in resolved if r['source_id'] in previous)
state=f'''44 indexed entries decided at exact scope;74 consolidated printed statements;two73-page editions. Chapters1,2,4,5 are admitted as wholes. Chapter3 has23 checked printed statements; its consolidated admission review is still in progress. Tome B is incomplete; Tome A remains unopened. Unchanged completion checker: `{status}`.'''
test=f'''Human-source census of74 printed statements: (a){census['a']}, (b){census['b']}, (c){census['c']}, (d){census['d']}. There is no tier(c) entry, so no statement from an available human source has been classified as model memory. No classified entry's human provenance rests on AI material; prior AI deductions are credited separately. Pending inventory rows are not silently included in that census.'''
(b/'REPORT.md').write_text(f'''INCOMPLETE

# Book VI, Tome B — checkpoint03

{now}

{state}

## Mathematical movement since checkpoint02

{movement}

The new path and primary chapters have now received their whole-chapter admission. The proper-class factorization clause, the unrestricted strict-bifibration existence question, the specific sphere-null closure dependencies, and the strict-intermediate reversible-localizer question remain unresolved at their stated scopes. The current free-bifibration candidate has a proposed fundamental-group comparison in WIP; it has not been promoted into a general existence result or an inventory decision.

## Verification and corrections

Both PDFs compile with zero overfull boxes, missing characters and undefined references after two measured line corrections. Actual distributed visual samples and hashes are in CHECKPOINT_03_VISUAL_REVIEW.json. The total-case application in Corollary3.20 was corrected during distinct-worker review: the single discrete two-point interval suffices; a generating set of arrows is not a set of intervals. Its correction and PASS are retained as separate dated events. The old checkpoints are immutable.

The new recognition proof treats empty spaces, relative Theorem A, the full cube and both directions of the aspherical correspondence. The finite-addition proof checks the exact finite-nullification hypothesis and every connectivity bound. The bounded test includes an independently checked example showing why failure of unsuspended nullification is insufficient. Full upstream proofs of imported deep human theorems are not claimed audited.

## Source test

{test}

## Remaining work

Most inventory entries still await statement-level adjudication; no bulk pending-to-open conversion was made. Complete the whole-chapter review of Chapter3, continue the sphere-null separator and reversible operations, and test the homology gate for the actual free-bifibration candidate. The first formal movement review is due about03:45–03:49UTC. This timed save is not that review and does not stop work. The incoming telegram folder was empty at03:03:21UTC immediately before this package preparation.
''')
(b/'README.md').write_text('# Book VI, Tome B\n\n'+state+'\n\nRead REPORT.md, INVENTORY.tsv, PROGRESS_LEDGER.md, GATES.md and the dated source/check records for the exact scope. TOME.pdf is the CC0 edition; TOME_WITH_HIS_TEXT.pdf is the annotated reader edition. Build scripts use the unchanged tools/styles in the supplied Tome B package. External source PDFs and the private repaired TeX runtime are not redistributed.\n')
with (b/'PROGRESS_LEDGER.md').open('a') as f:f.write(f'\n## Scheduled checkpoint03 — {now}\n\n{state}\n\nActual row movement since checkpoint02:11 exact-scope decisions, listed in REPORT.md; Chapters4/5 admitted as wholes. Source records, gates, layouts and saves are not counted as mathematical movement. First formal three-hour review is still due03:45–03:49UTC.\n')
with (b/'TOME_PLAN.md').open('a') as f:f.write(f'\n## Current written scope — {now}\n\nFive chapters,74 formal statements:18excision,8Kan extensions,23intervals,9strict paths,16reversible-primary results. Chapters1/2/4/5 admitted; Chapter3 consolidated review pending. All further source inventory remains active.\n')
with (b/'REFEREE.md').open('a') as f:f.write(f'\n## Current check boundary — {now}\n\nNew distinct-worker checks cover every added proof at its exact scope. Whole-chapter reviews4/5 and the actual73-page production gate are in GATES.md and the dated receipts. No whole-tome referee report or full-page-by-page visual audit is claimed.\n')
out=root/'SERIES_BOOK_VI_checkpoint_03_out.md'
out.write_text(f'''# SERIES_BOOK_VI — checkpoint03

{now}. Work continues on Tome B. Tome A remains unopened. No incoming telegram was present.

## State and movement

{state}

Since checkpoint02:11 additional indexed decisions and36 additional consolidated printed statements. The new path and primary chapters are admitted. The all-interval theorem identifies the aspherical core and the properness recognition boundary; the slice criterion separates recognition from completeness. The cofiber theorem identifies the reversible localizer without accessibility. The finite-addition theorem covers every nonzero finite primary complex; Bousfield's identity gives the exact bounded-suspension test.

{movement}

## Human-source test

{test}

## Checked limits and next gates

Both73-page editions have zero overfull boxes, missing characters or undefined references. The actual distributed page sample and hashes are recorded. The total-case single-interval application was corrected and separately reviewed. Builds, source checks and packaging are not counted as additional mathematical movement.

The strict-bifibration existence problem and the strict-intermediate reversible-localizer problem remain open. For the current free-bifibration candidate, the proposed localization/fundamental-group calculation leaves integral acyclicity to be established and has not been admitted as a universal existence theorem. The sphere-null separator and the remaining closure operations are the next primary-localizer dependencies. The archive includes all authored proofs, data, scripts, decisions and WIP, with source/input caches excluded. The first formal movement review remains due03:45–03:49UTC; work resumes immediately after this timed save.
''')
manifest={'checkpoint':3,'created_at_utc':now,'status':'INCOMPLETE; continuing','counts':{'inventory':len(rows),'indexed_decisions':44,'printed_statements':74,'pdf_pages':pages},'tiers':census,'completion_check':status,'entries':[]}
for p in sorted(root.rglob('*')):
 if not p.is_file() or p.name=='CHECKPOINT_MANIFEST.json' or '__pycache__' in p.parts or 'preview' in p.parts:continue
 if re.fullmatch(r'SERIES_BOOK_VI_checkpoint_0[12]_out\.md',p.name):continue
 manifest['entries'].append({'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':sha(p)})
(root/'CHECKPOINT_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
zpath=Path('/tmp/SERIES_BOOK_VI/SERIES_BOOK_VI_checkpoint_03.zip')
with zipfile.ZipFile(zpath,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for e in manifest['entries']:z.write(root/e['path'],'SERIES_BOOK_VI/'+e['path'])
 z.write(root/'CHECKPOINT_MANIFEST.json','SERIES_BOOK_VI/CHECKPOINT_MANIFEST.json')
print(json.dumps({'zip':str(zpath),'bytes':zpath.stat().st_size,'sha256':sha(zpath),'files':len(manifest['entries'])+1,'tiers':census,'completion':status,'out':str(out)},indent=2))
