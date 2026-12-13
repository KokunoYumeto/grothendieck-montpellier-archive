"""Complete explanatory records after the separately gated Chapter 7 admission.

Prepared without executing. Dates and counts come from the actual admission.
The script changes no manuscript, inventory, provenance, status, link or event
table. Existing source reads are compiled with their original observers and
dates; no additional proof or source-reading event is created.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import io
import json
import re

R = Path(__file__).resolve().parents[1]
BASE = R.parent
W = BASE / 'work_analysis/profinite_chapter'
REVIEW = BASE / 'work_analysis/profinite_independent_regular'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; /root/prompt_scope_audit'
ADMISSION = R / 'records/PROFINITE_ADMISSION_RECEIPT.json'
DONE = R / 'records/PROFINITE_POST_ADMISSION_RECORDS.json'
csv.field_size_limit(10**9)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def encoded(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'


def tsv(values, fields):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t')
    writer.writeheader()
    writer.writerows(values)
    return stream.getvalue()


def main():
    assert ADMISSION.is_file(), 'Root must complete Chapter 7 admission first.'
    admission = load(ADMISSION)
    admission_hash = sha(ADMISSION)
    if DONE.exists():
        assert load(DONE)['admission_receipt_sha256'] == admission_hash
        print(encoded({'already_completed': True, 'receipt': str(DONE)}))
        return

    packet = R / 'records/profinite'
    audit_path = R / 'records/PROFINITE_AUDIT_RECEIPT.json'
    audit = load(audit_path)
    candidate_path = packet / 'CHAPTER_CANDIDATE_RECEIPT.json'
    candidate = load(candidate_path)
    formal = {entry['label']: entry for entry in load(packet / 'CHAPTER_PRINTED_STATEMENTS.json')}
    verdicts = {entry['label']: entry for entry in rows(R / 'records/profinite_statement_verdicts.tsv')}
    decisions = rows(packet / 'CHAPTER_ROW_CANDIDATES.tsv')
    row_verdicts = {entry['row_id']: entry for entry in rows(R / 'records/profinite_row_verdicts.tsv')}
    changes = load(R / 'records/PROFINITE_ADMISSION_CHANGES.json')
    binding_path = R / 'records/PROFINITE_FINAL_PAGE_BINDING.json'
    binding = load(binding_path)
    chapter = R / 'chapters/07_profinite.tex'
    clean = ''.join(line for line in chapter.read_text().splitlines(keepends=True)
                    if not line.lstrip().startswith(r'\resultid{'))
    assert audit['approved_for_admission'] is True and binding['approved'] is True
    assert sha(chapter) == admission['chapter_sha256'] == audit['chapter_sha256']
    assert hashlib.sha256(clean.encode()).hexdigest() == admission['mathematical_text_sha256']
    assert sha(audit_path) == admission['independent_audit_sha256']
    assert sha(binding_path) == admission['final_page_binding_sha256']
    assert sha(candidate_path) == audit['candidate_receipt_sha256']
    assert set(formal) == set(verdicts) and len(formal) == admission['formal_statements']
    assert set(row_verdicts) == {entry['row_id'] for entry in decisions}
    assert len(decisions) == candidate['candidate_row_count']
    assert candidate['numbers_final'] is True
    eligible = {entry['row_id'] for entry in decisions if entry['coverage'] == 'full'}
    held = [entry for entry in decisions if entry['coverage'] != 'full']
    assert eligible == set(audit['eligible_inventory_row_ids'])
    assert {entry['row_id'] for entry in held} == set(admission['held_inventory_row_ids'])
    assert len(changes) == admission['rows_changed'] == len(eligible)
    assert admission['eligible_row_statuses'] == audit['eligible_row_statuses']
    statuses = dict(Counter(entry['after']['status'] for entry in changes))
    assert statuses == admission['admitted_statuses']
    gates = R / 'records/GATES_PROFINITE.md'
    assert gates.is_file()
    assert all(label in gates.read_text() for label in formal)

    source_path = REVIEW / 'HUMAN_SOURCE_READS.json'
    source = load(source_path)
    writer_source_path = W / 'WRITER_SOURCE_READS.json'
    writer_source = load(writer_source_path)
    source_binding = load(packet / 'CHAPTER_HUMAN_SOURCE_BINDING.json')
    assert sha(source_path) == source_binding['reviewer_human_source_receipt_sha256']
    assert sha(writer_source_path) == source_binding['writer_source_reads_sha256']
    exact = load(packet / 'CHAPTER_EXACT_LOCATORS.json')
    assert set(exact) == set(formal)
    history = load(packet / 'CHAPTER_HISTORICAL_CHECK_PRESERVATION.json')
    assert history['historical_events'] == admission['historical_check_events_preserved']
    assert sha(BASE / history['historical_file']) == history['historical_file_sha256']
    for entry in source['original_images']:
        assert sha(BASE / entry['image_path']) == entry['image_sha256']
        assert sha(BASE / entry['supplied_french_path']) == entry['supplied_french_sha256']
        assert entry['original_image_personally_viewed'] and entry['supplied_french_fully_read']
    for entry in writer_source['original_images']:
        assert sha(BASE / entry['image']) == entry['sha256']
    for entry in writer_source['complete_page_texts']:
        assert sha(BASE / entry['path']) == entry['sha256']

    exposition = load(W / 'GATES_6_8_ADDENDUM.json')
    exposition_receipt = load(W / 'GATES_6_8_ADDENDUM_RECEIPT.json')
    assert sha(W / 'GATES_6_8_ADDENDUM.json') == exposition_receipt['json_sha256']
    assert sha(W / 'GATES_6_8_ADDENDUM.md') == exposition_receipt['markdown_sha256']
    assert {entry['label'] for entry in exposition['own_formal_results']} == {
        label for label, entry in verdicts.items() if entry['access_tier'] == 'd'}

    at = admission['admitted_at']
    count = admission['rows_changed']
    nformal = admission['formal_statements']
    proved = statuses.get('proved', 0)
    known = statuses.get('known, cited', 0)
    corrected = sum(value for status, value in statuses.items() if status.startswith('false as stated'))
    marker = '<!-- profinite-post-admission:' + admission['chapter_sha256'] + ' -->'
    updates = {}
    before = {}

    def prepare(path, text):
        assert path not in updates
        before[str(path.relative_to(R))] = sha(path) if path.exists() else None
        updates[path] = text

    def append(relative, body):
        path = R / relative
        old = path.read_text()
        assert marker not in old, 'A partial completion requires review: ' + relative
        prepare(path, old.rstrip() + '\n\n' + marker + '\n\n' + body.strip() + '\n')

    def place(label):
        entry = formal[label]
        return entry['printed_name'] + ', page ' + entry['page']

    findings = [
        ('thm:prof-index', r'The exact continuum indices of the elementary group and the discrete closure, with full abelianized image and inner containment.', r'Local elementary generation, Roman’kov’s non-finite-generation theorem, lifting and the perfect-coset argument; determinants give the other inclusion’s index.'),
        ('thm:prof-A4', r'The faithful tetrahedral images on generating pairs, inner classes and target-automorphism classes, with the full-image index.', r'Four quotient maps identify the augmentation module; the congruence-kernel and cocycle proof is joined to the separate Fourier commutator-stabilizer proof by explicit coordinates.'),
        ('prop:prof-relation', r'Nontrivial universal kernel words and the corrected abstract and continuous target maps.', r'A reduced free-product word evaluates to the identity on the free generators and nontrivially in the displayed finite permutation quotient.'),
        ('prop:prof-six', r'The complete six-inversion orbit and exactly three same-basis commuting pairs.', r'Literal generator images give the six-slot bijection; direct substitutions and the modulo-three action exclude the extra commuting claim.'),
        ('prop:prof-exponent', r'The exact five positive exponent bounds for equality on every finite target.', r'Unit residues prove the positive cases; determinants on the actual abelian target prove every excluded bound.'),
        ('lem:prof-universal', r'The common tetrahedral quotient and its equivariant augmentation-module realization.', r'The product embedding and Fourier inverse identify the module, its derived subgroup and its center.'),
        ('lem:prof-center', r'The explicit finite graph-cover quotient and faithful relation-module action, proving the known center-free consequence.', r'The exact chain complex gives the quotient order, and traces detect nontrivial deck transformations under the stated prime hypothesis.'),
        ('rem:prof-orbit-refinement', r'The exhaustive two-orbit partition of the matrix generating pairs and the finite faithful-image checks.', r'The disclosed replay computes both complete orbit closures and all finite permutation groups; the structural full-image order remains a proved decomposition.'),
    ]
    finding_table = '\n'.join('| ' + place(label) + ' | ' + result + ' | ' + mechanism + ' |'
                              for label, result, mechanism in findings)
    append('NEW_FINDINGS.md', f'''## Elementary operations: admitted Chapter 7

Admission: {at}. The chapter contains {nformal} formal statements and changes {count} complete source rows: {proved} proved, {known} known and cited, and {corrected} false original assertion with its counterexample and corrected maps. The statements retain the earlier AI-produced operations paper and its named contributor, Floris Alderliefste. The admission gives no new-priority claim.

| Printed result | Finding at the complete stated scope | Decisive argument |
|---|---|---|
{finding_table}

The original bare-power target is corrected by its actual image and the mod-two quotient. The forced-coordinate subscript and the source’s extra commuting transposition have explicit finite counterchecks. The reviewer's frozen commutator-display correction remains separately preserved; its correct original code and its original checking date are unchanged.
''')
    append('NOTATION.md', r'''## Elementary operations: groups and exact actions

| Notation | Domain and meaning |
|---|---|
| \(F_2=\langle x,y\rangle\), \(F=\widehat F_2\) | The discrete rank-two free group and its profinite completion. |
| \(h_0,h_1,h_2\) | \(x,y,(xy)^{-1}\), with product one. Every retained pair is a proved free basis. |
| \(s_\sigma\) | The signed peripheral substitution, composed with the rightmost map first. |
| \(\rho^J\) | The independent unit powers in the retained basis \(J\), with the third coordinate recovered from the product-one equation. |
| \(N_0,E_0\), \(N,E\) | Discrete power and signed elementary groups; their closed profinite counterparts. |
| \(T\) | The closure of the full discrete automorphism image in \(\operatorname{Aut}(F)\). |
| \(N_\Gamma^{\mathrm{abs}},E_\Gamma^{\mathrm{abs}}\) | The algebraically generated abstract power image and its signed extension. |
| \(P_\Gamma^{\mathrm{abs}},\mathcal P\) | The abstract free product of the three power factors and the corresponding free profinite product. Their evaluated targets are specified separately. |
| \([A,B]\) | The fixed convention \(A^{-1}B^{-1}AB\); the opposite convention is transported by conjugation by \(AB\). |
| \(H,D,K(d,g,e),\iota\) | The displayed binary matrix group, its four-dimensional normal subgroup, its generating-pair commutator and \(\iota=e+dg\). |
| \(A_4=(\mathbb F_4,+)\rtimes C_3\) | The affine model, identified with even permutations by \((a,r):z\mapsto a+\zeta^rz\). |
| \(W=\mathbb F_3^2\), \(I\) | The multiplier-vector space and the augmentation ideal of \(\mathbb F_2[W]\), with explicit translation and linear basis-permutation actions. |
| \(Q\) | The quotient by the intersection of all epimorphism kernels onto \(A_4\), identified with \(I\rtimes W\). |
| \(M,L\) | The module centralizer \(\operatorname{Aut}_W(I)\) and the discrete automorphism image on \(Q\). |
| \(\widehat F_d\) | Free profinite rank \(d\geq0\), with \(\widehat F_0=1\). |

Rows \((r,s)\) act on the right by the abelianized column matrix. The left permutation action uses its inverse, and passage to the span gives the projective action. All three maps are proved in the chapter.
''')
    append('DECISIVE_STEPS.md', r'''## Elementary operations

Peripheral inversion, signed swap and cyclic substitution produce Nielsen’s generators by literal free words. Reduction modulo two proves the exact signed section and the power kernel. Closedness of a finite union of cosets transports the split extension, and density gives every inner automorphism.

Gaschütz lifting and compactness turn a generating tuple into an automorphism of the finite-rank free profinite group. At each prime the elementary image is finitely generated, while Roman’kov’s full automorphism group is not. The closed coset space is therefore infinite, and its perfect countable-base topology gives continuum cardinality. Determinants separate the closure of discrete automorphisms inside the elementary subgroup.

The finite matrix quotient uses carry coordinates to identify the abelian quotient. Its generating-pair commutators have exactly two conjugacy classes, detected by the displayed invariant. Every odd exponent is a sign plus a central fourth power, so the invariant survives every retained basis, signed operation, target conjugation and closure. The two seeds generate the entire normal subgroup as well as the quotient.

Four tetrahedral quotient maps identify the common quotient. The Fourier map and inverse identify its derived module with the augmentation ideal. Complement cocycles give every automorphism. One proof of the elementary image uses Mason’s congruence kernel and the explicit transvection cube, then removes the residual cocycle using the central matrix. A second proof identifies the same image as the stabilizer of the commutator orbit, through the displayed change of coordinates.

Mutually inverse universal maps prove the conjugate-factor kernel and its three paired factors. Reduced words and a finite permutation image establish genuine nontrivial kernel elements. The actual bare-power target is recovered by the mod-two action. Unit residues and determinant witnesses give the exact exponent range, while the product-one equation gives every missing coordinate.

Finally, the finite graph cover yields the exact relation-module sequence. Trace comparison makes its deck action faithful when the prime does not divide the quotient order. Every proposed central profinite element is detected through one of these finite extensions, proving the classical center-free conclusion together with the explicit finite certificate.
''')
    append('GATES.md', f'''## Chapter 7: elementary operations on product-one systems

The chapter was admitted at {at}, with {nformal} complete formal statements and {count} whole-row decisions. `records/GATES_PROFINITE.md` and `records/PROFINITE_AUDIT_RECEIPT.json` bind the individual mathematical, source and context verdicts. The separately dated `records/profinite/GATES_6_8_ADDENDUM.md` gives a descriptive title and approximately 150-word abstract for every own tier-d formal block, together with its exact reader scope, length and placement judgment. The known lifting, coset and congruence lemmas keep their human-source dispositions.

Gate 0 distinguishes Grothendieck’s questions and constructions from Nielsen’s results through Satoh, Gaschütz and Roquette through Lubotzky, Roman’kov’s theorem, Haran–Jarden–Pop’s coset theorem, Mason’s congruence statement, Jones’s operation and common-quotient comparisons, McCullough’s transitivity comparison and Tamagawa’s known center assertion. Each primary-reader receipt retains its observer, date and actual proof scope.

Gates 1–2 identify the continuum indices, exact finite images and universal-map corrections and give their mechanisms in the seven-step chapter opening. Gate 3 separates the frozen preassembly reconstruction, the writer’s exposed full comparison, the root’s later complete assembled review and the disclosed finite replay. Gate 4 retains nonnegative free rank, positive exponent bounds, the arbitrary-group universal construction, actual continuous targets and all finite-target qualifications. Gate 5 compares each exact whole statement and preserves {len(held)} broader holds among the {candidate['candidate_row_count']} selected rows. The {candidate['source_occurrence_count']} occurrences and {history['historical_events']} inherited checking events retain their original records.

Gates 6–8 are answered for the chapter and every own formal result. The two genuinely different tetrahedral proof routes are connected by explicit maps and remain together. No separate new post is proposed. Record completion is explanatory work, with no new proof or reading event and no new mathematical movement beyond the already dated admission.
''')
    gpath = R / 'GATES.md'
    revised, number = re.subn(r'The first six admitted chapters contain \d+ printed formal statements\.',
                             f'The first seven admitted chapters contain {admission["all_formal_statements"]} printed formal statements.',
                             updates[gpath], count=1)
    assert number == 1
    updates[gpath] = revised

    pdf_lines = []
    for stem, info in admission['pdfs'].items():
        assert not info['log_problems'] and not info['overfull_above_2pt']
        assert sha(R / (stem + '.pdf')) == info['pdf_sha256']
        assert sha(R / (stem + '.log')) == info['log_sha256']
        pdf_lines.append('- ' + stem + ': ' + str(admission['page_bounds'][stem]['pages'])
                         + ' physical pages; PDF SHA256 ' + info['pdf_sha256']
                         + '; log SHA256 ' + info['log_sha256'] + '.')
    summary = f'''## Chapter 7 admission, {at}

Chapter 7 is admitted with {nformal} formal statements and {count} complete inventory decisions: {proved} proved, {known} known and cited, and {corrected} false original assertion with counterexample and corrected maps. The exact packet preserves {candidate['source_occurrence_count']} source occurrences and {history['historical_events']} inherited checking events. Its {len(held)} broader selected rows remain undecided for the individual reasons in OPEN_DECISIONS.md.

Cumulative inventory statuses: {json.dumps(admission['whole_inventory_statuses'], ensure_ascii=False)}. The cumulative formal count is {admission['all_formal_statements']}; chapter access tiers are {json.dumps(admission['formal_access_tiers'], ensure_ascii=False)}. Totals are {admission['library_link_rows_total']} library links, {admission['integration_link_rows_total']} integration links, {admission['provenance_rows_total']} provenance rows and {admission['current_events_total']} current check events. All counts come from the actual admission receipt.

The final root audit covers every assembled statement, proof, literal printed context and selected whole-row assertion. It uses the separately recorded preassembly reconstruction without renaming the root’s exposed review as another unexposed proof. The finite replay retains its actual date and exposure. All prior admission and source receipts remain immutable.

Both final editions have their actual page-view or exact prior-pixel-identity bindings and clean build logs:

{chr(10).join(pdf_lines)}

The next manuscript chapter is conformal surgery. Its working mathematical reviews retain their own exposure boundaries and do not supply an admission before the actual chapter, exact source rows, contexts and PDFs have been reviewed.
'''
    append('REPORT.md', summary + r'''

The original bare-product assertion is false at its stated target: every power operation fixes the mod-two abelianization, while the signed subgroup acts as the full quotient. The printed countercheck identifies the image as \(N\), of index \(6\) in \(E\), and prints both corrected surjections. The current already corrected paper row retains its own proved status and earlier credit. The forced-coordinate subscript, the extra commuting transposition and the reviewer’s omitted frozen commutator term each keep their separate documentary and mathematical evidence. The original frozen proof and code were not silently rewritten.

The final setup amendment prints every definition used in the inventory contexts. All formal and proof blocks were unchanged by that amendment. Root’s later two-line display repair changes only layout tokens, with its exact comparison receipt. The bibliography uses the actually inspected open Tamagawa PDF while preserving the DOI. The title and abstract gate addendum supplies no new proof event.
''')
    append('PROGRESS_LEDGER.md', summary)
    append('REFEREE.md', f'''## Chapter 7: complete assembled review and separate reconstruction

Root approved all {nformal} formal assertions, all {count} new complete source-row decisions, and every literal printed context. The earlier separate reviewer reconstructed the main families before reading the prepared proof, with related prior exposure disclosed. Its later proof comparison, source reads and finite controls remain separately bound. Root’s complete assembled read is a targeted post-exposure review and makes no claim of another first reconstruction.

The final review preserved the six broader holds, the original false bare-product target and its corrected later row, and the exact scope of the three known human lemmas. It required the zero-rank context to include the trivial free group, required all contexts to quote actual printed mathematical text, and kept every proof-check date unchanged. The eight added setup blocks and the layout-only display repair were read and bound separately. All source reasons are claim-specific, and every literal library EID is joined to its exact admitted destination.

The 23 own-result exposition entries specify the exact question, mechanism, scope, human inputs and inherited AI contribution. Every new page of both final editions was actually viewed; reuse of old page views is confined to exact rendered-pixel matches. The records claim neither human expert review nor proof-assistant verification.
''')
    append('records/HOW_THE_RUN_WORKED.md', r'''## Chapter 7: roles, independent exposure and literal contexts

The prepared operations packet and its original source checks preceded this assembly. The separate reviewer froze a statement-input reconstruction before prepared-proof access. Its subsequent comparison disclosed and corrected one omitted term in a frozen display, while leaving the original frozen text, the already correct code and their dates untouched. The writer read the prepared proofs and then the whole assembled chapter, so the writer’s claim is a targeted comparison. Root subsequently read all assembled mathematics, all contexts, all selected assertions and all bibliography/source receipts at the explicitly bounded final-review scope.

All source observers stay separate. The independent reviewer personally read twelve original manuscript page images and the ten human source scopes recorded in its receipt. The writer read all twelve page texts and personally viewed three original images. Root’s receipt does not claim a personal full read of every duplicated occurrence or every primary human proof. This compilation imports none of those reads as a new event.

The initial literal-context audit found useful definitions that were absent from the chapter. Eight short setup blocks were printed; every formal and proof block remained byte-identical. The zero-generator case was preserved. The inventory contexts now quote exact printed paragraphs, and the finite matrix definition is extracted from the existing theorem. Actual event dates survived every candidate and page refresh.

The final reader review personally viewed every new contact sheet and enlarged the repaired product-one display. Root separately viewed the CC0 pages. Their prior-view reuse requires exact RGB-pixel equality and is not described as a new view. This record-completion script adds no proof events, performs no new source read and changes no admission table.
''')
    hold_lines = '\n'.join('- ' + entry['row_id'] + ' (' + entry['source_id'] + '): ' + entry['reason']
                           for entry in held)
    append('OPEN_DECISIONS.md', f'''## Elementary operations after Chapter 7

The {count} eligible rows are admitted at their complete source scope. The remaining {len(held)} selected rows retain their original undecided status, their full source statements and their individual reasons:

{hold_lines}

The explicit universal relations prove nontriviality without determining the complete action kernel. The geometric and ambient-normalizer questions retain their own required representation maps. Unfinished source-coordinate branches are not replaced by the proved forced-coordinate formula. These holds are preserved independently of the completed continuum-index and tetrahedral-image results.
''')
    plan = R / 'TOME_PLAN.md'
    old_plan = plan.read_text()
    phrase = 'The active manuscript chapter is profinite cartography.'
    assert old_plan.count(phrase) == 1 and marker not in old_plan
    replacement = (f'Chapter 7 is elementary operations on product-one systems, admitted with {nformal} formal statements '
                   f'and {count} complete row decisions. The active manuscript chapter is conformal surgery.')
    prepare(plan, old_plan.replace(phrase, replacement).rstrip() + '\n\n' + marker
            + f'\n\n## Elementary-operations admission and next chapter, {at}\n\n'
            + f'The {len(held)} held operations rows retain their exact reasons in OPEN_DECISIONS.md. '
            + 'Conformal surgery proceeds from its separately reviewed working packet; its actual assembled chapter, '
            + 'complete source scopes and final PDFs still require their own admission.\n')

    # Preserve authored receipts only. No unchanged human source text or image is copied.
    authored = {
        'GATES_6_8_ADDENDUM.md': W / 'GATES_6_8_ADDENDUM.md',
        'GATES_6_8_ADDENDUM.json': W / 'GATES_6_8_ADDENDUM.json',
        'GATES_6_8_ADDENDUM_RECEIPT.json': W / 'GATES_6_8_ADDENDUM_RECEIPT.json',
        'WRITER_SOURCE_READS.json': writer_source_path,
        'HUMAN_SOURCE_READS.json': source_path,
        'INDEPENDENT_PREASSEMBLY_REVIEW_RECEIPT.json': REVIEW / 'REVIEW_RECEIPT.json',
        'REVIEWER_FROZEN_DISPLAY_CORRECTION.json': REVIEW / 'REVIEWER_FROZEN_DISPLAY_CORRECTION.json',
        'AI_SOURCE_AND_HISTORICAL_CREDITS.json': REVIEW / 'AI_SOURCE_AND_HISTORICAL_CREDITS.json',
        'WRITER_GATES_PROFINITE.md': W / 'WRITER_GATES_PROFINITE.md',
        'PROOFREAD.md': W / 'PROOFREAD.md',
    }
    for name, original in authored.items():
        target = packet / name
        if target.exists():
            assert target.read_bytes() == original.read_bytes(), name
        else:
            prepare(target, original.read_text())

    reading_path = R / 'records/READING_SCOPE.tsv'
    previous_reads = rows(reading_path)
    fields = list(previous_reads[0])
    new_reads = []
    for entry in source['original_images']:
        row = {'cote':'85','scan':str(entry['physical_pdf_page']),
               'page_file':Path(entry['image_path']).name,
               'read_scope':('Chapter 7 separate reviewer original-image and full page-text read. Archive/handwritten page '
                              + str(entry['archive_and_handwritten_page']) + '. Actual reading interval: '
                              + entry['read_after'] + ' to ' + entry['read_completed_by']
                              + '. No exact per-image wall-clock time is invented.'),
               'mathematical_use':entry['scope'],
               'reading_flag':'Actual original-image view and supplied page-text read; observer and source hashes retained from the immutable preassembly source receipt.',
               'source_sha256':entry['image_sha256'],'checked_by':entry['reader']}
        assert set(row) == set(fields) and row not in previous_reads
        new_reads.append(row)
    for entry in writer_source['complete_page_texts']:
        scan = int(re.search(r'scan(\d+)\.tex$', entry['path'])[1])
        row = {'cote':'85','scan':str(scan),'page_file':Path(entry['path']).name,
               'read_scope':entry['scope'] + ' Writer receipt recorded at ' + writer_source['recorded_at']
                            + '; this is not asserted to be an exact per-page reading time. ' + writer_source['exposure'],
               'mathematical_use':next(x['scope'] for x in source['original_images'] if x['physical_pdf_page']==scan),
               'reading_flag':'Full page-text reading by the writer, separately recorded from original-image access.',
               'source_sha256':entry['sha256'],'checked_by':writer_source['reader']}
        assert set(row)==set(fields) and row not in previous_reads
        new_reads.append(row)
    for entry in writer_source['original_images']:
        row = {'cote':'85','scan':str(entry['physical_page']),'page_file':Path(entry['image']).name,
               'read_scope':entry['actual_scope'] + ' Archive page ' + str(entry['archive_page'])
                            + '. Recorded in the writer source receipt at ' + writer_source['recorded_at']
                            + '; no exact per-image wall-clock time is invented.',
               'mathematical_use':next(x['scope'] for x in source['original_images'] if x['physical_pdf_page']==entry['physical_page']),
               'reading_flag':'Writer’s actual original-image view after proof exposure; distinct from the separate reviewer’s earlier view of this same page.',
               'source_sha256':entry['sha256'],'checked_by':writer_source['reader']}
        assert set(row)==set(fields) and row not in previous_reads
        new_reads.append(row)
    prepare(reading_path, tsv(previous_reads+new_reads, fields))
    reading_summary = R / 'records/PROFINITE_READING_SCOPES.json'
    assert not reading_summary.exists()
    prepare(reading_summary, encoded({
        'compiled_at':datetime.now(timezone.utc).isoformat(),'compiled_by':WHO,'admitted_at':at,
        'source_metadata_binding':source_binding,'exact_per_formal_locators':exact,
        'independent_reader_original_receipt_sha256':sha(source_path),
        'writer_original_receipt_sha256':sha(writer_source_path),
        'root_final_review_sha256':sha(audit_path),
        'root_actual_reading_scope':audit['root_reading_scope'],
        'root_exposure_boundary':audit['root_exposure_boundary'],
        'human_primary_readers_and_scopes':source['sources'],
        'page_reading_records_compiled':len(new_reads),
        'scope':'Compilation of actual separately attributed reads and unchanged original dates. No new source read or proof check is claimed; no unchanged human text or image is copied.'}))

    forbidden = {R/name for name in ['TOME.tex','INVENTORY.tsv','PROVENANCE.tsv','CHECK_EVENTS.tsv',
                 'LIBRARY_LINKS.tsv','records/STATEMENT_STATUS.tsv','records/INTEGRATION_LINKS.tsv']}
    assert not forbidden.intersection(updates)
    assert chapter not in updates and ADMISSION not in updates and audit_path not in updates
    assert all('\x0b' not in value and '\x0c' not in value for value in updates.values())
    completion = {
        'at':datetime.now(timezone.utc).isoformat(),'who':WHO,'admitted_at':at,
        'admission_receipt_sha256':admission_hash,'independent_audit_sha256':sha(audit_path),
        'candidate_receipt_sha256':sha(candidate_path),'gate_dossier_sha256':sha(gates),
        'exposition_gate_receipt_sha256':sha(W/'GATES_6_8_ADDENDUM_RECEIPT.json'),
        'chapter_sha256':admission['chapter_sha256'],'rows_changed_by_prior_admission':count,
        'admitted_statuses':statuses,'held_inventory_row_ids':admission['held_inventory_row_ids'],
        'formal_statements':nformal,'reading_rows_appended':len(new_reads),'new_check_events':0,
        'before_sha256':before,
        'after_sha256':{str(path.relative_to(R)):hashlib.sha256(text.encode()).hexdigest()
                        for path,text in updates.items()},
        'scope':'Post-admission explanations and exact existing source scopes only. No manuscript, inventory, status, provenance, event, link, prior admission, proof, source input or PDF is changed.'}
    for path,text in updates.items():
        assert (sha(path) if path.exists() else None) == before[str(path.relative_to(R))]
        path.parent.mkdir(parents=True,exist_ok=True)
        temporary = path.with_name(path.name+'.profinite-prepared')
        assert not temporary.exists()
        temporary.write_text(text)
        temporary.replace(path)
    DONE.write_text(encoded(completion))
    print(encoded(completion))


if __name__ == '__main__':
    main()
