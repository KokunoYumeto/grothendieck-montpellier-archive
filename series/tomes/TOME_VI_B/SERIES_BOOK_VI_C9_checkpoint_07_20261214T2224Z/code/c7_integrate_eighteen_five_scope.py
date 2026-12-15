#!/usr/bin/env python3
"""Print B730 and its fully proved eighteen-arrow boundary lemma."""
from datetime import datetime, timezone
import hashlib
import json
from c7_record_result import B, record_result, record_auxiliary

def main():
    assert not json.loads((B/'records/checkpoint13_stream_timing.json').read_text())['source_freeze_active']
    p = B/'work_notes/c7_b730_eighteen_five_acyclic_scope_draft.tex'
    draft_sha = '6e4eecce08600859d9f21bb3d73b4b5f6a5924cbf0d72c6d50df94aa77b5ef72'
    assert hashlib.sha256(p.read_bytes()).hexdigest() == draft_sha
    unit = json.loads((B/'work_notes/c7_b730_original_record_after_complete_save.json').read_text())
    assert unit['id'] == 'E:FINMON:C:eighteen-five-acyclic-scope'
    assert hashlib.sha256(unit['statement'].encode()).hexdigest() == '135b0e63306047186a9bfdbc67838ade7ec03c102496abc19149957467b3e9a5'
    chapter = 'chapters/finmon_eighteen_five_acyclic_scope.tex'
    assert not (B/chapter).exists()
    text = p.read_text() + r'''

\paragraph{Current verification scope.}
Root read every line of the separate 223-line first proof before opening
the original record, then all 275 lines of fresh control code and its
533-line report, the complete original record and every metadata field,
the 193-line comparison and all 393 lines of the stable printable draft.
The worker read root's independently sealed 202-line proof only after its
own complete save. Both complete boundary arguments are retained above.
Root did not rerun the fresh program or read every raw literal-data byte.
The previously recorded primary-page readings apply to Quillen's
Proposition 2 and Theorem A, pp.~92--93, and Hatcher's Theorem 3.19,
p.~220. No human expert review is claimed.
'''
    (B/chapter).write_text(text)
    checks = ('Root independently sealed a complete202-line proof before the worker proof and original. Root then read every line of the separate223-line first proof before opening the original, all275 control-code and533 report lines, the complete original record and every metadata field, all193 comparison lines and all393 stable draft lines. Both boundary proofs and every actual functor/naturality equation were checked. The expanded auxiliary lemma also excludes a possible outside strong pair by12+6+1>18. No mathematical defect found. Root did not rerun the finite control or read every raw literal-data byte. The isolated two-pass build succeeded with no overfull box, glyph failure or TeX error; full-book build and visual checks follow at the next checkpoint.')
    credit = ('Exact original corollary: AI FINMON archive. Separate complete statement-first derivations: GPT-6 Astra Pro (OpenAI), root and /root/minimum25_reproof. Fresh definition control, original comparison and complete draft: /root/minimum25_reproof. Complete proof/control/source/draft reading, explicit classical locators and printing: root, same model. The printed unrestricted and proper-pair excess bounds, categorical Rees and strong-category minimum are credited as proved inputs. Reasoning effort is not exposed; no human expert review or human-priority claim is made.')
    exposure = ('Root complete proof202 lines sealed2026-12-14T13:48:20.611871Z, SHA11a91bdd0c1298e7fab00d3b78198d612433760f9cc2d063b58ffe948c912482. Worker complete proof223 lines sealed13:59:53.915760Z, SHAed959829386e49459e7b8702661003d8bac3b907c31285e247d77d1bb13c60de, with root proof and original closed. Worker subsequently read root202, finished fresh controls14:04:09.161180Z, then first read the entire original14:04:33.010069Z. Root first-proof reading receipt14:06:29 and control/original receipt14:07:40 record the bounded full outputs. The broader B803 exact statement was opened by root only afterward14:10:25; its original proof and other metadata remain closed and are not inputs here. No historical producer or computation was opened or replayed.')
    control = ('The new definition program work_notes/c7_b730_control/verify.py builds five specified18-arrow categories, two support posets, an actual12-arrow complement and five comma categories. All698 products and3387 associativity equations pass. Six direct natural transformations check102 equations, with12 more in the deleted-object comma. The18-arrow strong-triple boundary and its opposite have actual terminal/initial contractions. The ordered examples give(D,P,R)=(0,3,6) and(9,0,0). Replacing all comparabilities by cover edges gives3 instead of9, residual6. In the nonisomorphic retract,ri=1_0 and ir=e!=1_1; the actual inclusion satisfies44 products, and the comma contraction uses e at a point with two endomorphisms. The attempted identity-preserving fold fails F(ri)=1_1 while F(r)F(i)=e. All15 object budgets4<=k<=18 leave4 or5. These are literal finite constructions and cardinality controls, not a census of arbitrary categories.')
    files = ['c7_b730_root_complete_preoriginal.md','c7_b730_root_complete_preoriginal_scope.json','c7_b730_complete_statement_first.md','c7_b730_complete_statement_first_scope.json','c7_b730_control/verify.py','c7_b730_control/report.json','c7_b730_control/literal_categories.json','c7_b730_original_record_after_complete_save.json','c7_b730_original_exposure_receipt.json','c7_b730_full_original_comparison.md','c7_b730_eighteen_five_acyclic_scope_draft.tex','c7_b730_root_worker_firstproof_review.json','c7_b730_root_control_original_review.json','c7_b730_isolated/build_receipt.json']
    assert all((B/'work_notes'/s).is_file() for s in files)
    records = '; '.join('work_notes/'+s for s in files)
    human = dict(human_names='Daniel Quillen; Allen Hatcher', human_sources='Quillen1973; Hatcher2002', human_loci='Quillen1973 section1 Proposition2 p92 and TheoremA p93; Hatcher2002 Theorem3.19 p220. Previously recorded categorical Rees, strong minimum23 and excess-theorem inputs.', human_reading='Previously recorded primary-page scopes apply. All current new proof, program/report, original and final draft lines specified in checks were read by root. No new external full-source or raw-census reading is claimed.')
    after = 'chapters/finmon_category_lower_seventeen'
    stamp = record_result(row_id='B-00730', chapter=chapter, label='cor:finmon-eighteen-five-acyclic-scope', title='The five-object support of an eighteen-arrow candidate', environment='corollary', after=after, checks=checks, credit=credit,
        reason='The unrestricted excess theorem on the identity functor leaves four or five objects. At five objects, actual retract deletion, the proved proper-pair bound and two complete eighteen-arrow large-component equality counts exclude every nonsingleton strong component. The literal support functor and unchanged arrow partition give D+P+R=9 with all comparable pairs counted.',
        faithfulness='The full exact original eighteen-arrow, at-least-four-object assertion is proved. The four-object alternative carries no added support assertion; acyclicity and the specified D/P/R identity are asserted exactly for five objects. The broader source B803 is not used or declared checked by this result. The separately proved boundary lemma has its explicit stronger no-retract/connected five-object scope.', records=records, source_exposure=exposure, scope=unit['statement'], original_statement=unit['statement'],
        events=[('root','independent re-proof','Complete202-line derivation saved with worker proof and original closed.'),('/root/minimum25_reproof','independent re-proof','Complete223-line derivation saved with root proof and original closed; prior printed inputs disclosed.'),('/root/minimum25_reproof','computation or formal certificate',control),('root','targeted proof check',checks)], literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002'], source_tier_basis='Two separately sealed complete proofs, exact category maps, new definition controls and full original comparison.', **human)
    record_auxiliary(label='lem:finmon-eighteen-three-strong-boundary', title='The proper-three-object boundary at eighteen arrows', chapter=chapter, after=after, parent_eid=unit['id'], credit=credit, checks=checks, records=records,
        scope='Every connected finite category with five objects, at most18 arrows including identities, no distinct-object retractions and a proper strongly connected component on at least3 objects has exactly18 arrows and an actual initial or terminal object. The contracted-tree count and the separate direct component-degree count prove this without a projective-plane premise.', exposure=exposure, **human)
    with (B/'DECISIVE_STEPS.md').open('a') as f:
        f.write('\n## C7 B730: the eighteen-arrow equality and the literal support count\n\nThe decisive new step retains equality in n>=2k+s^2-1. It forces the three-component path, singleton crossings and an actual initial or terminal outside object; a separate component-degree proof is printed as well. The other decisive identity counts all comparable pairs in18=5+D+E+P. The retract comparison remains the full inclusion with its comma transformation even when ir is not an identity. '+control+'\n')
    with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write('\n## C7 B730: completing the proper-three-object boundary\n\nRoot and worker derived the exact support assertion separately from the clean statement. The worker supplied the contracted-tree count and root supplied the direct component-degree analysis; the full printable text retains both. The source invokes a broader twenty-one-arrow assertion, but the needed eighteen-arrow equality case was established directly before source exposure. The finite control detects precisely the two tempting substitutions in the count and retract map. '+credit+'\n')
    p=B/'TOME.tex'; t=p.read_text(); anchor=r'\chapter*{New findings}'; assert t.count(anchor)==1
    t=t.replace(anchor,anchor+r'''
\paragraph{Five-object support at eighteen arrows.}
Corollary~\ref{cor:finmon-eighteen-five-acyclic-scope} proves the exact
four-or-five-object alternative. In the five-object case the support is
acyclic and its corner, parallel and full-comparability excesses sum to
nine. Lemma~\ref{lem:finmon-eighteen-three-strong-boundary} retains two
complete counts forcing an actual initial or terminal object at the
proper-three-object equality boundary.
''',1);p.write_text(t)
    r=dict(printed_at_utc=stamp, completed_at_utc=datetime.now(timezone.utc).isoformat(), chapter=chapter, chapter_sha256=hashlib.sha256((B/chapter).read_bytes()).hexdigest(), worker_draft_sha256=draft_sha, exact_changes=['Append actual root reading scope and exact previously read classical locators.'], checks=checks, control=control, original_source_fault_found=False, original_producer_opened=False, original_computation_replayed=False)
    (B/'records/c7_eighteen_five_scope_integration.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({k:r[k] for k in ['printed_at_utc','chapter','chapter_sha256']},indent=2))

if __name__=='__main__':
    main()
