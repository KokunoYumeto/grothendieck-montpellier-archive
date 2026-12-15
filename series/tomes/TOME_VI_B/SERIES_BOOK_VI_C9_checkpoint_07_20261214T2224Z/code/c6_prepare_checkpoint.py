#!/usr/bin/env python3
"""Write a current checkpoint note from the completed build and actual checks."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, csv, json, re, shutil
from c6_record_result import current_original_decisions

B=Path(__file__).resolve().parents[1]
S=B.parent
p=argparse.ArgumentParser();p.add_argument('number',type=int)
p.add_argument('--telegram-check-utc',required=True)
a=p.parse_args()
name=f'{S.name}_checkpoint_{a.number:02d}'
assert not (S.parent/(name+'.zip')).exists()
previous_number=a.number-1
previous=json.loads((S/f'checkpoint_{previous_number:02d}_delivery.json').read_text())
previous_delivery=previous.get('delivered_at_utc',previous.get('delivered_at'))
assert previous_delivery,previous
read=lambda n:list(csv.DictReader((B/n).open(),delimiter='\t'))
inv=read('INVENTORY.tsv')
events=[r for r in read('CHECK_EVENTS.tsv') if S.name in r['who']]
dec=sorted(current_original_decisions(inv,events),key=lambda r:r['row_id'])
previous_note=(S/f'{S.name}_checkpoint_{previous_number:02d}_out.md').read_text()
previous_decisions=set(re.findall(r'^\| (B-\d+) \|',previous_note,re.M))
assert previous_decisions, 'Previous delivered note must list its frozen original decisions'
changed=[r for r in dec if r['row_id'] not in previous_decisions]
previous_finding_match=re.search(r'and (\d+) source findings',previous_note)
previous_findings=int(previous_finding_match[1]) if previous_finding_match else 77
new_findings=len(read('SOURCE_FINDINGS.tsv'))-previous_findings
finding_summary=(f'{new_findings} new source finding was registered: the repeated empty-biset boundary omitted in two otherwise valid FINMON proofs is supplied explicitly; their conclusions are unchanged.' if new_findings else 'No new source finding was registered in this interval; existing findings remain explicitly documented.')
original=[r for r in inv if r['source']=='index']
pending=sum(not r['status'] for r in original)
opened=sum(r['status'].lower().startswith('open') for r in original)
determinate=len(original)-pending-opened
new_statements=len(read('STATEMENT_STATUS.tsv'))-1877
build=json.loads((B/'records/current_build.json').read_text())
checks=json.loads((B/'records/current_pdf_checks.json').read_text())
visual=json.loads((B/'records/build_current/visual_review.json').read_text())
assert build['build_success'] and build['typesetting_log_gate']
assert not checks['missing_library_labels']
assert all(not checks[x]['flagged_lines'] and not checks[x]['empty_pages'] for x in ('TOME','TOME_WITH_HIS_TEXT'))
assert all(not x['rerun_requested'] for x in build['editions'].values())
for im in visual['images_reviewed']:
 assert im['pdf_sha256']==build['editions'][Path(im['pdf']).stem]['pdf_sha256']
assert visual['images_reviewed']
pages={k:checks[k]['pages'] for k in ('TOME','TOME_WITH_HIS_TEXT')}
sampled=len({(x['pdf'],n) for x in visual['images_reviewed'] for n in x['pdf_pages']})
math=(f'C6 has {len(dec)} original decisions and {new_statements} new numbered statements. '
      f'The original inventory has {determinate:,} determinate entries, {opened} open or partial entries, '
      f'and {pending:,} pending entries out of {len(original):,}. '
      f'There are {len(events)} C6 check events and {len(read("SOURCE_FINDINGS.tsv"))} source findings. '
      'These totals do not claim completion.')
table='\n'.join(['| Inventory | Source assertion | Printed result | Decision |','|---|---|---|---|']+
 ['| '+' | '.join(r[k] for k in ('row_id','source_id','printed_label','status'))+' |' for r in dec])
buildpara=(f'The checkpoint{a.number:02d} editions contain {pages["TOME"]:,} and {pages["TOME_WITH_HIS_TEXT"]:,} pages. '
 'Both final logs have no TeX error, missing character, undefined reference or citation, unresolved rerun request, '
 'or overfull box above 2pt. '
 f'The largest overfull boxes are {build["editions"]["TOME"]["largest_overfull_pt"]}pt and '
 f'{build["editions"]["TOME_WITH_HIS_TEXT"]["largest_overfull_pt"]}pt. '
 f'All {checks["TOME"]["lines"]:,} and {checks["TOME_WITH_HIS_TEXT"]["lines"]:,} extracted lines pass '
 'the modal-right-edge+4pt test. There are no empty pages or missing results-library labels. '
 f'The {len(visual["images_reviewed"])} actually inspected images cover {sampled} distinct pages across the two editions, '
 'including the new proofs and tables. This is a sampled checkpoint visual inspection, not a final whole-tome visual read. '
 'The build records contain exact PDF hashes, page measurements, compiled locators and image hashes.')
full_changed=[r for r in changed if not r['status'].lower().startswith('open')]
partial_changed=[r for r in changed if r['status'].lower().startswith('open')]
proofs=(f"{len(full_changed)} further original assertions have complete checked proofs printed since checkpoint{previous_number:02d}; "
        f"{len(partial_changed)} further original entries have a proved clause printed while their full assertion remains open. ")
proofs += """The small-corner binary-stalk theorem now proves unconditional vanishing of every mixed rational degree-two product. A vector-valued affine primitive and its projective-summand variant provide the explicit cochain proofs. The arbitrary-object-partition lemma uses actual barycentric open neighbourhoods and applies without any arrow-orientation condition. Every three-object chain through thirteen arrows has unconditional zero products. The full three-object chain exclusion through fifteen arrows is printed, including all small-action, parity and rank-three-retraction cases. The separate four-plus-object theorem has a complete fresh statement-only derivation, including the previously uncovered nontrivial strong-component branch. Every four-object support remaining after the first-homology test has a complete structural proof. The eleven-arrow triangular product theorem is strengthened to an unconditional assertion. Actual triangle compression now has a direct functor and integral Tor comparison in all degrees, including degree two; long-arrow collapse is a literal graph pushout and has an unconditional degree-two cohomology surjection. The original compressed-order inequality is printed in full. The new projective-endpoint corollary permits arbitrary long-set size when one adjacent orbit set is binary. Earlier checked monoid minima remain23 for the projective plane,25 for the sphere product and17 for the odd Moore space. The previously completed67,593-candidate four-row run is retained without replay."""
work="""The finite-category block remains active. Complete printed component proofs now cover the fifteen-arrow many-object exclusion. A fresh separate derivation of its three-object fourteen/fifteen-arrow chain case is continuing, so original B743 has not yet received its final indexed decision. Its four-plus-object part already has the complete independent reproof and full root check. For B764, a complete source-exposed structural proof has replaced the need for the unavailable historical five-row census; the full proposed chapter, original comparison and explicitly incomplete earlier independent frontier are retained. A new unexposed agent is independently checking its precise six-dimensional algebra lemma and four-state conclusion. Until that check is complete, B764 remains pending and B874 retains its proved ordinary-act reduction with its exact twenty-five-arrow clause open. The next projective-endpoint chain assertions at sixteen and seventeen arrows are also being derived from statements only. No global finite-category minimum22 is asserted: the checked22-arrow category remains an upper construction. Current useful partial reductions, complete drafts, exact reading frontiers, programs and literal certificates are retained. The rest of the tome inventory remains active, and no stopping condition has occurred."""

incoming=f'''Incoming001 remains fulfilled. Messages002,003,004 were read in full at19:10UTC; message005 was read in full at19:24UTC. The latter makes mathematical completeness the first priority: unfinished derivations, drafts, source-reading notes, check and reproof writeups, and programs with their actual outputs and certificates are retained whenever useful to continue or verify the work. All current deliverable TeX, including unchanged restored sections, is retained. Only clearly useless historical bulk, copies, renders, images, receipts, caches, build intermediates, earlier logs and duplicate PDFs are excluded. Message004 retains exactly one current PDF pair in the tome root. The live Drive-folder check at {a.telegram_check_utc} found no message after006. Message006 was read in full and taken in at00:52UTC on14December. Its GLOSSARY.tsv and STYLE.md are maintained in TOME_VI_B and included in this checkpoint: the former records active terms and literal LaTeX notation with honest source-definition fields; the latter records conventions actually present with quoted TeX examples and existing variations. They will grow with each chapter worked on. No whole-tome glossary completeness, wholesale restyling or mathematical movement is claimed for these records.'''
reviews=json.loads((B/'records/progress_reviews.json').read_text())['reviews']
last_review=reviews[-1]
review_text=(f'The latest mathematical progress review, number {last_review["review_number"]}, was completed at '
             f'{last_review["at_utc"]} with mathematical movement and '
             f'{last_review["consecutive_no_movement_reviews"]} consecutive no-movement reviews. '
             f'The next review is due at {last_review["next_review_due_utc"]}.')
out=f'''# {S.name} checkpoint{a.number:02d} — outgoing note

Status: INCOMPLETE; TOME_VI_B active.

## Messages and changes

{incoming}

Since checkpoint{previous_number:02d}, {len(changed)} additional original entries have recorded mathematical decisions: {', '.join(r['row_id'] for r in changed)}. Of these, {len(full_changed)} are fully proved and {len(partial_changed)} retains an explicitly open original clause. Explanatory scope rows share their proved printed results where appropriate. {finding_summary} Strengthened conclusions and alternative proofs are distinguished from corrections to source statements. No finite-CW condition is transferred to an algebra quotient or action image. The report and build records give the actual typesetting checks and any source adjustments.

## Current mathematical state

{math}

{proofs}

{table}

All original and human-source credits, locators, actual reading scopes, and separate-proof exposure histories are retained in the central records and the printed book. No human expert review, proof-assistant certificate or exhaustive priority claim is asserted.

## Current editions

{buildpara}

Main PDF SHA256: {build['editions']['TOME']['pdf_sha256']}.
Reader PDF SHA256: {build['editions']['TOME_WITH_HIS_TEXT']['pdf_sha256']}.

The unchanged original completion checker remains incomplete on genuine inventory fields; its exact output is records/current_completion_check.txt. No placeholder was inserted to pass it. The current build replaces the checkpoint{previous_number:02d} PDF pair. In accordance with messages002-005, no page images or duplicate PDFs are carried here; the latest visual findings and current PDF hashes remain in the state records. Earlier saved packages are untouched.

## Continuing work and requested sources

{work}

No additional source file is required for the next steps. {review_text} The next checkpoint is45minutes after this delivery. No stopping condition has occurred, and TomeVI.A writing has not begun. Earlier limited TomeVI.A statement and canonical Results Library alias reads remain disclosed. During work on TomeVI.B entry B939, a metadata search additionally exposed the surviving canonical604.17 proof record after the conceptual derivation but before its written save; that exact exposure is retained in the comparison note. It was a source comparison for the active TomeVI.B assertion, not the opening of TomeVI.A work.

The restore source is SERIES_BOOK_VI_C5_checkpoint_10.zip,1224263587bytes, SHA256f78e1b13c44d2fb4d85d7ef488e2b3b41a41c53d283dcc889902e0b43414027e. Its parts, whole file and38853member CRCs were checked. RESTORED_FROM.md identifies omitted historical paths. This checkpoint carries all current deliverable TeX, one current PDF pair, the latest logs, current state tables, mathematical programs and literal witnesses needed by the present proofs, and current notes needed to resume unfinished work. It excludes attached-source copies, clearly obsolete historical administration, renders, duplicate PDFs, build intermediates and earlier checkpoint files; useful mathematical records are retained. Its manifest records the selection.
'''
(S/(name+'_out.md')).write_text(out)
shutil.copyfile(S/(name+'_out.md'),S.parent/(name+'_out.md'))
p=B/'REPORT.md';s=p.read_text()
s=re.sub(r'Current sources have checked additions after checkpoint\d+;.*?\n\n','',s,flags=re.S)
s=re.sub(r'The checkpoint\d+ editions contain.*?(?=\n\n)',buildpara,s,flags=re.S,count=1)
s=re.sub(r'## Incoming message and next review\n.*',f'## Incoming message and next review\n\n{incoming}\n\n{review_text} New checked results are printed directly. Historical admission and seal terminology does not impose extra steps in C6.\n',s,flags=re.S)
p.write_text(s)
now=datetime.now(timezone.utc).isoformat()
note=f'\n### {now} — checkpoint{a.number:02d} current build\n\n{math}\n\n{buildpara}\n\n{incoming}\n'
for p in (B/'PROGRESS_LEDGER.md',S/'PROGRESS_LEDGER.md',B/'records/HOW_THE_RUN_WORKED.md'):
 with p.open('a') as f:f.write(note)
print(math);print(buildpara)
