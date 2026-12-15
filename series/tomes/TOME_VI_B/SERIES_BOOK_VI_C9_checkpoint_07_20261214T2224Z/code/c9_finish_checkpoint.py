#!/usr/bin/env python3
"""Close actual checkpoint records after both builds and visual readings."""
import argparse,csv,datetime,hashlib,json,re,subprocess,sys
from pathlib import Path
from c9_record_result import B,read,current_original_decisions
from c7_build_edition import source_hashes

p=argparse.ArgumentParser();p.add_argument('--number',type=int,required=True);a=p.parse_args()
cp=a.number;tag=f'checkpoint{cp:02d}';now=datetime.datetime.now(datetime.timezone.utc).isoformat()
boundary=json.loads((B/f'records/c9_{tag}_source_boundary.json').read_text())
assert source_hashes()==boundary['source_hashes']
reports={s:json.loads((B/f'records/build_current/{tag}_{s}_lua.json').read_text())
         for s in ('TOME','TOME_WITH_HIS_TEXT')}
for s,r in reports.items():
 assert r['build_success'] and r['source_hashes_unchanged']
 assert not any(r[k] for k in ('overfull_gt_2pt','missing_characters','undefined','errors','rerun'))
 assert r['source_manifest_sha256']==boundary['source_manifest_sha256']
 assert hashlib.sha256((B/(s+'.pdf')).read_bytes()).hexdigest()==r['pdf_sha256']
measure=json.loads((B/'records/current_pdf_checks.json').read_text())
assert measure['checkpoint']==cp
assert not measure['missing_library_labels'] and not measure['edition_number_mismatches']
for s in reports:assert not measure[s]['flagged_lines']
for edition in ('public','reader'):
 path=B/f'records/c9_{tag}_{edition}_visual_review.json'
 assert path.is_file(),path
 review=json.loads(path.read_text())
 assert review.get('completed') is True,review
assert hashlib.sha256((B/'tools/tome_done.py').read_bytes()).hexdigest()=='b1f213ef76e52bced1cb51b20fac8b9eb04167f75a23d8a7742c5c538ce734ad'
run=subprocess.run([sys.executable,'tools/tome_done.py',str(B.parents[1]/'inputs/TOME_VI_B')],cwd=B,capture_output=True,text=True)
checker=B/f'records/c9_{tag}_canonical_checker.txt'
checker.write_text(run.stdout+run.stderr)
assert run.returncode==0,(run.returncode,run.stderr)
assert 'not complete:' in run.stdout,'This checkpoint does not assert whole-tome completion.'
_,inv=read('INVENTORY.tsv');_,events=read('CHECK_EVENTS.tsv');_,st=read('STATEMENT_STATUS.tsv')
original=[r for r in inv if r['source']=='index'];pending=sum(not r['status'] for r in original)
opened=sum(r['status'].startswith('open') for r in original)
dec=current_original_decisions(inv,events)
assert len(dec)==boundary['original_decisions']
new_rows='; '.join(r['row_id']+' — '+r['source_id'] for r in dec)
pdftext='; '.join(f"{s}.pdf: {r['pages']:,} pages, {r['pdf_bytes']:,} bytes, SHA256 {r['pdf_sha256']}" for s,r in reports.items())
measurement='; '.join(f"{s}: {measure[s]['lines']:,} measured lines, {measure[s]['flagged_lines']} right-edge flags, {len(measure[s]['rendered_pages'])} selected pages" for s in reports)
extra_math=''
if cp>=2:
 extra_math='''The fourteen-source-arrow result B967 is now printed with its stronger conclusion: every rational degree-two product vanishes for an arbitrary finite nonempty act, with no total-state bound. Its actual full inclusion deletes the one-row object by a displayed comma contraction and retains a corner of order at most eight.

The two five-object originals B761 and B762 are now printed. A stronger theorem gives zero degree-two products over every commutative coefficient ring through twenty-three arrows, retaining the already proved rational and binary result. The full-object partition proof and a separate explicit three-cochain primitive through nineteen arrows are both retained. A fresh Cartesian reconstruction of the original finite method checks all 29,041 associative tables through twenty-one arrows, 4,769,794 identity-inclusive associativity equations, and 13,448 ordered basis products. Its 532 selected orbits and 13,382 strict typed triples agree with the historical selected scope. The historical producer programs were unavailable; the complete new implementation and literal table streams are retained, and no execution of missing code is claimed.

The inherited commuting-image lemma has also been corrected to its actual five-case disjunction. The displayed residual pair satisfies none of the first four alternatives: its common centralizer consists only of the identity. Root and a separate worker checked this exact witness. Finding C9-SF-FINMON-001 records the false initial wording, the corrected statement, and the continued validity of every proof using all five cases.
'''
four=next(r for r in original if r['row_id']=='B-00900')
resume=('B900 has a complete structural first proof and a printable working draft. Its distinct historical enumeration route is being compared with the available later producer package; the original literal certificates are not certified here. The entry remains pending until source comparison and integration are finished. The full current derivations are in the retained four17 notes.' if not four['status'] else 'B900 is now decided at the exact scope recorded in the inventory and its full printed proof; continue from the current mathematical ledger and the remaining original entries.')
by_id={r['row_id']:r for r in original}
if cp>=3:
 extra_math+='''
The exact four-object assertion B900 is now proved through seventeen arrows by a complete structural argument. All five branches are printed, including every strong-component configuration and every ordered support, with corner orders five, six and seven treated explicitly. The large-corner result is used only at its proved threshold eight. The distinct historical census method is retained with its source-reported counts and exact available-code scope; its absent literal table and certificate streams were neither verified nor rerun. The structural proof uses none of those historical counts.

B889 now proves every rational degree-two product is zero for a linear three-object category with semisimple first two corners, endpoint order at most six, and bounded rational homology. The two complete statement-first derivations and the matching complete original proof are consolidated with the actual coefficient-graph, opposite-action and cofiber maps. The collapse gives a degree-two cohomology surjection and a homology isomorphism in degrees at least three, precisely as used. Its source has an exact hyperlink and no assigned numeric Results Library slot.

Four star assertions B938, B957, B960 and B963 are now printed. B938 is strengthened to central order twelve with unrestricted crossing sets and leaf count. Contractible centers exclude projective-plane homotopy type through eighteen arrows; projective central modules exclude it through twenty-two. The latter proof includes a complete nineteen-arrow ordinary-act obstruction carrying the integral primitive square and every finite-group restriction, with no finite-CW assumption on the intermediate arm. Its final five-state case has an explicit quotient map and a proved wedge with a two-sphere. Both different proofs of the small-center assertion B963 are retained. The original B960 good-prime argument is also retained. The now fully proved twenty-arrow terminal criterion completes that distinct deduction; its historical source census remains attributed at the recorded verification scope.
'''
 orbit_ids=('B-00755','B-00797','B-01026','B-01027')
 if all(by_id[k]['status'] for k in orbit_ids):
  extra_math+='\nThe full-column kernel, two-column integral sequence, actual sphere-wedge comparison and finite-target detection originals are now printed. Their module/Tor and direct mapping-cone methods are retained, including the literal arbitrary-monoid scopes and the finite-monoid compression clause.\n'
 else:
  resume+=' The core-quotient notes contain separate complete integral-chain and direct topological derivations for B755/B1026/B1027, with the full-column extension B797. All four originals and the printable draft have been fully read; the final comparison records the arbitrary-monoid scopes and both complete methods. Integrate these four entries after this checkpoint closes; only printed entries are counted above.'
 if by_id['B-00758']['status']:
  extra_math+='\nThe twenty-arrow finite-target criterion B758 is now decided at the exact scope of its printed proof, including the declared role of inherited universal binary cup certificates.\n'
 else:
  resume+=' B758 has two complete independent first derivations, both read in full, and a printable strengthening that removes the good-prime Betti premise. Its complete original census route is being compared at its exact evidence scope after both first derivations were saved. The new proof uses the existing checked C7 binary cup certificates; no existing finite computation is being rerun for a receipt. Finish that comparison and integrate the exact original corollary together with the stronger theorem after this checkpoint closes.'
if cp>=4:
 if by_id['B-00843']['status'] and by_id['B-00848']['status']:
  extra_math+='\nB843 transports every integral second-class finite-group restriction through the literal orbit quotient and its compression. B848 gives both projective opposite-corner bounds, through21arrows with sinkorder≥2 and through22with sinkorder≥3. The stronger three-condition and the original good-prime four-condition deductions are both complete.\n'
 if by_id['B-00857']['status']:
  extra_math+='\nB857 now proves the exact constant-star graph quotient and its rational second-cohomology pullback isomorphism at the original arbitrary-monoid scope. The direct annihilating-actor argument and the original transition-component argument are both printed with the actual graph-chain, action-bar and cofiber maps.\n'
 if by_id['B-00962']['status'] and by_id['B-00959']['status']:
  extra_math+='\nThe singleton/two-state star B962 is now printed with three complete methods: projective two-point cover, direct classified-action cofiber, and original mixed-bar cofiber. Its separate strengthening allows every opposite corner of order at most five and any finite central monoid. B959 retains the exact eight-one-five profile and its separate direct seventeen-arrow-star deduction.\n'
 resume='Continue from the current original inventory and the latest complete mathematical notes. Only integrated entries are counted above. The source-comparison records state the actual exposure and verification scope of every current proof.'
if cp>=5:
 if all(by_id[k]['status'] for k in ('B-00853','B-00864','B-00890')):
  extra_math+='\nB853 is printed for the original arbitrary-category scope, retaining both natural-transformation directions and the distinct comma-category proof. B864 is printed with its fully proved extension to every nonempty right ideal of an arbitrary monoid: the actual action-groupoid functor is full and preserves components and all right-action labels. B890 is printed with its projective-sink orbit quotient and exact seven-source-arrow obstruction. The separate historical 43-table method is retained in full at the source-reported scope; its missing producer matrices were not rerun or certified.\n'
 for key,description in (
  ('B-00847','The projective-initial singleton-middle result B847 has its exact original conclusion and the separately independently reproved unconditional order-eleven strengthening. The actual orbit-chain comparison, middle-object retraction and opposite-category homeomorphism are explicit; the arbitrary-state extension and distinct residual algebra proofs are retained. Its source finding credits the earlier December 3 applicability-gap notice and supplies a literal witness and complete repair.'),
  ('B-00865','B865 gives the exact four-state right-zero reduction at the original arbitrary-source-monoid scope. Its actual quotient and retract functors, projective-cover proof, distinct moving-actor proof and original unicyclic proof are retained, with the finite minimum deduced through the actual ordinary-act comparison.')):
  if by_id[key]['status']:
   extra_math+='\n'+description+'\n'
  else:
   resume+=' '+key+' remains unprinted at this boundary; its complete saved derivations and actual source-comparison progress are retained for continued work.'
if cp>=6:
 for key,description in (
  ('B-00879','B879 now proves the row-projective-dimension-one cup obstruction for every right act, including empty and infinite acts, with nontrivial minimal groups allowed. The exact quotient, compression, contracted algebra and row module are specified. Both group-case arguments, the regular-act retraction, and the global coboundary construction are retained. C9-SF-FINMON-003 supplies the literal empty-act witness and repairs the standalone indexed proof at its actual scope.'),
  ('B-00952','B952 retains the exact finite singleton profile and its dual, and proves the stronger one-orbit result with arbitrary middle corner and remaining arrow sets. The order-two augmentation splittings and actual B847 maps are displayed; the original unnamed proposition is not given an invented historical label.'),
  ('B-00866','B866 retains its exact original finite statement and proves the arbitrary-source extension with the original three crossing states. The literal quotient, section and natural transformation give an actual homotopy equivalence. The distinct four-state deduction, equivariant mixed-bar comparison, original common-retraction/suspension proof and tree-groupoid argument with its exact integral bar degrees are printed.')):
  if by_id[key]['status']:
   extra_math+='\n'+description+'\n'
  else:
   resume+=' '+key+' remains at the exact unprinted state recorded in its retained notes and current inventory.'
if cp>=7:
 for key,description in (
  ('B-00862','B862 retains both original bounds and all their distinct state-count and bounded-nine/ten proofs. Its separate unconditional theorem proves every rational degree-two product zero for a three-element sink through source order11, including empty states; the nonexceptional sink permits arbitrary state cardinality. The literal terminal chain homotopy and opposite construction, seven-table and row-group averages, every core branch and stronger right-zero sum bound are printed.'),
  ('B-00947','B947 proves the exact ordinary-cone comparison for arbitrary source monoids and sinks through order4: the original crossing set has exactly3states, the sink fixes each state, and the displayed quotient is an actual homotopy equivalence. The integral retract and primitive-square routes, distinct moving-actor and unicyclic proofs, relative suspension and two attaining families preserve all four minima21+n.'),
  ('B-00867','B867 retains the exact original singleton/three-state stalk statement and proves all-pairs vanishing without its rank restriction, for any finite sink with a minimal right-zero pair. The original full natural-graph, strict forest quotient, category bar, cone kernel and loop-doubling/eigenvalue proof are also retained.'),
  ('B-00941','B941 retains the finite all-small-corners statement and all positive degrees. Literal group-row/column averages and normalized augmented contractions prove the needed small-monoid acyclicity. The endpoint category is identified by inverse functors with the join, and the exact object-partition retractions and relative cup maps prove the conclusion.'),
  ('B-00943','B943 is printed at its explicit trivial-middle, singleton-long, small-endpoint scope, with arbitrary adjacent hom-set cardinalities. C9-SF-FINMON-004 preserves and resolves the inherited specification gap at the actual current JSON/index scope. The distinct suspension comparison remains complete; the stronger one-acyclic-endpoint result has its own statement and exact independent-proof scopes.'),
  ('B-00997','B997 preserves arbitrary monoids at both corners. A finite-support right-module augmentation section gives the actual orbit functor and rational chain equivalence; the original mixed-bar exact-coinvariant route is retained separately. Three original fixed states, a strict section and the split integral/Whitehead comparison give the actual ordinary-cone homotopy type.')):
  if by_id[key]['status']:
   extra_math+='\n'+description+'\n'
  else:
   resume+=' '+key+' remains unprinted at this boundary; its exact completed first proofs and subsequent source-comparison state are retained in the work notes.'
if cp==1:
 resume='B967 has complete statement-first derivations and a full original comparison; its stronger arbitrary-act-size draft is next to integrate. '+resume
reviews=json.loads((B/'records/progress_reviews.json').read_text())
if reviews['review_count']==0:
 review_text='No substantive review has yet fallen due; the first is scheduled for 19:59 UTC, and the count without movement is zero.'
else:
 latest=reviews['reviews'][-1]
 review_text=(f"The latest substantive review is number{reviews['review_count']}, at{latest['at_utc']}; "
  f"the consecutive count without mathematical movement is{reviews['consecutive_no_movement_reviews']}. "
  f"The next review is due at{reviews.get('next_review_due_utc',latest.get('next_review_due_utc','the stated hourly interval'))}.")
note=f'''# SERIES_BOOK_VI_C9 checkpoint {cp:02d}

Current work continues in Tome VI.B. Tome VI.A has not begun. This is a continuation checkpoint, not a declaration that the tome is complete.

## State and mathematical movement

Restored C7 checkpoint15:70,091,000 bytes,2,863 CRC-verified members, SHA2564fd8c67916100e3c1e533d67d6df7e51685db88e867984341e3c354ff423620c. The C9 printed source boundary is {boundary['source_boundary_utc']}; source manifest SHA256 {boundary['source_manifest_sha256']}.

C9 has {len(dec)} newly decided original entries and {len(st)-2161} new numbered statements. Original inventory: {len(original)-pending-opened} determinate / {opened} open or partial / {pending} pending, out of{len(original)}. The expanded inventory has{len(inv)} rows; no pending or open row has been discarded. {review_text}

Original decisions in this continuation: {new_rows}.

{extra_math}

The twenty-arrow ordinary strong-pair cone now has two complete proofs that every rational degree-two product vanishes, followed by the exact original four-condition obstruction and its separate parity method. The ordinary endpoint through21 arrows retains two full methods. Two-state arrows into the sphere band give a projective idempotent-image cover for every finite source, with no source-cohomology or connectivity premise; the separate small-source classification and direct-cocycle proof is also printed. The five many-object statements retain their exact numerical bounds and distinct structural arguments.

B968 was already proved; its distinct original finite-target orbit method is now fully printed and separately checked. The actual quotient and homotopy left inverse carry the integral generator and primitive square, the finite-group restrictions, and the good-prime comparison. The field-UCT bridge and the reverse retract-arrow assignment are explicit.

## Source correction and incoming messages

The inherited B899 finding C7-SF-FINMON-002 is now integrated. For u:a→b and phi:C(b,v)→C(a,v), the b-to-a fold uses phi; the a-to-b fold uses phi inverse. The source's final inverse-direction wording is corrected by both actual functors and natural transformations. The proposition remains proved by two complete arguments; the finding is not claimed as a new C9 discovery. The separate current findings are described above and in the findings appendix.

Accessible Drive searches found no C9_in_ message and still only C7_in_001/002, already taken in with the supplied C7 message pack. The current prompt's bibliography rule is applied. No C8 telegram content has been read. The exact current incoming check is recorded separately in the checkpoint records.

## Editions and checks

{pdftext}.

Both final LuaLaTeX logs have zero errors, undefined references/citations, overfull boxes, missing characters, and rerun requests. Their source hashes agree with the captured boundary. {measurement}. Every selected contact sheet was actually viewed, by the investigators identified in those records; the two visual records give the exact pages, hashes and limited scope. All{measure['library_locator_count']} catalogue locators map consistently across the editions. Page images and build auxiliaries are excluded from this archive.

The unchanged canonical checker reports “not complete”; its exact output is retained. Pending inventory fields remain. Its demand for verification words inside bibliography entries conflicts with the new publication-data-only rule, and the inherited macro-based dedication check also remains recorded at its actual scope. Neither marker text nor checker code was changed to manufacture completion. The previous pdfLaTeX compatibility evidence is retained; this checkpoint's current-source editions were built with LuaLaTeX. A current-source pdfLaTeX build remains part of the final gate.

The main bibliography retains its 651 entries. Reading/check prose is in the separate reviews, with the exact current primary-source corrections and unresolved publication data and edition conflicts. The first 102-entry gap list has received a focused follow-up: 26 entries were closed and 76 remain. The whole inherited bibliography is not certified complete under the new rule.

## Resume here

{resume} Corner orders5–7 are retained explicitly; B899 begins at order8.

Publication metadata or exact source pages for the unresolved entries listed in work_notes/c9_bibliography_review.md and its follow-up would help finish that requirement. This request does not suspend mathematical work. All useful current TeX, independent proofs, source comparisons, controls with outputs, registers, and the newest checked PDF pair are retained. The attached source archives, original corpora, old checkpoints, render images, and regenerated build auxiliaries are outside the archive.

The exact whole-ZIP byte count and SHA256 are appended to the companion outgoing note after the ZIP is closed, avoiding a self-referential archive hash.
'''
out=B.parent/f'SERIES_BOOK_VI_C9_checkpoint_{cp:02d}_out.md';out.write_text(note)
if cp>=4:
 current=f'''# Current C9 continuation — checkpoint{cp:02d}

The matching source/PDF boundary contains {len(dec)} newly decided original entries and {len(st)-2161} new numbered statements. Original inventory: {len(original)-pending-opened} determinate, {opened} open or partial, {pending} pending. Tome VI.B remains active; Tome VI.A has not begun. {review_text}

The source boundary is {boundary['source_boundary_utc']}, manifest {boundary['source_manifest_sha256']}. {pdftext}. Both final Lua logs pass the required gates, every PDF line has been measured, and the selected changed-proof pages have actually been inspected at the precise scopes in the visual records. All {measure['library_locator_count']} catalogue locators agree between editions. No all-page final inspection or current-source pdfLaTeX run is claimed.

Since checkpoint03, the four exact orbit/kernel/wedge originals B755/B797/B1026/B1027, the twenty-arrow obstruction B758 and its three-condition strengthening, the all-class nullity and projective-corner consequences B843/B848, the constant-star graph quotient B857, and the singleton-arm originals B962/B959 with the small-corner strengthening have been printed. Both wedge constructions, both coinvariant arguments, all three singleton-arm proof methods, and the distinct historical finite-field routes are retained at their exact evidence scopes. No existing finite computation was rerun.

The global projective-plane category interval remains17 to22; no stronger global lower bound has been inferred from the newly completed individual profiles. The complete original inventory and the review's individual open-row gates remain active. {resume}

The bibliography has 651 entries. Its historical 102-entry metadata queue has 26 closures and 76 remaining entries. Exact source identity and edition limitations are in the bibliography reviews. The canonical checker still reports not complete; its unchanged output is retained, including the bibliography-marker conflict with the publication-data-only instruction.

---

'''
 path=B/'OPEN_DECISIONS.md';old=path.read_text();assert '\n---\n\n' in old
 path.write_text(current+old.split('\n---\n\n',1)[1])

summary=f'''\n## C9 checkpoint {cp:02d} — {now}\n\n{pdftext}.\n\nFinal logs:0 errors,0 undefined references/citations,0 overfull boxes,0 missing characters,0 rerun requests. Bibliography and cross-references are stabilized. {measurement}. Exact actual visual scopes are in the two checkpoint visual records. All{measure['library_locator_count']} printed catalogue locators map consistently. The canonical checker output is in {checker.relative_to(B)} and does not declare completion. Current original state:{len(original)-pending-opened} determinate/{opened} open/{pending} pending; C9 decisions{len(dec)}, new numbered statements{len(st)-2161}.\n'''
for p in (B/'REPORT.md',B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
 with p.open('a') as f:f.write(summary)
measure['visual_review_status']='All selected sheets actually inspected; see separate public and reader records. No all-page visual inspection is claimed.'
for s in reports:measure[s]['visual_review_status']='All selected rendered sheets actually inspected; exact record retained.'
(B/'records/current_pdf_checks.json').write_text(json.dumps(measure,indent=2)+'\n')
print(json.dumps(dict(outgoing_note=str(out),checkpoint=cp,original_decisions=len(dec),new_statements=len(st)-2161,checker_final_line=run.stdout.strip().splitlines()[-1],reports=pdftext),indent=2))
