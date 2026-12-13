"""Immutable second timed checkpoint. Authored work only; no source-library copies."""
from pathlib import Path
import csv, json, hashlib, shutil, zipfile, datetime, subprocess, sys, re

b=Path(__file__).resolve().parents[1]; root=b.parent
work=Path('/workspace/scratch/09f3b1492ff9/work')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def readtab(p):
    return list(csv.DictReader(p.open(),delimiter='\t'))
def writetab(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)

# Replace generic processing reasons with the mathematical reason for each decision.
reasons={
'lem:derivator-mates-pasting':'The units and counits give the pasted canonical comparison; conjugation by the two adjunction isomorphisms gives the stated invertibility test.',
'prop:derivator-adjoint-cofinality':'An adjoint functor gives terminal or initial comma objects in the specified variance; the pointwise Kan formulas prove the asserted comparison.',
'cor:derivator-endpoint-variance':'The endpoint sufficiency follows from the comma formula, and represented derivators of sets and opposite sets establish necessity.',
'prop:derivator-fully-faithful-kan':'The identity comma object makes the extension unit or counit invertible; the assertion concerns the two extensions, not restriction.',
'prop:derivator-comma-exactness':'The explicit adjunction between the iterated comma categories proves exactness for the canonical mate.',
'prop:derivator-fibration-base-change':'Cartesian or cocartesian lifts give the required comma comparison in the stated placements; their variance was checked separately.',
'thm:derivator-three-base-change-forms':'Comma factorization and canonical-mate pasting prove both implications under Der2 and Der3; Der1 is not used.',
'prop:derivator-mate-orientation-control':'The empty corner over the walking arrow gives an isomorphism in one orientation and the noninvertible map from the empty set in the other.',
'thm:interval-factorization':'Bounded monomorphisms and the small-object argument give both factorizations for a set of intervals; proper-class cellular inclusion is proved separately without claiming a proper-class factorization.',
'prop:interval-recognition':'The retract arguments prove the equivalence of the three recognition criteria once the two stated weak factorization systems are present.',
'prop:interval-empty-obstruction':'Every horn preserves support, whereas the inclusion of the empty object in a point is weak for the accessible total localizer.',
'prop:interval-wedge':'Pointed coproducts and pushout decomposition identify the horn lifting classes for a set of intervals and its wedge; the unproved non-total application is excluded.',
'prop:all-intervals-preserve-support':'Lifting against each subterminal inclusion forces every map of the double lifting orthogonal to preserve support, with no smallness assumption.',
'thm:delta-arrow-support-obstruction':'The category of simplices product calculation proves the strict-test hypothesis, while the displayed inclusion between representables creates support and cannot be interval-generated.',
'thm:equivariant-all-intervals-fail':'The chaotic free group nerve lifts every sectioned horn by extending equivariant vertex maps, but its cone inclusion cannot lift because it would create a fixed vertex.',
'thm:total-simplicial-intervals':'The discrete two-point interval identifies the right class explicitly; the countable displayed generators and the empty-source test prove both left-class equalities.',
'lem:perfect-group-interval-lifting':'The explicit fundamental-groupoid lift kills perfect interval loops and matches the prescribed subobject without assuming its induced groupoid functor is faithful.',
'lem:baumslag-solitar-homology':'The normal form identifies the nonzero abelian kernel, and the aspherical degree-two mapping torus computes the integral homology isomorphism.',
'prop:all-acyclic-intervals-insufficient':'The metabelian group quotient lifts every acyclic-interval horn; its mapping-cylinder weak monomorphism fails a lift because the induced fundamental-group identity cannot factor through that quotient.',
'prop:accessible-complete-generators':'Cisinski supplies a set of complete trivial-cofibration generators; weak saturation and lifting show that adding already trivial interval horns leaves this class unchanged.'}
rows=readtab(b/'INVENTORY.tsv')
for r in rows:
    if r['source']=='printed statement' and r['printed_label'] in reasons:r['reason']=reasons[r['printed_label']]
writetab(b/'INVENTORY.tsv',rows)

# Non-rendered bibliographic verification fields; the printed bibliography is unchanged.
p=b/'TOME_references.bib'; t=p.read_text()
for key in ['Cisinski2006','GrothendieckDerivateursXIX','BerrickCasacuberta1999']:
    t=re.sub(r'(@\w+\{'+key+r',\n)(?! keywords=\{verified\})',r'\1 keywords={verified},\n',t)
p.write_text(t)
prov=readtab(b/'PROVENANCE.tsv')
for r in prov:
    if any('['+lab+']' in r['statement'] for lab in ['prop:all-intervals-preserve-support','thm:delta-arrow-support-obstruction','thm:equivariant-all-intervals-fail','thm:total-simplicial-intervals']):
        r['checked_by']='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; alpoge_source_audit, distinct from the extension writers; targeted review and prior statement-only total-case check'
        r['checked_at']='2026-12-10T02:08:41.117859+00:00'
    if '[thm:delta-arrow-support-obstruction]' in r['statement']:
        r['names']='Cisinski; Quillen'
        if 'Quillen ordinary simplicial' not in r['locators']:r['locators']+='; Quillen ordinary simplicial model theorem via Cisinski Theorem2.1.42p100'
        if 'Quillen credit is through' not in r['read']:r['read']+=' Quillen credit is through Cisinski; no separate reading of the original Quillen proof is claimed.'
writetab(b/'PROVENANCE.tsv',prov)

# Copy all reproducible authored research; fetched texts and extracted inputs stay outside.
excluded={'source_inspection','revloc_primary','recovered_originals','_check','__pycache__'}
for p in work.rglob('*'):
    if not p.is_file() or excluded.intersection(p.parts):continue
    if p.suffix.lower() not in {'.py','.md','.tsv','.json','.tex','.bib','.log','.aux','.out'}:continue
    if p.name=='DER_LOCALIZERS_paper.tex' or '_preview' in p.name or p.name.startswith('review_fragment'):continue
    q=b/'records/work_in_progress'/p.relative_to(work);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
for sub in ['localizers_homology','localizers_extensions','localizers_generators']:
    dest=b/'records/intervals'/sub
    for p in (work/sub).glob('*'):
        if p.is_file() and p.suffix in {'.md','.tsv','.json'}:
            dest.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest/p.name)

result=subprocess.run([sys.executable,'/tmp/SERIES_BOOK_VI/source_b/tools/tome_done.py','/tmp/SERIES_BOOK_VI/source_b'],cwd=b,capture_output=True,text=True)
(b/'build/COMPLETION_CHECK.txt').write_text(result.stdout+result.stderr)
status=result.stdout.strip().splitlines()[-1]
resolved=[r for r in rows if r['source']=='index' and r['status']]
printed=[r for r in rows if r['source']!='index' and r['printed_label']!='not printed' and r['status']]
tiers=readtab(b/'SOURCE_TIERS.tsv'); census={k:sum(r['tier']==k for r in tiers) for k in 'abcd'}
assert len(resolved)==33 and len(printed)==38 and len(rows)==4736
audit=json.loads((b/'build/BUILD_AUDIT.json').read_text())
visual={'reviewed_at_utc':now,'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',
 'current_physical_pages':{'TOME':[29,33,36,37,39,40],'TOME_WITH_HIS_TEXT':[36]},
 'result':'No clipping, collisions or illegibility in this sample. The formerly overflowing paragraph on physical page33 is fixed. Earlier source panels were inspected at the prior two-chapter admission.',
 'pdf_hashes':{k:v['pdf_sha256'] for k,v in audit['final'].items()},'full_page_by_page_review':False}
(b/'records/CHECKPOINT_02_VISUAL_REVIEW.json').write_text(json.dumps(visual,indent=2)+'\n')
with (b/'records/VISUAL_REVIEW.md').open('a') as f:f.write(f'\n## Forty-page editions — {now}\n\nThe root viewed current CC0 physical pages 29, 33, 36, 37, 39 and 40, and reader page36. No clipping, collisions or illegibility was seen. The 14.08385pt overflow in the prior 37-page build was corrected by shortening the source-credit paragraph; both current logs have zero overfull boxes, missing characters and undefined references. The exact current hashes and sample are in CHECKPOINT_02_VISUAL_REVIEW.json. This distributed sample does not claim that every page was viewed.\n')

(b/'REPORT.md').write_text(f'''INCOMPLETE

# Book VI, Tome B — checkpoint 02 report

State at {now}. Work continues. The unchanged completion checker reports `{status}`; its full output is in `build/COMPLETION_CHECK.txt`. Tome A has only been retrieved and hashed, never opened or unpacked.

## Mathematical movement

The inventory has 4,736 rows: 4,623 indexed entries, 75 relevant draft ideas and 38 consolidated printed statements. Exactly 33 indexed rows have decisions at their stated scopes. Since checkpoint01, three derivator-axiom entries and six localizer entries have been decided. The printed statements are not counted again as indexed decisions.

Chapter1 has 18 statements and Chapter2 has eight; both were admitted as whole chapters in the dated receipt CHAPTERS_1_2_ADMISSION.json. Chapter3 currently has 12 checked statements. Its final whole-chapter admission is pending the two-endpoint and source-comparison sections now under review. No whole-volume reading or admission is claimed.

Chapter2 proves the canonical adjunction and base-change comparisons, including the equivalence of three forms under Der2 and Der3 and a control for the two mate orientations. Chapter3 proves set-sized interval factorization and recognition, support and equivariant obstructions, the exact total simplicial classification, the integral-homology counterexample for every class of acyclic intervals under both left-class conventions, and complete generators for accessible localizers. Its homology witness uses the metabelian group quotient and an explicit mapping cylinder; this is a checked realization of the known difference between plus construction and homological localization.

The general strict-bifibration existence question and strict intermediate reversible-localizer question remain open here. The original proper-class factorization scope and the non-total aspherical-core/properness assertion remain unresolved. Candidate-specific bifibration and Levy-derived reversible-closure drafts are preserved with their review limits. An exclusion of one candidate or an unreviewed implication does not close the general question.

## Editions and correction of checkpoint01

Both editions now have 40 pages. Current final logs have no overfull boxes, missing characters or undefined references. Actual inspected pages and PDF hashes are recorded in CHECKPOINT_02_VISUAL_REVIEW.json. Chapter3 is still a working chapter despite the successful builds.

Checkpoint01 had two source-layer alignment defects: the English block for the reverse-excision theorem came from the preceding proof, and the sphere-margin English block was empty. The supplied extractor assumes equal physical French/English line numbers. HIS_ALIGNMENTS.tsv and our post-extraction align_his.py now apply the independently identified English ranges. The earlier ZIP is preserved unchanged; this checkpoint carries the correction. No mathematical proof depended on those incorrect English selections.

## Human-source census

Unit: the 38 printed statements. Tier(a): {census['a']}; tier(b): {census['b']}; tier(c): {census['c']}; tier(d): {census['d']}. All human inputs to the compound tier(d) statements were accessed at their recorded loci. There is no tier(c) entry and no model-memory-only source to search; no classified entry rests on AI material as its human provenance. Earlier AI inputs are credited separately. This census does not label the pending inventory as researched.

## Outstanding production and scope

The full completion gate correctly rejects thousands of undecided rows. The supplied checker also mistakes two required results-library URL domains for a transcription attribution; OPEN_DECISIONS.md records the exact conflict. No checker has been modified. All new bibliography entries now carry non-rendered verification fields. The generic printed-row reasons were replaced by statement-specific mathematical grounds; this is a record repair, not new mathematical movement.

All three initially missing attachments were recovered from the specified Drive source; B and A match their supplied manifest hashes. No incoming telegram was present at the listing preceding this checkpoint. The first formal progress review remains due about 03:45–03:49 UTC; this timed checkpoint is not that review. The next scheduled checkpoint is approximately 03:00–03:04 UTC.
''')

with (root/'PROGRESS_LEDGER.md').open('a') as f:f.write(f'''\n## Checkpoint02 — {now}\n\nNine indexed decisions have been added since checkpoint01: three derivator entries and six localizer entries. Totals:33 indexed decisions and38 consolidated printed statements. Chapters1 and2 were admitted; Chapter3 is written at its present12-statement scope, with two further sections pending review. No main general open question is claimed solved. Source reads, builds, record repairs and this checkpoint are not counted as mathematical movement. The first formal three-hour progress review is not yet due. Tome A remains unopened. No telegram was present.\n''')
for fname,content in {
'NEW_FINDINGS.md':r'''Chapter2 expands the canonical-map proofs for adjunctions, comma exactness and fibration base change; the equivalence uses Der2 and Der3. Chapter3 establishes support and equivariant obstructions even for proper classes of allowed intervals, the total simplicial classification, and an integral-homology obstruction under both \(TC_{\rm cell}\) and \(TC_{\rm lift}\). These statements have no priority claim. Full proofs and exact credits are in the chapters and PROVENANCE.tsv.''',
'TOME_PLAN.md':'Chapters1 and2 are admitted. Chapter3 currently contains12 checked statements on interval generators; the two-endpoint example and the Cisinski book/thesis comparisons are the next sections. Strict path bifibrations and reversible localization remain active research chapters; their drafts are preserved, not represented as final coverage.',
'NOTATION.md':r'''Chapter3 distinguishes \(\operatorname{wsat}(H)\) from \(l(r(H))\). They agree for a set of generating horns by the small-object argument; proper-class assertions are separately proved. Cisinski total asphericity in the product-test argument is not identified with the ordinary-final-target convention studied in Chapter1.''',
'DECISIVE_STEPS.md':'New decisive steps: canonical-mate identification in the comma-factorization converse; subterminal lifting to detect support; equivariant vertex extension into the chaotic regular-group nerve; perfect fundamental-group killing for acyclic interval horns; the mapping-cylinder kernel contradiction. The groupoid lift is checked without assuming faithfulness of the induced subobject groupoid functor.',
'REFEREE.md':'Chapters1 and2 have the dated whole-chapter admission receipt. Chapter3 has distinct-worker targeted reviews, including the perfect-group lifting proof and all four interval extensions, and a statement-only independent proof of the total simplicial classification. These do not constitute a full-tome referee reading. The newest two-endpoint and source-comparison drafts are not yet admitted.'}.items():
    with (b/fname).open('a') as f:f.write('\n\n## Checkpoint02 update\n\n'+content+'\n')

newids={'E:BISITE:F.1','E:DER_EDITORS_ANSWERS:I.6','E:DER_EDITORS_ANSWERS:I.8','E:DER_LOCALIZERS:B2','E:DER_LOCALIZERS:B3','E:DER_LOCALIZERS:B4','E:DER_LOCALIZERS:B6','E:DER_LOCALIZERS:B12','E:DER_LOCALIZERS:B13'}
newlist='\n'.join('- '+r['source_id']+' — '+r['status']+'; '+r['printed_label'] for r in resolved if r['source_id'] in newids)
out=root/'SERIES_BOOK_VI_checkpoint_02_out.md'
out.write_text(f'''# SERIES_BOOK_VI — checkpoint02\n\n{now}. Work continues on Tome B; Tome A remains unopened. No incoming telegram was present.\n\n## State and actual movement\n\n33 indexed entries decided, nine more than checkpoint01;38 consolidated printed statements in two40-page editions. Chapters1 and2 are admitted. Chapter3 currently contains12 checked statements, with its final whole-chapter admission pending. Completion check: `{status}`.\n\n## Exact newly decided scopes\n\n{newlist}\n\nThe proper-class factorization clause, the non-total aspherical-core/properness assertion, the strict-bifibration existence question and the strict intermediate reversible-localizer question remain open at their original scopes. Candidate-specific obstructions and unreviewed drafts do not close them.\n\n## Corrections and their tests\n\nThe interval obstructions now cover both cellular weak saturation and the double lifting orthogonal, including all permitted intervals. Tests use subterminal maps, the chaotic regular-group nerve and an explicit integral-homology mapping cylinder. The total simplicial case has an independent statement-only re-proof and a countable generating set. The homology proof has a separate targeted referee check.\n\nCheckpoint01's two English source selections were incorrect because the supplied extractor reused French physical line numbers. The new alignment table selects the exact English passages; both corrected bilingual panels were visually inspected in the two-chapter edition. The old ZIP remains unchanged. This corrects the reader layer, not a mathematical theorem. The current40-page PDFs have zero overfull boxes, missing characters and undefined references; their actual visual samples are recorded.\n\n## Human-source test\n\nCensus of38 printed statements: tier(a){census['a']}; tier(b){census['b']}; tier(c){census['c']}; tier(d){census['d']}. There is no tier(c) entry, hence no entry stated in an available human text has been classified as model memory. No classified entry's human provenance rests on AI material; prior AI work is separately credited. This census excludes pending inventory rows.\n\n## What would move remaining questions\n\nAn exact comparison proving nerve equivalence for the ordinary free-bifibration unit would advance the current strict-bifibration candidate. The non-total interval assertion needs a complete-anodyne recognition argument or a counterexample, beyond small generation. A proof or counterexample to the strict intermediate reversible-localizer question would move its original scope. These source requests do not suspend work.\n\nThe checkpoint contains all authored text, proofs, drafts, data, scripts and records, excluding unchanged inputs and fetched human sources. First formal progress review remains due about03:45–03:49UTC; this save is not that review.\n''')

manifest={'checkpoint':2,'created_at_utc':now,'status':'INCOMPLETE; continuing','counts':{'inventory':len(rows),'indexed_decisions':len(resolved),'printed_statements':len(printed),'pdf_pages':40},'tiers':census,'completion_check':status,'entries':[]}
for p in sorted(root.rglob('*')):
    if not p.is_file() or p.name=='CHECKPOINT_MANIFEST.json' or '__pycache__' in p.parts or 'preview' in p.parts:continue
    if p.name=='SERIES_BOOK_VI_checkpoint_01_out.md':continue
    manifest['entries'].append({'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(root/'CHECKPOINT_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
zpath=Path('/tmp/SERIES_BOOK_VI/SERIES_BOOK_VI_checkpoint_02.zip')
with zipfile.ZipFile(zpath,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for e in manifest['entries']:z.write(root/e['path'],'SERIES_BOOK_VI/'+e['path'])
    z.write(root/'CHECKPOINT_MANIFEST.json','SERIES_BOOK_VI/CHECKPOINT_MANIFEST.json')
print(json.dumps({'zip':str(zpath),'bytes':zpath.stat().st_size,'sha256':hashlib.sha256(zpath.read_bytes()).hexdigest(),'files':len(manifest['entries'])+1,'tiers':census,'completion':status},indent=2))
