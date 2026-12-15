#!/usr/bin/env python3
"""Print three completed results after the checkpoint05 source boundary closes."""
import hashlib,json,zipfile
from datetime import datetime,timezone
from c7_record_result import B,record_result

with zipfile.ZipFile(B.parents[1]/'SERIES_BOOK_VI_C7_checkpoint_05.zip') as z:
    assert z.getinfo('SERIES_BOOK_VI_C7/CHECKPOINT_CONTENTS.json')
source={r['id']:r for r in map(json.loads,(B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_text().splitlines())}

def copy(name,chapter,digest):
    p=B/'work_notes'/name
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
    (B/chapter).write_text(p.read_text().replace('% GPT-6 Astra (OpenAI)','% GPT-6 Astra Pro (OpenAI)',1))

chapter='chapters/finmon_strong_category_minimum23.tex'
copy('c7_b964_b970_strong_category_minimum23_draft.tex',chapter,'96afb7d0a7761ebed863f88fdbf5de721c41a31f261021508bd9102831570dc1')
checks='Complete root91-line and separate worker321-line derivations before either original target proof; exact statements and proved prerequisites only, no route hint shared. Full later original comparison. Root read all321 derivation lines, all173 comparison lines, all159 draft lines and both full original proofs. Exact orbit functors, averaged representable isomorphisms, opposite-nerve homeomorphism, identity-inclusive counts and attaining model checked. Existing monoid/two-object results are proved prerequisites, not newly independently reproved.'
credit='Original assertions: credited AI FINMON archive. Separate statement-first categorical orbit-cover/counting derivations and later full comparisons: GPT-6 Astra Pro (OpenAI), root and /root/four_state_reproof, SERIES_BOOK_VI_C7. The minimum23 assertion is an exact corollary of the current bound and the previously proved monoid/two-object results. No human expert review or novelty claim; reasoning effort is not exposed.'
common=dict(chapter=chapter,after='chapters/finmon_small_corner_binary_fibers',checks=checks,credit=credit,
 records='work_notes/c7_b964_root_statement_derivation.md; work_notes/c7_b964_root_statement_derivation_receipt.json; work_notes/c7_b964_strong_category_minimum23_statement_derivation.md; work_notes/c7_b964_b970_original_comparison.md; work_notes/c7_b964_b970_root_review.md; DECISIVE_STEPS.md',
 human_names='Allen Hatcher',human_sources='Hatcher2002',human_loci='Section3.2 pp.206–210; Theorem3.19 p.220. Actual categorical Rees and projective-cover proofs are printed prerequisites.',
 human_reading='Previously opened primary-source loci; root freshly reread the entire categorical Rees, binary projective-cover and strongly connected two-object chapters. No whole-source reading or historical computation replay is claimed.',
 source_exposure='Root full proof saved08:01:57.531215UTC before worker proof or either original. Separate worker full321-line proof before either original or root full note. Exact statements and proved prerequisites only, no route hint. Full comparisons followed both saves.',literature_keys=['FinArchiveTwenty','Hatcher2002'])

eid='E:FINMON:C:strong-three-objects-small-cups'
record_result(row_id='B-00970',label='prop:finmon-strong-three-objects-small-cups',title='An object-count bound for a nonzero product',environment='proposition',
 reason='Actual row/column orbit covers linearize to averaged projective representables. A nonzero rational degree-two product forces a row count≥3 and a column count≥3, possibly at different objects. Exact minimal-ideal multiplication bijections yield |Mor C|≥|G|(n+2)^2, hence≥25 for n≥3.',
 faithfulness='Full original strongly connected category, at least3 objects, at most24 arrows and identities retained. The stronger object-count inequality is proved without finite-homotopy-type or faithfulness assumptions.',scope=source[eid]['statement'],original_statement=source[eid]['statement'],
 events=[('root and /root/four_state_reproof','independent re-proof',checks),('root','targeted proof check','Actual functors and count checked; the established23-arrow monoid and contractible three-object indiscrete category serve as stated positive/adverse controls. No new census.')],
 source_tier_basis='Separate complete statement-first derivations and full later source comparison, with established categorical prerequisites retained.',**common)

eid='E:FINMON:C:strong-category-CP2-minimum23'
record_result(row_id='B-00964',label='cor:finmon-strong-category-cp2-minimum23',title='The strongly connected minimum',environment='corollary',
 reason='Empty realization excludes the empty category; the actual one-object identity functor gives the proved monoid lower bound23; the two-object theorem excludes every count≤22; the current object-count theorem excludes n≥3 through24. The proved23-element monoid as its identical one-object category attains the bound.',
 faithfulness='The complete exact minimum over every finite strongly connected category is proved with identities counted. The upper nerve identification is literal. No skeletal reduction or source-image equivalence is assumed.',scope=source[eid]['statement'],original_statement=source[eid]['statement'],
 events=[('root and /root/four_state_reproof','targeted proof check','Separate complete statement-first derivations of the exact numerical corollary; cited monoid and two-object proofs are retained as prerequisites.'),('root','targeted proof check',checks)],
 source_tier_basis='Complete exact corollary and full later source comparison; no new independent proof of the cited monoid/two-object prerequisites is claimed.',**common)

chapter='chapters/finmon_binary_categorical_acts.tex'
copy('c7_b1045_binary_categorical_acts_draft.tex',chapter,'582b154a55bc194af552c01fffe0ce12e51e966cc09fa7dcfc7a13412aa7663d')
text=(B/chapter).read_text()
old=r'''\[
 K[c_0\to\cdots\to c_p;c]
 =\sum_{r=0}^p(-1)^{r+1}
 [c_0\to\cdots\to c_r;
      D(f_p\cdots f_{r+1})\bar e_{F(c_p)}]
 \otimes[c_r\to\cdots\to c_p;c],
\]'''
new=r'''\begin{align*}
 K[c_0\to\cdots\to c_p;c]
 =\sum_{r=0}^p(-1)^{r+1}
 &[c_0\to\cdots\to c_r;
      D(f_p\cdots f_{r+1})\bar e_{F(c_p)}]\\
 &\hspace{12mm}\otimes[c_r\to\cdots\to c_p;c],
\end{align*}'''
assert text.count(old)==1
(B/chapter).write_text(text.replace(old,new))
checks='Worker complete429-line circle-doubling derivation sealed before original target/root full proof, extending the fully read and credited finite-line-act prerequisite. Root complete relative-diagonal method saved before full worker/original exposure, with incoming worker outline during writing disclosed. Both complete methods are printed. Root subsequently read all429 worker lines, all235 comparison lines, all401 draft lines, the full original statement/proof and complete independent code/result review. Actual cofiber maps, quotient homeomorphisms, all map cases, coefficient homotopy, full-bar signs and all-degree cup primitive checked.'
eid='E:FINMON:C:two-states-objectwise-act-cups'
record_result(row_id='B-01045',chapter=chapter,label='lem:finmon-two-states-objectwise-act-cups',title='One or two states at each object',environment='lemma',after='chapters/finmon_strong_category_minimum23',checks=checks,
 credit='Original all-degree assertion/circle-doubling route: credited AI FINMON archive. Complete categorical extension: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof. Complete relative-diagonal proof/exact controls: same model, root; both methods subsequently checked by both workers. Prerequisite/outline exposures disclosed. SERIES_BOOK_VI_C7; no human expert review or novelty claim; reasoning effort is not exposed.',
 reason='Actual collage mapping-cone and strict interval comparisons give an equivalent pointed bar on which doubling multiplies the full positive chain complex by2, so cup naturality gives2uv=4uv. The second complete method constructs a natural null homotopy of the relative diagonal and an explicit primitive for every cup product on the full category bar.',
 faithfulness='Complete original arbitrary finite source category, every singleton/binary fiber and allowed set map, and all positive rational degree pairs retained. Empty/disconnected sources covered. No bounded homology, action-image equivalence or integral vanishing asserted.',
 records='work_notes/c7_b1045_binary_categorical_acts_statement_derivation.md; work_notes/c7_b1045_root_relative_diagonal_derivation.md; work_notes/c7_b1045_root_relative_diagonal_derivation_receipt.json; work_notes/c7_b1045_binary_categorical_acts_original_comparison.md; work_notes/c7_b1045_root_review.md; code/c7_binary_interval_diagonal_controls.py; work_notes/c7_binary_interval_diagonal_controls.json; work_notes/c7_binary_interval_diagonal_controls_worker_review.md',
 human_names='Allen Hatcher',human_sources='Hatcher2002',human_loci='Propositions0.16–0.17 pp.15–16; Section4.G pp.457–459 including Proposition4G.1; Section3.2 pp.206–207.',
 human_reading='Root freshly read the full supplied primary-text proofs of Propositions0.17 and4G.1 and surrounding realization/gluing constructions. Cup-product locus previously read. Extracted arrow typography imperfect; actual maps explicitly given and checked.',
 source_exposure='Worker full proof before original/root full proof; full finite-line-act prerequisite exposed and credited. Root alternative saved08:17:22.353307UTC before full worker/original, with outline during writing disclosed. Full later original comparison agrees with circle doubling and checks both methods.',
 scope=source[eid]['statement'],original_statement=source[eid]['statement'],
 events=[('root and /root/four_state_reproof','independent re-proof',checks),('root','computation or formal certificate','Fresh exact-Fraction execution08:20:27.183936UTC:3 coefficient identities,21 C2-bar homotopy identities,63 horizontal AW chain-map identities and21 full diagonal identities through bar degree6;48 rational circle/reflection tests. Nonsymmetric chosen-edge homotopy fails with residual ea tensor m minus eb tensor m at bar degree1. Finite controls only.'),('/root/four_state_reproof','targeted proof check','Read all111 program and23 result lines, checked all signs and reconstructed adverse residual. No defect; no rerun or overwrite needed.')],
 source_tier_basis='Two complete statement-first methods with explicit prerequisite/outline exposures; full source comparison and independent exact-control review.',literature_keys=['FinArchiveTwenty','Hatcher2002'])

(B/'records/c7_strong_minimum_binary_acts_integration.json').write_text(json.dumps({'integrated_at_utc':datetime.now(timezone.utc).isoformat(),'original_rows':['B-00970','B-00964','B-01045'],'presentation_changes':'Author comments add Pro. The binary-act K display alone is line-broken with all terms/signs retained.','checkpoint05_source_boundary_preserved':True},indent=2)+'\n')
