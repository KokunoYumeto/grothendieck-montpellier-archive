"""Complete the explanatory records after Chapter 5's separate admission.

Prepared by the Chapter 5 writer. This file is deliberately not an admission
script: it does not write the manuscript, inventory, provenance, status or
check-event tables. Run it only after INCIDENCE_ADMISSION_RECEIPT.json exists.
Every mutation is prepared and checked before the first write. Re-execution
with the same completed receipt makes no changes.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import io
import json
import re

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent / 'work_analysis/incidence_order'
REVIEW = ROOT.parent / 'work_analysis/incidence_order_independent'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/prompt_scope_audit'
ADMISSION = ROOT / 'records/INCIDENCE_ADMISSION_RECEIPT.json'
DONE = ROOT / 'records/INCIDENCE_POST_ADMISSION_RECORDS.json'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def rows(path):
    with path.open(newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'


def tsv_text(values, fields):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t')
    writer.writeheader()
    writer.writerows(values)
    return stream.getvalue()


def main():
    assert ADMISSION.is_file(), 'The separately checked admission must exist first.'
    admission = load(ADMISSION)
    admission_hash = sha(ADMISSION)
    if DONE.exists():
        old = load(DONE)
        assert old['admission_receipt_sha256'] == admission_hash
        print(json.dumps({'already_completed': True, 'receipt': str(DONE)}))
        return

    audit_path = ROOT / 'records/INCIDENCE_AUDIT_RECEIPT.json'
    audit = load(audit_path)
    packet = ROOT / 'records/incidence'
    candidate_path = packet / 'CHAPTER_CANDIDATE_RECEIPT.json'
    candidate = load(candidate_path)
    formal_list = load(packet / 'CHAPTER_PRINTED_STATEMENTS.json')
    formal = {v['label']: v for v in formal_list}
    decisions = rows(packet / 'CHAPTER_ROW_CANDIDATES.tsv')
    row_verdicts = {v['row_id']: v for v in rows(ROOT / 'records/incidence_row_verdicts.tsv')}
    formal_verdicts = {v['label']: v for v in rows(ROOT / 'records/incidence_statement_verdicts.tsv')}
    source_read_path = REVIEW / 'SOURCE_READ_RECEIPT.json'
    source_read = load(source_read_path)
    writer_sources = load(packet / 'CHAPTER_HUMAN_SOURCES.json')
    exact_locators = load(packet / 'CHAPTER_EXACT_LOCATORS.json')
    changes = load(ROOT / 'records/INCIDENCE_ADMISSION_CHANGES.json')
    binding = load(ROOT / 'records/INCIDENCE_FINAL_PAGE_BINDING.json')
    chapter = ROOT / 'chapters/05_incidence_order.tex'
    clean = ''.join(line for line in chapter.read_text().splitlines(keepends=True)
                    if not line.lstrip().startswith(r'\resultid{'))

    assert audit['approved_for_admission'] is True and binding['approved'] is True
    assert sha(chapter) == admission['chapter_sha256'] == audit['chapter_sha256']
    assert hashlib.sha256(clean.encode()).hexdigest() == admission['mathematical_text_sha256']
    assert admission['independent_audit_sha256'] == sha(audit_path)
    assert admission['final_page_binding_sha256'] == sha(ROOT / 'records/INCIDENCE_FINAL_PAGE_BINDING.json')
    assert set(formal) == set(formal_verdicts) == set(exact_locators)
    assert admission['formal_statements'] == len(formal) == candidate['formal_count']
    assert admission['rows_changed'] == len(changes) == len(audit['eligible_inventory_row_ids'])
    assert admission['eligible_row_statuses'] == audit['eligible_row_statuses']
    actual_statuses = dict(Counter(v['after']['status'] for v in changes))
    assert actual_statuses == admission['admitted_statuses']
    assert candidate['numbers_final'] is True
    assert {v['row_id'] for v in changes} == set(admission['eligible_row_statuses'])
    assert all(v['after']['status'] == admission['eligible_row_statuses'][v['row_id']]
               for v in changes)
    gates = ROOT / 'records/GATES_INCIDENCE.md'
    assert gates.is_file() and all(label in gates.read_text() for label in formal)

    at = admission['admitted_at']
    count = admission['rows_changed']
    proved = actual_statuses.get('proved', 0)
    known = actual_statuses.get('known, cited', 0)
    nformal = admission['formal_statements']
    coverage = dict(Counter(v['coverage'] for v in decisions))
    held = [v for v in decisions if v['coverage'] in {'partial', 'not printed'}]
    preserved = admission['previous_decisions_preserved']
    assert coverage == candidate['coverage_counts']
    assert len(preserved) == coverage['preserved']
    assert set(row_verdicts) == {v['row_id'] for v in decisions}
    marker = '<!-- incidence-post-admission:' + admission['chapter_sha256'] + ' -->'
    updates = {}
    before = {}

    def prepare(path, text):
        assert path not in updates, str(path)
        before[str(path.relative_to(ROOT))] = sha(path) if path.exists() else None
        updates[path] = text

    def append(relative, body):
        path = ROOT / relative
        old = path.read_text()
        assert marker not in old, 'Partial prior update requires review: ' + relative
        prepare(path, old.rstrip() + '\n\n' + marker + '\n\n' + body.strip() + '\n')

    def place(label):
        value = formal[label]
        return value['printed_name'] + ', page ' + value['page']

    findings = [
        ('io:thm-residues',
         r'The fibre of the partial-flag orbit map is the set of connected components of the completion graph. The regular coset version and the general typed-incidence rigidity are proved at their exact scopes.',
         r'Deletion sends an allowed-change orbit to its retained flag; regular coordinates send a translating element to the corresponding stabilizer coset. Vince and Grothendieck are credited at the exact human statements.'),
        ('io:thm-presheaves',
         r'Typed Boolean lower ideals are equivalent to presheaves with actual faces; locally ordered objects have the stated semisimplicial interpretation.',
         r'The category-of-elements map and unique lower-face restrictions are inverse on objects and arrows. This keeps distinct faces with equal vertex sets.'),
        ('io:thm-realization',
         r'The finite Boolean realization has a barycentric homeomorphism from its order complex.',
         r'Sorting barycentric coordinates gives the inverse, including ties. Björner’s classical realization statement is credited separately from the displayed coordinates.'),
        ('io:thm-contour-orientations',
         r'Arbitrary oriented contours are equivalent to fixed-point-free permutations, including two-cycles, empty objects and infinite orbits.',
         r'The edge object indexed by each origin joins that origin to its successor. Maps commute with the successor and send each indexed edge to the edge indexed by the image origin.'),
        ('io:thm-meet-criterion',
         r'The three pairwise lower-bound clauses give the complete rank-three meet criterion and recover elements from vertices and incident faces.',
         r'The edge-edge, edge-face and face-face cases are exhausted separately; the vertex-as-meet clause follows through each incident edge.'),
        ('io:ex-torus',
         r'The finite square torus satisfies the shorter four conditions but has two faces without a meet.',
         r'The map \((x,y)\mapsto(x-y\bmod4,y\bmod2)\) identifies the lattice quotient explicitly. Two faces share two opposite vertices and no edge. This control retains its prior correction credit.'),
        ('io:prop-convex-classes',
         r'Open-segment classes are relative interiors of their minimal faces for arbitrary finite-dimensional convex sets; the one-sided formulation has its printed interval correction.',
         r'The segment-extension formula constructs the minimal face, and opposite rays in a basis give a relative neighborhood. Rockafellar and Weis’s proof of Alfsen’s formula are the exact known predecessors.'),
        ('io:thm-convex-interval',
         r'Every polytope face interval is the face lattice of an explicitly constructed polytope section.',
         r'Quotient the tangent cone by the lower-face direction space and take a positive level section; homogenization and dehomogenization give inverse face maps.'),
        ('io:thm-topological-control',
         r'Finite posets with spherical strict lower intervals can have an open interval equal to a Poincaré homology sphere. The two-maximum and opposite-order variants test the separate manifold clauses.',
         r'For \(K=H*C_3\), nonempty face union with an edge of \(C_3\) identifies the interval with the nonempty face poset of \(H\). Cannon’s double-suspension theorem supplies the ambient sphere. No empty-face minimum is added.'),
        ('io:ex-link-index',
         r'The triangular circle gives the separate upper-link dimension correction.',
         r'The two edges above a vertex form \(S^0\), directly testing \(d-\delta-1\) against the manuscript’s \(d-\delta-2\).'),
        ('io:prop-exceptional-order',
         r'The exceptional adjacent-product order is exactly twice the least common multiple of the relevant pair-product orders.',
         r'The product swaps the final two labels; its square acts by their product. Repeated label values and infinite-order cases are included, with Grothendieck and Hua’s separate contributions retained.'),
    ]
    finding_table = '\n'.join('| ' + place(label) + ' | ' + content + ' | ' + comparison + ' |'
                              for label, content, comparison in findings)
    append('NEW_FINDINGS.md', f'''## Incidence, order, and reconstruction — admitted Chapter 5

Admission: {at}. The complete chapter has {nformal} formal statements and changes {count} whole inventory rows: {proved} proved and {known} known, cited. Its exact source review preserves {candidate['source_occurrence_count']} occurrences. Earlier contribution credit remains separate from the current proof checks; no new priority claim follows from admission.

| Printed result | Mathematical finding | Exact comparison or correction |
|---|---|---|
{finding_table}

The quotient controls also retain the explicit map from the regular action to the natural symmetric-group action, explaining the regular-action restriction in the section theorem. The octahedral flag bijection tests disconnected partial residues. All corrections are proved in the chapter, and the exact source/disposition mapping is retained in records/INCIDENCE_ADMISSION_CHANGES.json.
''')

    append('NOTATION.md', r'''## Incidence and order: definitions and exact maps

| Data | Meaning or specified map |
|---|---|
| \(\mathcal F_T(P)\) | Actual partial flags retaining the ranks in \(T\); deletion gives \(F/\langle s_i:i\notin T\rangle\to\mathcal F_T(P)\). |
| \(G_I\) | The subgroup generated by the indexed generators; regular flag coordinates identify allowed-change components with its cosets. |
| \(\int X\) | Actual presheaf elements with their types; restriction supplies the lower-face order. |
| \(V_d\) | The actual vertices below a face \(d\); the canonical map is \(d\mapsto V_d\). |
| \(a,b\) for a contour | The changes of endpoint and of incident edge; the two translation orbits retain the orientation doublet. |
| \(e_v\) | The actual edge indexed by its origin \(v\), with endpoints \(v,f(v)\), in the inverse construction for a fixed-point-free permutation \(f\). |
| \(F_x\) in a convex set \(C\) | \(\{y\in C:x+\epsilon(x-y)\in C\text{ for some }\epsilon>0\}\), the minimal face containing \(x\). |
| Polytope face interval | Project the tangent cone by the lower-face direction space and take the stated positive affine section. |
| Topological interval control | For \(K=H*C_3\) and a circle edge \(e\), the inverse maps are \(\sigma\mapsto\sigma\cup e\) and \(F\mapsto F\setminus e\). |
| Full Coxeter flag | A chamber coordinate and an ordering of generating labels; the last change right-multiplies by the last generator. |

Each symbol has its local domain in the printed statement and its inventory context. In particular, the arbitrary quotient-action statement and its regular-action section specialization have distinct explicit domains, linked by the printed equivariant map.
''')

    append('DECISIVE_STEPS.md', r'''## Incidence, order, and reconstruction

The deletion fibre is a completion graph, so allowed changes give its connected components without discarding any actual incidence. In regular coordinates these changes are right multiplications. Common representatives of compatible cosets then supply the reconstruction and every section. The separate natural action of \(S_4\), reached by \(g\mapsto g(3)\), tests exactly why the final faithful-section conclusion requires the regular action.

Boolean ideals recover each actual face as its presheaf element and its type. The inverse restriction map is checked on all arrows. Ordered vertex subsets give the face maps, and successive differences of sorted barycentric coordinates give the inverse realization map, including coincident coordinate levels. The two-edge circle shows why one cannot discard actual face multiplicities.

Alternating the contour changes gives the dihedral translation. Its two orbits retain the orientation doublet, including the digon where a vertex successor loses a choice. Indexing each actual edge by its origin extends the inverse to arbitrary fixed-point-free permutations and all commuting maps. The rank-three meet proof exhausts three pair types; the finite torus exhibits the omitted face-face condition by two opposite common vertices.

The minimal convex face is constructed by segment extension, and a finite basis of opposite rays supplies its relative interior. Active constraints recover closed faces; the quotient tangent cone and its positive section identify every face interval. The simplex-link map proves the PL interval result. The Poincaré join, followed by one maximum, two maxima or opposite order, tests the stronger topological assertions with explicit interval isomorphisms. The triangle-circle index test is a separate calculation.

Finally, a Coxeter flag has a unique chamber and generator order. The exceptional adjacent product swaps the last two labels; its square is the pair product. The parity and pair-order calculation gives the complete order formula, including repeated values and infinite orders.

The different reviewer's main and supporting reconstructions were frozen before writer-proof exposure. Seven orientation-fibre products, detailed dihedral controls and later scope completions were checked at their recorded post-exposure scope. Finite programs corroborate their specific cases; the general arguments are the full printed proofs.
''')

    append('GATES.md', f'''## Chapter: incidence, order, and reconstruction

The complete chapter is admitted at {at}: {nformal} formal blocks and {count} new whole-row decisions. `records/GATES_INCIDENCE.md` answers Gates 0–8 for the chapter and each of its {nformal} formal items. The different reviewer's exact source, proof, context and row verdicts are in `records/INCIDENCE_AUDIT_RECEIPT.json`, `records/incidence_statement_verdicts.tsv`, `records/incidence_row_verdicts.tsv` and `records/incidence_provenance_review.tsv`.

Gate 0 retains the exact Grothendieck questions and known assertions, Vince's residue criterion, Schulte's coset reconstruction, Davis's parabolic inputs, Björner's realization, Rockafellar's face partition, Weis's proof of Alfsen's formula, the PL link source and Cannon's double suspension. The independent reader's own source scopes are preserved; earlier AI proofs and corrections remain separately credited.

Gate 1 is the explicit reconstruction of partial incidences, actual Boolean faces, contour orientations, convex face intervals and full Coxeter flags, with counterexamples settling the source's stronger claims. Gate 2 consists of the deletion-fibre map, common coset representatives, category of elements, barycentric inverse, origin-indexed edges and quotient-cone section. Gate 3 combines the frozen separate reconstructions, exact negative controls and recorded targeted scope repairs.

Gate 4 is reflected in every context: arbitrary infinite sets where proved, finite Boolean ideals, exact ordered-face morphisms, polygon-only split sequence, no-parallel-edge placements, arbitrary convex sets before the polytopal specialization, the regular-action quotient specialization and the PL/topological boundary. The {len(held)} partial or unprinted scopes remain undecided, and {len(preserved)} prior decisions are preserved.

Gate 5 compares actual maps with the closest inspected human statements and records the Schulte index slips, exact convex predecessors and inherited torus credit. Gate 6 gives the chapter abstract, definitions and quotable results, with their proof pages. Gates 7–8 consolidate each shared method once, retain each control for its distinct failed clause and keep the complete corrections in the methods chapter. The whole tome remains incomplete. The independent final page binding verifies both editions; no new human expert or formal proof verification is asserted.
''')
    gate_path = ROOT / 'GATES.md'
    updated = updates[gate_path]
    updated, replaced = re.subn(
        r'The first four admitted chapters contain 134 printed formal statements\.',
        f"The first five admitted chapters contain {admission['all_formal_statements']} printed formal statements.",
        updated, count=1)
    assert replaced == 1
    updates[gate_path] = updated

    pdf_lines = []
    for stem, value in admission['pdfs'].items():
        bound = admission['page_bounds'][stem]
        assert not value['log_problems'] and not value['overfull_above_2pt']
        pdf_lines.append(f"- {stem}: {bound['pages']} pages; PDF SHA-256 {value['pdf_sha256']}; log SHA-256 {value['log_sha256']}.")
    pdf_summary = '\n'.join(pdf_lines)
    summary = f'''## Chapter 5 admission, {at}

Chapter 5 is admitted with {nformal} formal statements and {count} new complete decisions: {proved} proved and {known} known, cited. The exact review covers {len(decisions)} candidate rows and {candidate['source_occurrence_count']} source occurrences. {len(preserved)} earlier decisions remain unchanged, while {coverage['partial']} partial and {coverage['not printed']} unprinted scopes remain undecided. Cumulative inventory statuses: {json.dumps(admission['whole_inventory_statuses'], ensure_ascii=False)}.

The actual new dispositions are in records/INCIDENCE_ADMISSION_CHANGES.json. The cumulative formal count is {admission['all_formal_statements']}; the chapter access tiers are {json.dumps(admission['formal_access_tiers'], ensure_ascii=False)}, with definitions counted separately. Current totals are {admission['library_link_rows_total']} library links, {admission['integration_link_rows_total']} integration links and {admission['current_events_total']} recorded current events. This compilation does not create new proof events or redate the existing ones.

The chapter proves the orbit-fibre and regular-coset comparisons, Boolean and semisimplicial reconstruction, complete contour/orientation maps, rank-three meet criterion, convex face and interval maps, PL interval result, finite topological controls and full Coxeter flag/order formulas. Every admitted source row is mapped at its whole scope. The exact known human statements and the earlier AI corrections retain their separate credits.

Both final logs are clean under the required gates, and all final pages have actual visual-review coverage:

{pdf_summary}

The final binding and all source/context/audit hashes are preserved in the admission receipt. Mathematical movement is the integrated chapter, its {count} actual row decisions and the proof checks already entered at their true dates. Metadata, gate compilation and packaging are not counted as movement. The next manuscript chapter is convolution; its existing independent derivations and exact primary comparisons remain in the working packet.
'''
    append('REPORT.md', summary)
    append('PROGRESS_LEDGER.md', summary)

    append('REFEREE.md', f'''## Chapter 5 — separate final referee review

The different reviewer approved all {nformal} formal assertions, all {count} new whole-row decisions, every necessary context and all {len(preserved)} preserved earlier dispositions. All {len(held)} held rows retain their exact unresolved clauses. The complete source and proof verdicts bind the final source hash and every candidate file.

The review repaired the regular-action qualification in the quotient proposition and checked its explicit symmetric-group witness. It required the full minimal-face relative-interior argument, arbitrary typed-incidence rigidity, arbitrary contour/permutation equivalence, injective/no-parallel prescribed placements and exact self-contained context domains. It identified direct human precedents for the vertex-complex, overlap, contour-equivalence and convex-face statements; their statuses and credits were corrected at the complete-statement scope. The Schulte display slips were recorded without changing the known theorem's mathematical status.

The independent freezes precede writer-proof comparison at their stated scopes; later additions retain targeted-check status. The final item reasons are in records/incidence_statement_verdicts.tsv, and the exact source rows in records/incidence_row_verdicts.tsv. Final visual/build approval is bound separately. No current review is substituted for an unperformed human expert or proof-assistant check.
''')
    append('records/HOW_THE_RUN_WORKED.md', r'''## Chapter 5 roles, source access and exposure

The incidence writer preserved its original core, coset, extended-scope, convex and targeted torsor derivations. Their source exposure and later credit corrections remain immutable. Root independently constructed the exact Poincaré interval control and later supporting maps with its prior main-proof exposure disclosed. The different reviewer received only definitions and statements for its two principal reconstruction freezes, then read and compared all writer proofs and every discovered source row.

Later scopes were completed with actual proofs: the full convex minimal face, arbitrary typed-incidence rigidity, arbitrary oriented contours and the regular-action specialization. Those are recorded as later targeted checks. The reviewer's seven orientation-map and dihedral calculations were executed after the relevant proof exposure. The writer's finite program and root's interval-map program retain their actual execution dates, source hashes and bounded case scopes.

Exact human-source roles and AI contributions are stored separately. The source search found the direct Rockafellar and Alfsen-through-Weis predecessors; it also located two Schulte index slips and retained the earlier torus correction credit. Root and the independent worker divided final PDF inspection, with all pages bound to their exact PDF and image hashes. Auxiliary-page refreshes changed neither the first actual event dates nor the mathematical statements. The separate root admission changed only the reviewed whole-row statuses; this explanatory script appends no check events.
''')

    held_lines = []
    for item in held:
        checked = row_verdicts[item['row_id']]
        assert checked['review_decision'] == 'approved hold at the stated incomplete scope'
        held_lines.append(f"- {item['row_id']} ({item['source_id']}; {item['coverage']}): {checked['individual_source_scope_reason']}")
    append('OPEN_DECISIONS.md', '## Incidence and order: exact remainders after Chapter 5\n\n'
           + '\n'.join(held_lines)
           + '\n\nThese whole-row holds preserve the original source assertions and historical checks. Printed partial clauses are not counted as completed rows. Previously admitted rows retain their existing proof/status records.\n')

    plan = ROOT / 'TOME_PLAN.md'
    old_plan = plan.read_text()
    old_phrase = 'The active manuscript chapter is incidence and order.'
    assert old_plan.count(old_phrase) == 1 and marker not in old_plan
    new_phrase = (f'Chapter 5 is incidence, order, and reconstruction, admitted with {nformal} formal statements '
                  f'and {count} new complete row decisions. The active manuscript chapter is convolution.')
    prepare(plan, old_plan.replace(old_phrase, new_phrase).rstrip() + '\n\n' + marker
            + f'\n\n## Incidence admission and the next chapter, {at}\n\n'
            + f'The {len(held)} remaining discovered incidence scopes keep their individual reasons in OPEN_DECISIONS.md. '
            + 'Convolution proceeds from its frozen independent reconstruction and inspected primary sources. '
            + 'Its prepared proofs must be assembled, reviewed at every exact row scope and admitted before the next manuscript chapter begins.\n')

    # Preserve the reader's own exact source record, including its first date.
    # These are authored check records, not copied external source documents.
    source_destination = packet / 'INDEPENDENT_SOURCE_READ_RECEIPT.json'
    assert not source_destination.exists()
    prepare(source_destination, source_read_path.read_text())
    reading_path = ROOT / 'records/READING_SCOPE.tsv'
    old_readings = rows(reading_path)
    reading_fields = list(old_readings[0])
    new_readings = []
    uses = {
        '70': 'Quotient-action assertions, exact action maps, and the source flag/rigidity conventions; per-statement use is in the exact locator map.',
        '75': 'Graphs, paired adjacency tests, origin data, arbitrary fixed-point-free permutations and cyclic torsors.',
        '76': 'Adjacent incidence ranks, actual Boolean faces, ordered vertices, partial flags and the weaker overlap statement.',
        '78': 'The contour equivalence, admissible stabilizers, finite and infinite models, orientation doublets and cyclic torsors.',
        '87': 'Convex segment classes, orientation fibres, bounded meets and joins, lower spheres and exact interval dimensions.',
        '88': 'Generating torsors, full Coxeter flags and exceptional adjacent-product orders.',
    }
    for item in source_read['manuscript_texts']:
        cote = str(item['cote'])
        entry = {
            'cote': cote,
            'scan': str(item['supplied_scan']),
            'page_file': Path(item['path']).name,
            'read_scope': ('Chapter 5 independent source review. ' + item['read']
                           + ' Read completed before ' + source_read['own_read_completed_before']
                           + '; this record compilation does not supply a new read date.'),
            'mathematical_use': uses[cote],
            'reading_flag': ('Exact page hash and original access wording retained in '
                             'records/incidence/INDEPENDENT_SOURCE_READ_RECEIPT.json; '
                             'root original-image checks are separate.'),
            'source_sha256': item['sha256'],
            'checked_by': source_read['reviewer'],
        }
        assert set(entry) == set(reading_fields)
        assert not any(v['cote'] == entry['cote'] and v['scan'] == entry['scan']
                       and v['read_scope'] == entry['read_scope'] for v in old_readings)
        new_readings.append(entry)
    prepare(reading_path, tsv_text(old_readings + new_readings, reading_fields))

    scope_path = ROOT / 'records/INCIDENCE_READING_SCOPES.json'
    assert not scope_path.exists()
    prepare(scope_path, json_text({
        'compiled_at': datetime.now(timezone.utc).isoformat(),
        'compiled_by': WHO,
        'admitted_at': at,
        'actual_read_dates_boundary': 'Compilation does not create source reads or reset their dates.',
        'writer_source_metadata': writer_sources,
        'independent_source_receipt': str(source_destination.relative_to(ROOT)),
        'independent_source_receipt_sha256': sha(source_read_path),
        'independent_original_recorded_at': source_read['recorded_at'],
        'independent_manuscript_page_count': len(new_readings),
        'exact_per_formal_locators': exact_locators,
        'root_image_and_topological_source_receipt': 'records/sources/INCIDENCE_ROOT_TOPOLOGICAL_CONTROL.json',
        'external_source_scope': source_read['external_human_sources'],
        'prior_ai_source_comparison_separate': source_read['ai_source_comparison_separate'],
        'scope': 'Own source-access and attribution metadata only; no external human text copied.'
    }))

    # No authority-bearing mathematical records may be mutated by this script.
    forbidden = {ROOT / name for name in ('INVENTORY.tsv', 'PROVENANCE.tsv', 'CHECK_EVENTS.tsv',
                 'LIBRARY_LINKS.tsv', 'TOME.tex', 'records/STATEMENT_STATUS.tsv')}
    assert not forbidden.intersection(updates)
    assert chapter not in updates and ADMISSION not in updates and audit_path not in updates
    assert all('\x0b' not in value and '\x0c' not in value for value in updates.values())
    after = {str(path.relative_to(ROOT)): hashlib.sha256(text.encode()).hexdigest()
             for path, text in updates.items()}
    completion = {
        'at': datetime.now(timezone.utc).isoformat(),
        'who': WHO,
        'admitted_at': at,
        'admission_receipt_sha256': admission_hash,
        'independent_audit_sha256': sha(audit_path),
        'candidate_receipt_sha256': sha(candidate_path),
        'gate_dossier_sha256': sha(gates),
        'chapter_sha256': admission['chapter_sha256'],
        'rows_changed_by_prior_admission': count,
        'admitted_statuses': actual_statuses,
        'formal_statements': nformal,
        'reading_rows_appended': len(new_readings),
        'before_sha256': before,
        'after_sha256': after,
        'new_check_events': 0,
        'scope': 'Post-admission explanations, exact open clauses and actual reading scopes only. '
                 'No manuscript, inventory, status, provenance, event, prior admission, proof or PDF changed.'
    }
    for path, value in updates.items():
        assert (sha(path) if path.exists() else None) == before[str(path.relative_to(ROOT))]
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + '.incidence-prepared')
        assert not temporary.exists()
        temporary.write_text(value)
        temporary.replace(path)
    DONE.write_text(json_text(completion))
    print(json_text(completion))


if __name__ == '__main__':
    main()
