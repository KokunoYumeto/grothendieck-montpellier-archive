#!/usr/bin/env python3
"""Record the ten exact structurally checked original assertions once."""
from pathlib import Path
from datetime import datetime, timezone
import json
from c7_record_result import B, record_result

data={r['row_id']:r for r in json.loads((B/'work_notes/c7_direct_consequences_statements.json').read_text())}
groups=[('cor:finmon-smaller-many-object-bounds','Smaller bounds with at least three objects','corollary',['B-00791','B-00792','B-00793','B-00973','B-00974','B-00977','B-01008']),('cor:finmon-smaller-triangular-bounds','Triangular bounds through thirteen and twelve arrows','corollary',['B-00978','B-01012']),('prop:finmon-small-last-stalk-seventeen','A small final stalk at seventeen arrows','proposition',['B-00944'])]
note='''# Root review of the ten smaller-bound and profile assertions

The root read the complete statement-first derivation and the later comparison
sections in c7_fifteen_seventeen_direct_consequences.md and the whole 270-line
printed draft. The root checked each original statement from the saved exact
statement fields. Seven deductions use the identical category in the proved
fifteen-arrow many-object theorem, retaining the exact-thirteen condition of
B-00974. Two use the actual object-renaming isomorphism in the triangular theorem;
the empty cross-hom-set case is disconnected. For B-00944, the root checked the
augmentation sections, the two-column minimal-ideal alternative, the projective
right set module eQC, the opposite-nerve homeomorphism, and the actual quotient
and section. Right-zero multiplication gives de=e; surjectivity of e on the
three-element stalk makes e the identity there, and efe=e then makes f the
identity. These are exactly the naturality equations of iq => Id with final
component e. Removing the two final loops gives fifteen arrows and preserves
homotopy type by these maps. The concluding source prose was shortened to
mathematical attribution; all proof-exposure chronology remains in these notes.

The separate worker /root/frontier completed the statement-only derivations
before opening the original ten proof fields, then read all those original
proofs and saved its full comparison. Root also began an original-proof read;
the combined tool output was truncated, so root does not claim a fresh full
reading of all ten source proofs. No historical census counts are certified by
this integration. The independent proof and complete source comparison are
those of /root/frontier; root's check is the entire new structural proof and its
exact original scope. No new source error or new human-expert review is asserted.
'''
(B/'work_notes/c7_smaller_arrow_bounds_root_review.md').write_text(note+'\nRecorded '+datetime.now(timezone.utc).isoformat()+'.\n')
records='work_notes/c7_fifteen_seventeen_direct_consequences.md; work_notes/c7_smaller_arrow_bounds_source_comparison.md; work_notes/c7_smaller_arrow_bounds_root_review.md; work_notes/c7_direct_consequences_statements.json'
credit='Original assertions: GPT-6 Astra (OpenAI), AI-authored FINMON archive. Separate statement-only proofs and later full original-proof comparison: GPT-6 Astra Pro (OpenAI), /root/frontier. Complete new printed-proof and exact-scope check: GPT-6 Astra Pro (OpenAI), root. No novelty or human-expert review asserted.'
checks='Complete statement-only derivation, saved before target proofs, and later full original-proof comparison by /root/frontier; root checked the whole new printed structural proof and the exact original statements. Historical enumeration receipts were not replayed; root does not claim a full fresh read of all ten original proof fields.'
for label,title,env,ids in groups:
 for j,row_id in enumerate(ids):
  r=data[row_id]
  record_result(row_id=row_id,chapter='chapters/finmon_smaller_arrow_bounds.tex',label=label,title=title,environment=env,after='chapters/finmon_projective_endpoints_seventeen',checks=checks,credit=credit,reason='Complete structural proof of the exact original assertion; maps and scope are printed, with independent statement-only reproof and full later source comparison.',faithfulness=row_id+': exact original statement retained, including identities, object count, support and opposition where present.',records=records,human_names='Saunders Mac Lane; Allen Hatcher; Daniel Quillen; Haynes Miller; Peter Webb, through the exact proved prerequisites',human_sources='MacLaneAct27; Hatcher2002; Quillen1973; SullivanMiller1984; SullivanMiller1985Correction; Webb2019FiniteAlgebras',human_loci='Inherited exact loci in the checked fifteen-arrow and projective-endpoint seventeen-arrow theorems; finite targets: Miller Theorem A p.39 with correction pp.605–609; homotopy and cup conventions: Hatcher sections3.1–3.2; actual comma functors: Quillen Theorem A p.93.',human_reading='Reuses the individually recorded primary-source readings in the exact checked prerequisites. No fresh whole-source or human-proof audit is claimed in this deduction.',source_exposure='Worker /root/frontier: all ten target proof fields unopened until complete saved derivations, then all ten original proofs read and compared after 2026-12-14T05:42:42Z. Root: source-exposed whole new printed proof check; original-source read incomplete owing to output truncation, explicitly not claimed complete.',scope=row_id+' '+r['source_id']+': '+r['statement'],events=[('/root/frontier','independent re-proof','Complete exact-statement proof saved before opening the original target proof; see the full dated deduction note.'),('/root/frontier','targeted proof check','Later full original proof read and compared; exact scope retained; historical computation not recertified.'),('root','targeted proof check','Complete new printed proof and exact original statement checked, including all actual quotient, section and naturality maps in B-00944.')],literature_keys=['FinArchiveTwenty'],source_tier_basis='Complete separate statement-only structural derivation, followed by full original-proof comparison and root review of the whole new proof; precise exposure in the cited records.',shared=j>0,original_statement=r['statement'])
