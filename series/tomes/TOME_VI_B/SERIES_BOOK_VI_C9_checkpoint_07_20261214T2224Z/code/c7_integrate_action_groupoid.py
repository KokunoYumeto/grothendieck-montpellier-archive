#!/usr/bin/env python3
"""Print the complete actual equivariant action-groupoid comparison."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result

eid='E:FINMON:C:opposite-corner-action-groupoid'
draft=B/'work_notes/c7_b842_opposite_corner_action_groupoid_draft.tex'
before='643c6175f351a4c4971181ae395cbe7c59de4ea1e7493b9f67696454f4b6098d'
assert hashlib.sha256(draft.read_bytes()).hexdigest()==before
raw=next(line for line in (B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_bytes().splitlines(keepends=True) if json.loads(line)['id']==eid)
unit=json.loads(raw)
assert hashlib.sha256(unit['statement'].encode()).hexdigest()=='03c5407987bf923cdaa350dd6f4cee84cf926e384fcbc482c41e29319c5384c3'
assert hashlib.sha256(unit['proof'].encode()).hexdigest()=='ebc3db171647ee4c6a470e7bfe8aef79fe195190bf8fe51022964cfdfe3cc69d'
text=draft.read_text()
old='\\[\n s\'=ns,\\qquad g\'(en)=g.                         \\tag{1}\n\\]'
new='\\begin{equation}\n s\'=ns,\\qquad g\'(en)=g.\n \\label{eq:finmon-action-groupoid-comma-arrow}\n\\end{equation}'
assert text.count(old)==1
text=text.replace(old,new).replace('For an arrow as in (1),','For an arrow as in \\eqref{eq:finmon-action-groupoid-comma-arrow},')
chapter='chapters/finmon_opposite_corner_action_groupoid.tex';(B/chapter).write_text(text)
digest=hashlib.sha256((B/chapter).read_bytes()).hexdigest()
label='lem:finmon-opposite-corner-action-groupoid'
checks=('Root fully read the separate286-line statement-first proof,283-line definition control,397-line '
        'report with all literal tables and comma lists,265-line original comparison,236-line draft and '
        'the complete original JSONL246 record including its25-line proof and all metadata. Every actual '
        'functor equation, local/global identity, comma contraction, strict right equivariance and inverse '
        'orbit map was checked. The under/over comma categories are explicitly identified by inversion '
        'of their group coordinate, with arrow labels fixed. Root did not rerun the control or claim a '
        'separate root statement-first derivation. The final source change replaces the sole manual '
        'equation tag/reference by the common chapter-numbered label and eqref.')
credit=('Original assertion: credited AI FINMON archive. Separate statement-first proof, finite definition '
        'controls, full original comparison and draft: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof. '
        'Full root proof/code/report/original/comparison/draft check and printing: same model, root. '
        'The complete printed minimal-column lemma is the disclosed algebraic prerequisite; Quillen '
        'supplies the classical topological theorem. SERIES_BOOK_VI_C7; reasoning effort not exposed; '
        'no human expert review or novelty claim.')
records=('work_notes/c7_b842_action_groupoid_statement_derivation.md; work_notes/c7_b842_presource_scope.json; '
         'work_notes/c7_b842_definition_controls.py; work_notes/c7_b842_definition_controls.json; '
         'work_notes/c7_b842_original_comparison_and_worker_review.md; '
         'work_notes/c7_b842_opposite_corner_action_groupoid_draft.tex; work_notes/c7_b842_root_print_review.json')
stamp=record_result(
    row_id='B-00842',chapter=chapter,label=label,title='The equivariant action-groupoid comparison',
    environment='lemma',after='chapters/finmon_projective_minimal_column',checks=checks,credit=credit,
    reason='The actual functor sends s to es and each arrow label n to en. For each target u its comma category has distinguished object(u,e) and the component labeled g gives Id to constant, by gprime*n=gprime*(en)=g. Quillen A proves the actual weak equivalence. The generated-orbit maps [s] to [es] and [u] to [u] are inverse, strictly right-equivariant and natural.',
    faithfulness='The complete original finite N/projective trivial right module/single minimal column statement is retained, with finite S, arbitrary right-acting monoid M, empty state set and all stabilizers. The conclusion remains an actual equivariant functor inducing a weak homotopy equivalence, together with the actual orbit-set bijection.',
    records=records,human_names='Daniel Quillen',human_sources='Quillen1973',
    human_loci='Higher algebraic K-theory I, Section1, Proposition2 p92 and TheoremA p93, including the dual comma formulation. Printed minimal-column lemma lem:finmon-projective-coinvariants-minimal-column.',
    human_reading='Previously recorded root reading of the primary Quillen statement and natural-transformation passage applies. Worker freshly consulted the supplied primary text at Proposition2 and TheoremA, and reread the entire printed minimal-column proof. No new complete reproof or full-source reading of Quillen TheoremA is claimed.',
    source_exposure='Separate complete286-line proof sealed10:43:06.605590UTC before target proof/metadata/producers. Fresh finite control ran10:44:21.061865–10:44:21.063405UTC before target exposure. Worker then read the complete original record. Root read the full proof/code/report before reading all original25 proof lines and metadata at about10:50–10:51UTC, and read the complete comparison/draft. No original producer or historical census was used.',
    scope=unit['statement'],original_statement=unit['statement'],
    events=[('/root/four_state_reproof','independent re-proof','Complete statement-first286-line proof saved before target exposure; actual right-equivariant functor, comma contractions and natural inverse orbit maps, with arbitrary M and empty S.'),
            ('root','targeted proof check',checks),
            ('/root/four_state_reproof','computation or formal certificate','Fresh definition-only five-element left-group monoid and six-state regular-plus-fixed biset:1550 exact checks, including125 associativity,150 functor composition,60 comma naturality and300 comma composition equations. Known local group C2 and explicit comma contractions retained. Relabeling its local identity as the global identity fails on h squared; removing the one-column hypothesis yields a literal regular-action arrow with no image in the proposed target groupoid. Root read every code/report line without replay.')],
    source_tier_basis='Complete separate statement-first proof, full root proof/code/report/original/comparison/draft reading, actual comma isomorphism and maps printed.',
    literature_keys=['FinArchiveTwenty','Quillen1973'])
review=dict(completed_at_utc=datetime.now(timezone.utc).isoformat(),original_id=eid,
            original_record_sha256=hashlib.sha256(raw).hexdigest(),printed_at_utc=stamp,
            draft_sha256=before,chapter=chapter,chapter_sha256=digest,root_reading_scope=checks,
            comparison='No source defect. The two comma conventions are related by the printed actual isomorphism and carry the same contraction; no different-method claim is made.',new_execution_by_root=False)
(B/'work_notes/c7_b842_root_print_review.json').write_text(json.dumps(review,indent=2)+'\n')
(B/'records/c7_action_groupoid_integration.json').write_text(json.dumps(review,indent=2)+'\n')
with (B/'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n## C7 B842: actual action groupoid and its comma contraction\n\nThe decisive equation is gprime*n=gprime*(en)=g in the actual comma category. Its natural transformation contracts the comma nerve even though the component at the distinguished object is the local idempotent e. The definition-based control work_notes/c7_b842_definition_controls.py constructs the five-element identity-adjoined left group over C2 and its regular biset plus a fixed state; it checks1550 literal identities, retains all three comma categories and the inverse orbit maps. The known local group has two elements and the comma contractions give the expected constant comparison. Replacing local identity by global identity in a purported reverse label functor fails on h squared. Dropping the one-column hypothesis gives the right-zero monoid, where en misses eNe and a literal regular-action arrow has no proposed image. The universal weak equivalence follows from the printed contraction and Quillen A, not from the finite checks.\n')
with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write('\n## C7 B842: an equivariant groupoid from the one-column corner\n\nThe now established minimal-column structure suggested checking its unresolved actual-action-groupoid entry. four_state_reproof derived all maps and sealed the complete proof before target exposure, then ran a small definition control and compared the full original. The original used the opposite comma direction; group-coordinate inversion gives an actual isomorphism preserving every arrow and contraction component. Root read every derivation, program/output, comparison, draft and original line before printing. The local identity was retained explicitly throughout, so the proof never needs a unital inclusion of the local group into the monoid.\n')
