#!/usr/bin/env python3
"""Print the checked B1047 proof and exact attribution/control scopes.

Prepared for root's full reading and execution. This helper has not been
executed by its author; importing it does not perform the integration.
"""
import csv
import hashlib
import json
from datetime import datetime, timezone

from c7_record_result import B, record_result


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    eid = 'E:FINMON:C:unicyclic-graph-correspondence'
    draft = B / 'work_notes/c7_b1047_unicyclic_graph_draft.tex'
    draft_hash = 'e3ecba13a6ac86db14a07554e6e6834f8a96bca2abf59c71c326052ab56cafbd'
    inputs = {
        'work_notes/c7_b1047_unicyclic_graph_statement_first.md':
            '48c5ff42c464ce4bab91b843e494577d49c0bf40344e7be6e69bd132128f9dbe',
        'work_notes/c7_b1047_definition_control/verify.py':
            '7f96291cca164894f7d6d6825339435ad63bb035401f31b824607325761224f3',
        'work_notes/c7_b1047_definition_control/report.json':
            '63443d1886f943074c8bb9f81f2b6d72eb311c31d0edfbbe1d175bcb5b7f7d13',
        'work_notes/c7_b1047_definition_control/literal_data.json':
            'c2881c36e74bf1be6afd56f7159a7ea7a0c3e94780e1d2b4751126a98cd6c1d2',
    }
    assert sha(draft) == draft_hash
    for path, digest in inputs.items():
        assert sha(B / path) == digest, path
    raw = next(
        line for line in
        (B.parents[1] / 'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl')
        .read_bytes().splitlines(keepends=True)
        if json.loads(line)['id'] == eid
    )
    unit = json.loads(raw)
    assert hashlib.sha256(raw).hexdigest() == 'a274cf484a7e0878874155f3dfa8669d85947461925beef59540ada73c890181'
    assert hashlib.sha256(unit['statement'].encode()).hexdigest() == '0fd234a2783f543f832416b6a4e0d39c03889a189adc6beddacb56d421fa3cc5'
    assert hashlib.sha256(unit['proof'].encode()).hexdigest() == 'c4b383d836941a85a0d6f9595db80bf36303b6a94e59edd8cd17b328f1055e10'
    chapter = 'chapters/finmon_unicyclic_graph_correspondence.tex'
    label = 'lem:finmon-unicyclic-graph-correspondence'
    after = 'chapters/finmon_right_zero_five_state_minimum24'
    assert not (B / chapter).exists()
    assert '\\tag{' not in draft.read_text()
    assert (B / 'TOME.tex').read_text().count('\\input{' + after + '}') == 1
    with (B / 'INVENTORY.tsv').open() as handle:
        row = next(r for r in csv.DictReader(handle, delimiter='\t')
                   if r['row_id'] == 'B-01047')
    assert row['source_id'] == eid and not row['status']

    checks = (
        'Root fully read the separate 337-line statement-first proof, the 183-line '
        'definition-only control, its 71-line report, the 146-line complete original '
        'comparison, the 367-line printable draft, and the complete original JSONL153 '
        'record with its 1089-character proof and all metadata. Root checked the '
        'chronological bar faces, natural augmentation-kernel/cone comparison, '
        'degree-one cycle-chain equation, actual invariant-cycle inclusion, strict '
        'rotation-equivariant power map, and exact chain polynomial. The tree '
        'contraction proves only the underlying coefficient equivalence; the '
        'equivariant bar map is the inclusion. Root read the full fresh code/report '
        'without replay and did not claim a separate root statement-first derivation. '
        'Worker ran two isolated pdfLaTeX passes successfully, with no errors, '
        'overfull boxes, undefined references, or rerun request; the wrapper used '
        'one conservative number placeholder for the newly integrated B860 and '
        'two bibliography placeholders. No full book build was made for this target.'
    )
    credit = (
        'Original assertion: credited AI FINMON archive. Separate statement-first '
        'derivation, fresh definition control, full original comparison, and draft: '
        'GPT-6 Astra Pro (OpenAI), /root/brief_review. Full root mathematical, '
        'code/report, original, comparison, and draft review and printing: same '
        'model, root. Prior exposure to the printed connected-six graph proof, '
        'the complete B860 derivation, and the B906 bar draft is disclosed. '
        'The current proof explicitly supplies all graph, bar, and cofiber maps. '
        'SERIES_BOOK_VI_C7; reasoning effort not exposed; no human expert review '
        'or novelty claim.'
    )
    records = '; '.join([
        'work_notes/c7_b1047_unicyclic_graph_statement_first.md',
        'work_notes/c7_b1047_unicyclic_graph_statement_first_scope.json',
        'work_notes/c7_b1047_original_postseal.json',
        'work_notes/c7_b1047_unicyclic_graph_postcomparison.md',
        'work_notes/c7_b1047_definition_control/verify.py',
        'work_notes/c7_b1047_definition_control/report.json',
        'work_notes/c7_b1047_definition_control/literal_data.json',
        'work_notes/c7_b1047_definition_control/printable_check_report.json',
        'work_notes/c7_b1047_definition_control/printable_check.log',
        'work_notes/c7_b1047_unicyclic_graph_draft.tex',
        'work_notes/c7_b1047_root_print_review.json',
    ])
    exposure = (
        'Only clean statement/title/kind and inventory status fields were exposed '
        'before the complete 337-line proof was sealed at '
        '2026-12-14T10:49:09.121483+00:00. The full original record was first opened '
        'at 2026-12-14T10:49:20.796922+00:00 and read completely. The fresh '
        'definition-only control was then written and ran once at '
        '10:52:24.359869--10:52:24.382171 UTC. Root separately read every proof, '
        'control/report, comparison, draft, and original-record line before '
        'authorizing printing. No target producer or historical census was used.'
    )
    computation = (
        'Fresh standalone control of one triangle with an attached two-edge tree: '
        'all 3125 vertex functions yield 419 unit-edge-or-collapse maps, with '
        'cycle degrees zero in 353 cases and plus/minus one in 33 cases each. '
        'All 33 degree-one maps preserve the literal cycle and have the exact '
        'rotation form. Exact integer chain equations, the actual cycle inclusion '
        'for a two-element actor monoid, and the degree-four polynomial and all '
        'three rotation-lift identities pass. Known answer: the trivial-monoid '
        'cofiber has reduced cellular dimensions (1,5,5), boundary ranks (1,4), '
        'and Betti numbers (0,0,1), agreeing with S2. A degree-two substitute fails '
        'rotation equivariance at vertex zero, with images 2 and 1. Extending '
        'the degree-four cycle map by identity on the tree has nonzero '
        'commutator (1,1,1,0,0) on its first tree edge. This checks one fixed '
        'graph and the specified maps, with no monoid-action census or general '
        'homotopy-orbit homology computation claimed. Root reviewed without replay.'
    )

    (B / chapter).write_bytes(draft.read_bytes())
    stamp = record_result(
        row_id='B-01047', chapter=chapter, label=label, title=unit['title'],
        environment='lemma', after=after, checks=checks, credit=credit,
        reason=(
            'The full bar gives H2 of the cofiber equal to the coinvariants of '
            'the one-dimensional cycle module. Nonzero H2 forces every actor '
            'degree to be one. The unit-speed cycle-chain equation makes the '
            'unique cycle invariant; its actual equivariant inclusion is an '
            'underlying equivalence and induces a cofiber homotopy equivalence. '
            'The degree-(ell+1) cycle power map commutes with every actor and '
            'satisfies the exact polynomial (h-1)(h-(ell+1))=0 on the full bar '
            'and cone. Its degree-two eigenvalue and cup naturality exclude '
            'the projective-plane square.'
        ),
        faithfulness=(
            'The complete original finite-monoid, connected finite-graph, '
            'unit-speed edge-or-collapse, and one-dimensional rational H1 '
            'hypotheses are retained. The space is the actual action '
            'homotopy-colimit projection cofiber, and the conclusion remains '
            'exclusion of CP2 homotopy type. No action-image quotient is used.'
        ),
        records=records, human_names='Allen Hatcher', human_sources='Hatcher2002',
        human_loci=(
            'Algebraic Topology: CW homotopy gluing and the CW Whitehead theorem, '
            'cellular chains, field universal coefficients, and cup naturality. '
            'The complete action-bar and mapping-cone comparisons are supplied '
            'in the printed proof.'
        ),
        human_reading=(
            'Existing cited textbook source in the tome. No new primary-source '
            'reading is claimed for this target. The current worker and root '
            'checked the explicit bar/cone, graph-inclusion, and polynomial '
            'arguments in full; their precise original-source exposure is recorded.'
        ),
        source_exposure=exposure, scope=unit['statement'],
        original_statement=unit['statement'],
        events=[
            ('/root/brief_review', 'independent re-proof',
             'Complete 337-line statement-first proof sealed before target proof, '
             'remaining metadata, or producers. Prior connected-six, B860, and '
             'B906 method exposure is disclosed. All bar, invariant-cycle '
             'inclusion, and power-map comparisons are explicitly derived.'),
            ('root', 'targeted proof check', checks),
            ('/root/brief_review', 'computation or formal certificate', computation),
        ],
        source_tier_basis=(
            'Complete separate statement-first proof, full root proof/code/report/'
            'original/comparison/draft reading, and explicit actual maps and '
            'finite decisive-step controls.'
        ),
        literature_keys=['FinArchiveTwenty', 'Hatcher2002'],
    )
    review = dict(
        completed_at_utc=datetime.now(timezone.utc).isoformat(), original_id=eid,
        original_record_sha256=hashlib.sha256(raw).hexdigest(), printed_at_utc=stamp,
        draft_sha256=draft_hash, chapter=chapter, chapter_sha256=sha(B / chapter),
        root_reading_scope=checks, control_scope=computation,
        comparison=(
            'No source defect. The original and sealed derivation use the same '
            'cycle-invariance and commuting-power route. The complete natural '
            'bar comparison and chain polynomial are printed; the tree '
            'contraction is used only for the underlying coefficient equivalence.'
        ),
        root_control_replay=False,
    )
    for path in ('work_notes/c7_b1047_root_print_review.json',
                 'records/c7_unicyclic_graph_integration.json'):
        (B / path).write_text(json.dumps(review, indent=2) + '\n')
    with (B / 'DECISIVE_STEPS.md').open('a') as handle:
        handle.write(
            '\n## C7 B1047: the invariant cycle and its power polynomial\n\n'
            'The decisive cycle-chain equation is a_m z=z. Its coefficient norm '
            'equals the cycle length, while each original edge contributes at '
            'most one unit edge, forcing the unique cycle to be invariant with '
            'each actor a positive cellular rotation. The actual equivariant '
            'inclusion induces the bar/cofiber homotopy equivalence. The power '
            'h(t)=(ell+1)t on that cycle fixes vertices, commutes strictly with '
            'every original actor, and satisfies (h-1)(h-(ell+1))=0 on cellular '
            'chains and the complete cone. Its second-cohomology eigenvalue '
            'and cup naturality exclude the CP2 square.\n\n'
            'The compact definition control '
            'work_notes/c7_b1047_definition_control/verify.py uses one triangle '
            'with an attached two-edge tree. It examines all 3125 vertex '
            'functions, retains 419 edge-or-collapse maps, and checks all 33 '
            'degree-one maps, the actual cycle inclusion, and the degree-four '
            'polynomial/rotation equations. Its known-answer trivial-monoid '
            'cofiber has reduced Betti (0,0,1). The degree-two map fails '
            'rotation at vertex zero with images 2 and 1. The degree-four '
            'map extended by identity on the tree has commutator equal to '
            'the nonzero cycle (1,1,1,0,0) on the first tree edge. These are '
            'exact finite controls; the universal statement is the complete '
            'analytical proof.\n'
        )
    with (B / 'HOW_THE_RUN_WORKED.md').open('a') as handle:
        handle.write(
            '\n## C7 B1047: carrying the cycle argument to its original general scope\n\n'
            'After the five-state right-zero minimum and the complete acyclic-corner '
            'bar review, brief_review selected the unresolved unicyclic graph '
            'entry using only its clean statement and status. The complete '
            '337-line derivation was sealed at 10:49:09.121483 UTC before '
            'target-proof exposure. The original record was opened at '
            '10:49:20.796922 UTC and agreed with the independently assembled '
            'cycle-invariance and commuting-power route. A fresh definition '
            'control then checked the exact invariant inclusion and power '
            'polynomial, with a known-answer cofiber and concrete failing '
            'substitutes. Root read every proof, code/report, comparison, '
            'draft, and original-record line before printing. The contraction '
            'of attached trees is used only to prove the underlying coefficient '
            'equivalence; the actual equivariant bar map is always the cycle '
            'inclusion. Automatic equation labels and references were used '
            'throughout the printable draft.\n'
        )


if __name__ == '__main__':
    main()
