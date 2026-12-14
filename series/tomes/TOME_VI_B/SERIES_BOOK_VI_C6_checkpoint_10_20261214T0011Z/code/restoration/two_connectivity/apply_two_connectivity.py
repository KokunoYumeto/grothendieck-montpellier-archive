#!/usr/bin/env python3
"""Restore the admitted two-connectivity packet in an explicitly selected Tome B tree.

The default is a read-only preflight. Pass --apply to mutate the selected tree.
The staging author did not apply this script to the central manuscript.
Every edit is scoped to the two restored statements and their recorded consequence.
"""
from pathlib import Path
import argparse, ast, csv, hashlib, io, json, re

HERE = Path(__file__).resolve().parent
META = json.loads((HERE / 'PATCH_METADATA.json').read_text())
PACKET = HERE / 'packet'
STAMP = META['reconstructed_utc']
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; free_fibre_cocycle'
L = 'lem:homotopy-category-two-connected'
P = 'prop:ordinary-free-total-two-connected'
C = 'cor:rectangular-free-adjoint-pi-two'
OLD_SCOPE = 'The cokernel in degree three remains uncomputed.'
NEW_SCOPE = ('The displayed cokernel is zero by the subsequently proved '
             'Proposition 4.22; injectivity in degree three remains open.')
SCOPES = {
 L: ('The map from the groupoid completion of a small infinity-category to the '
     'classifying space of its homotopy category is 2-connected. This known '
     'connectivity statement is supplied with an explicit bar-filtration proof.'),
 P: ('For every small ordinary category C and object b, the ordinary free '
     'bifibration total BE_b is 2-connected. The previously reviewed homotopy-fibre '
     'identification makes BC -> B_2 Pi_2(C) 3-connected on the component of b. '
     'Injectivity in degree three, weak contractibility of BE_b, and equivalence '
     'in higher degrees remain unproved.')}
NAMES = {
 L: 'Steinebrunner;Galatius;Randal-Williams;Lurie',
 P: 'Abellán;Clarke;Scherer;Zeilberger;Lurie'}
SOURCES = {
 L: 'Steinebrunner2021Thesis;GalatiusRandalWilliams2018Stability;Lurie2009HigherTopos',
 P: 'Abellan2026FreeBifibrations;ClarkeSchererZeilberger2026;Lurie2009HigherTopos'}
LOCI = {
 L: 'Steinebrunner Lemma 5.1.17 p. 48; Galatius--Randal-Williams Proposition 2.7 and proof p. 10 of arXiv v5; Lurie Theorem 2.2.5.1 and proof',
 P: 'Abellán Theorem 3.2 pp. 10--16 and Proposition 4.5 pp. 17--18; Clarke--Scherer--Zeilberger chosen-lift conventions pp. 3--4 and Theorem 1.17 pp. 19--21; Lurie Proposition 1.2.3.1 and proof'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def tab(data):
    reader = csv.DictReader(io.StringIO(data.decode(), newline=''), delimiter='\t')
    return reader.fieldnames, list(reader)


def tsv(fields, rows):
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=fields, delimiter='\t')
    writer.writeheader(); writer.writerows(rows)
    return out.getvalue().encode()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def replace_once(text, old, new, context):
    if new in text:
        return text
    require(text.count(old) == 1, 'Changed or ambiguous anchor: ' + context)
    return text.replace(old, new, 1)


def append_once(text, block, marker):
    if marker in text:
        require(block.strip() in text, 'Different existing block: ' + marker)
        return text
    return text.rstrip() + '\n\n' + block.strip() + '\n'


def insert_row(rows, row, key, consistent_fields=None):
    matches = [x for x in rows if all(x[k] == row[k] for k in key)]
    require(len(matches) <= 1, 'Duplicate row: ' + repr(key))
    if matches:
        fields = consistent_fields if consistent_fields is not None else list(row)
        require(all(matches[0][k] == row[k] for k in fields), 'Conflicting pre-existing row: ' + repr({k:row[k] for k in key}))
    else:
        rows.append(row)


def original_rows_hash(rows):
    data = [r for r in rows if r['source'] in ('index', 'idea')]
    return sha(json.dumps(data, ensure_ascii=False, sort_keys=True).encode())


def plan(target):
    require(target.is_dir(), 'Target Tome B tree does not exist')
    require(target.name not in ('TOME_VI_A', 'source_a'), 'Wrong tome')
    originals, pending = {}, {}
    def read(rel):
        if rel in pending:
            return pending[rel]
        p = target / rel
        data = p.read_bytes() if p.exists() else None
        originals.setdefault(rel, data)
        return data
    def put(rel, data):
        read(rel)
        pending[rel] = data.encode() if isinstance(data, str) else data
    def load_table(rel):
        return tab(read(rel))
    def save_table(rel, fields, rows):
        put(rel, tsv(fields, rows))

    source = (PACKET / 'free_bifibration_two_connectivity_v2.tex').read_bytes()
    require(sha(source) == META['packet_v2_sha256'], 'Packet v2 does not match its retained hash')
    old_title = r'\section{A third-degree consequence of the coherent free bifibration}'
    new_title = r'\section{Connectivity of the ordinary free total}'
    section = replace_once(source.decode(), old_title, new_title, 'v2 section title')
    require(section.split('\n', 1)[1] == source.decode().split('\n', 1)[1], 'Mathematics changed while renaming title')
    put('chapters/free_bifibration_two_connectivity.tex', section)

    facts = {}
    for kind, title, label, statement in re.findall(
            r'\\begin\{(lemma|proposition)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', section, re.S):
        facts[label] = dict(kind=kind, title=title, statement=statement.strip(), number='4.' + ('21' if label == L else '22'))
    require(set(facts) == {L, P}, 'Unexpected statement labels in v2')

    main = read('TOME.tex').decode()
    anchor = r'\input{chapters/free_adjoint_degree_two}'
    main = replace_once(main, anchor, anchor + '\n' + r'\input{chapters/free_bifibration_two_connectivity}', 'chapter input')
    old = """Clarke--Scherer--Zeilberger's free bifibration gives a second candidate:
we compute its fundamental groupoid and isolate its remaining homology
condition, and give a counterexample to their unrestricted faithful-base-change
assertion in the version studied. A natural cone or cocone on the base
gives an explicit contraction and settles this candidate in that case."""
    new = """Clarke--Scherer--Zeilberger's free bifibration gives a second candidate.
We identify its ordinary total category as the homotopy fibre of the
free-adjoint comparison and prove that the total is two-connected.
The comparison is therefore three-connected on each base component;
injectivity in degree three and the higher homotopy comparison remain open.
We also give a counterexample to their unrestricted faithful-base-change
assertion in the version studied. A natural cone or cocone on the base
gives an explicit contraction and settles this candidate in that case."""
    main = replace_once(main, old, new, 'opening summary')
    old = 'isomorphism of Corollary~\\ref{cor:rectangular-free-adjoint-pi-two}.'
    new = old + r"""
The coherent free construction and the ordinary chosen-lift comparison
prove two-connectivity of the free total in
Proposition~\ref{prop:ordinary-free-total-two-connected},
page~\pageref{prop:ordinary-free-total-two-connected}; this gives
three-connectivity of the free-adjoint map and makes the displayed
cokernel in degree three zero."""
    main = replace_once(main, old, new, 'findings summary')
    require(not any(c in main for c in ('\r', '\x0b', '\x0c')), 'Unexpected control character in main TeX')
    put('TOME.tex', main)

    degree = read('chapters/free_adjoint_degree_two.tex').decode()
    old = """This proves that the rectangular-band comparison is an isomorphism on
homotopy groups through degree two.  Its possible failure to be a weak
equivalence begins in degree three or higher.  The cokernel above has not
been computed; neither the acyclicity of the free total category nor the
existence question for arbitrary strict bifibrations follows from this
calculation."""
    new = r"""This proves that the rectangular-band comparison is an isomorphism on
homotopy groups through degree two.  Proposition~\ref{prop:ordinary-free-total-two-connected}
below improves the comparison to a \(3\)-connected map.  In particular,
the displayed cokernel is zero.  Injectivity in degree three and the
higher homotopy comparison remain open; neither acyclicity of the
ordinary free total nor the existence question for arbitrary strict
bifibrations is settled."""
    degree = replace_once(degree, old, new, 'outdated degree-three cokernel sentence')
    put('chapters/free_adjoint_degree_two.tex', degree)

    bibliography = read('TOME_references.bib').decode()
    require('@book{CountableMayPonto2012,' in bibliography, 'Existing CountableMayPonto2012 entry missing')
    require(not re.search(r'@\w+\{MayPonto2012\s*,', bibliography), 'Unexpected duplicate May--Ponto key')
    extra = (PACKET / 'TWO_CONNECTIVITY_REFERENCES.bib').read_text()
    for match in re.finditer(r'(?m)^@\w+\{([^,]+),', extra):
        key = match.group(1)
        next_match = re.search(r'(?m)^@\w+\{', extra[match.end():])
        end = match.end() + next_match.start() if next_match else len(extra)
        entry = extra[match.start():end].strip()
        if re.search(r'(?m)^@\w+\{' + re.escape(key) + ',', bibliography):
            require(entry in bibliography, 'Conflicting bibliography entry: ' + key)
        else:
            bibliography = bibliography.rstrip() + '\n\n' + entry + '\n'
    put('TOME_references.bib', bibliography)

    inv_fields, inv = load_table('INVENTORY.tsv')
    old_original_hash = original_rows_hash(inv)
    for label, q in facts.items():
        row = {k:'' for k in inv_fields}
        row.update(row_id='B-PRINTED-CH4-' + q['number'].split('.')[1], source='printed statement',
            source_id=label, kind=q['kind'], statement=q['statement'], place='Chapter 4', printed_label=label,
            status='known, cited' if label == L else 'proved',
            checks='Prior full root admission recorded in conversation; distinct review and v2 clarification records retained. Mechanical restoration at ' + STAMP,
            credited_to=NAMES[label] + ', at the exact recorded loci; authored assembly credited separately',
            reason=SCOPES[label], processing_state='Previously admitted mathematics restored in staging; production build and visual check pending',
            source_title=q['title'], printed_components=label)
        insert_row(inv, row, ['source', 'source_id'], ['row_id', 'kind', 'statement', 'printed_label', 'status', 'reason', 'source_title', 'printed_components'])
    cor_rows = [r for r in inv if r['source_id'] == C and r['source'] == 'printed statement']
    require(len(cor_rows) == 1, 'Expected exactly one printed Corollary 4.20 inventory row')
    cor_rows[0]['reason'] = replace_once(cor_rows[0]['reason'], OLD_SCOPE, NEW_SCOPE, 'Corollary 4.20 current inventory scope')
    require(old_original_hash == original_rows_hash(inv), 'An original index/idea row changed')
    save_table('INVENTORY.tsv', inv_fields, inv)

    tier_fields, tiers = load_table('SOURCE_TIERS.tsv')
    for label in (L, P):
        row = dict(printed_label=label, tier='a' if label == L else 'd',
            scope='known homotopy-category connectivity statement' if label == L else 'whole coherent-to-ordinary compound deduction',
            human_inputs_access='a: exact primary passages and displayed proofs read; foundational dependencies qualified in retained records',
            basis='Known statement at Steinebrunner Lemma 5.1.17; explicit bar argument from Galatius--Randal-Williams' if label == L else 'No exact whole human theorem located; no priority claim',
            search_record='records/two_connectivity/TWO_CONNECTIVITY_READING.md; records/two_connectivity/EDITORIAL_GALOIS_TWO_CONNECTIVITY_REVIEW.md; records/two_connectivity/RESTORATION_REVIEW.md')
        require(set(row) == set(tier_fields), 'Unexpected source-tier schema')
        insert_row(tiers, row, ['printed_label'])
    save_table('SOURCE_TIERS.tsv', tier_fields, tiers)

    prov_fields, prov = load_table('PROVENANCE.tsv')
    for label, q in facts.items():
        row = dict(statement=q['kind'].capitalize() + ' ' + q['number'] + ' (' + q['title'] + ') [' + label + ']',
            role='uses', names=NAMES[label], sources=SOURCES[label], locators=LOCI[label],
            new_and_whose=('Known statement; explicit proof assembled by GPT-6 Astra (OpenAI), free_fibre_cocycle. ' if label == L else 'Coherent-to-ordinary comparison, normalization of chosen lifts and connectivity consequence assembled by GPT-6 Astra (OpenAI), free_fibre_cocycle. ') +
                'Distinct targeted review by editorial_galois, followed by full root review of v2 and the recorded primary loci; no human expert review or priority claim. ' + SCOPES[label],
            read='The exact v2 source and historical source/review receipts are retained in records/two_connectivity. The date in checked_at is the mechanical restoration date, not an invented timestamp for the earlier root review. Foundational inputs not all newly reopened.',
            checked_by=WHO + '; mechanical scope and restoration check; prior distinct and root mathematical checks documented separately',
            checked_at=STAMP)
        require(set(row) == set(prov_fields), 'Unexpected provenance schema')
        insert_row(prov, row, ['statement', 'checked_at'])
    save_table('PROVENANCE.tsv', prov_fields, prov)

    event_fields, events = load_table('CHECK_EVENTS.tsv')
    distinct = json.loads((PACKET / 'EDITORIAL_GALOIS_TWO_CONNECTIVITY_RECEIPT.json').read_text())
    for label in (L, P):
        for date, who, kind, outcome in [
          (distinct['at_utc'], distinct['reviewer'], 'distinct targeted proof review (retained historical receipt)',
           'PASS on v1 with universe and strict/homotopy-slice clarifications requested; these were implemented in v2. This is a review after reading the proof, not an independent statement-only reconstruction. No new post-outage reading is implied.'),
          (STAMP, WHO, 'mechanical restoration of previously admitted result',
           'The recovered v2 is copied with only the requested section-title change. Full root admission was subsequently announced in conversation; its exact timestamp and lost integration hash are not reconstructed. ' + SCOPES[label])]:
            row = dict(statement_id=label, date=date, who=who, type=kind, outcome=outcome, original_statement_id='No whole original EID decided')
            insert_row(events, row, ['statement_id', 'date', 'type'])
    row = dict(statement_id=C, date=STAMP, who=WHO, type='editorial consequence cross-reference',
        outcome='The statement and proof of Corollary 4.20 are unchanged. Its former uncomputed cokernel is zero by Proposition 4.22. Earlier check events retain their historical wording; injectivity in degree three remains open.',
        original_statement_id='No whole original EID decided')
    insert_row(events, row, ['statement_id', 'date', 'type'])
    save_table('CHECK_EVENTS.tsv', event_fields, events)

    script = read('code/build_statement_status.py').decode()
    require(script.count('DECISIONS = r"""') == 1, 'Unexpected status decision source')
    start = script.index('DECISIONS = r"""') + len('DECISIONS = r"""')
    end = script.index('"""', start)
    block = script[start:end]
    lines = block.splitlines()
    updated = []
    for line in lines:
        if line.startswith(C + '|'):
            line = replace_once(line, OLD_SCOPE, NEW_SCOPE, 'Corollary 4.20 origin decision scope')
        updated.append(line)
    for label in (L, P):
        line = label + '|' + ('k' if label == L else 'o') + '|' + SCOPES[label]
        present = [x for x in updated if x.startswith(label + '|')]
        require(not present or present == [line], 'Conflicting origin decision: ' + label)
        if not present:
            updated.append(line)
    script = script[:start] + '\n'.join(updated).rstrip() + '\n' + script[end:]
    ast.parse(script)
    put('code/build_statement_status.py', script)

    status_fields, statuses = load_table('STATEMENT_STATUS.tsv')
    for row in statuses:
        if row['printed_label'] == C:
            for field in ('origin_scope', 'statement_faithfulness'):
                row[field] = replace_once(row[field], OLD_SCOPE, NEW_SCOPE, 'Corollary 4.20 current status ' + field)
            marker = 'The zero-cokernel consequence is cross-referenced to Proposition 4.22; historical checks remain in CHECK_EVENTS.tsv.'
            if marker in row['review_records']:
                row['review_records'] = row['review_records'].replace('; ' + marker, '')
    for label, q in facts.items():
        row = dict(printed_label=label, printed_name=q['title'], origin='known' if label == L else 'ours',
            origin_scope=SCOPES[label], statement_faithfulness='Checked at the literal printed scope. ' + SCOPES[label],
            formal_or_ai_check='GPT-6 Astra (OpenAI), editorial_galois: distinct targeted review of v1 at ' + distinct['at_utc'] +
                '; v2 incorporates requested clarifications; full root review and admission announced subsequently, exact timestamp not retained; mechanical restoration at ' + STAMP + '; no formal proof certificate recorded',
            human_expert_review='none recorded',
            review_records='records/two_connectivity/RESTORATION_REVIEW.md; original v1/v2 receipts; distinct review and receipt; CHECK_EVENTS.tsv and PROVENANCE.tsv')
        require(set(row) == set(status_fields), 'Unexpected statement-status schema')
        insert_row(statuses, row, ['printed_label'], ['printed_name', 'origin', 'origin_scope', 'statement_faithfulness', 'human_expert_review'])
    save_table('STATEMENT_STATUS.tsv', status_fields, statuses)

    find_block = '''## Restored two-connectivity addition after checkpoint 08

The admitted v2 packet has been reconstructed from its surviving exact source. The section title is **Connectivity of the ordinary free total**. The expected numbering, determined by insertion immediately after Corollary 4.20, is:

- 4.21 — Passage to the homotopy category (`lem:homotopy-category-two-connected`), a known connectivity statement with an explicit bar argument.
- 4.22 — Two-connectivity of the ordinary free total (`prop:ordinary-free-total-two-connected`), giving a three-connected free-adjoint comparison.

The degree-three cokernel in Corollary 4.20 is zero. Injectivity in degree three and the higher comparison remain open. This is restoration of previously admitted work, not a new original-status decision or new qualifying progress movement. Page numbers and the reconstructed production build remain to be verified. The old PDFs retain their checkpoint 07 content until rebuilt.
'''
    put('NEW_FINDINGS.md', append_once(read('NEW_FINDINGS.md').decode(), find_block, '## Restored two-connectivity addition after checkpoint 08'))
    ledger_block = '''## Mechanical restoration of two-connectivity — ''' + STAMP + '''

The two previously admitted results expected as 4.21 and 4.22 have been reconstructed in a separate staging tree from the exact v2 packet. The only proof-source edit is the requested English section title. The four missing bibliographic entries, source tiers, current statement status and retained review chronology have been restored. The current Corollary 4.20 scope now records the zero cokernel proved by 4.22; its statement and historical proof-review events are preserved.

All original `index` and `idea` inventory rows and RESULTS_REGISTRY.tsv remain unchanged. This mechanical restoration contributes no new mathematical movement and changes neither the formal-review streak nor any unrestricted existence status. The retained checkpoint 07 PDFs are historical inputs, not newly compiled versions of these two additions. Build and visual production checks remain pending.
'''
    put('PROGRESS_LEDGER.md', append_once(read('PROGRESS_LEDGER.md').decode(), ledger_block, '## Mechanical restoration of two-connectivity — ' + STAMP))

    for p in sorted(PACKET.iterdir()):
        if p.is_file():
            put('records/two_connectivity/' + p.name, p.read_bytes())
    put('records/two_connectivity/PATCH_METADATA.json', (HERE / 'PATCH_METADATA.json').read_bytes())

    # Invariants of the final proposed content, before a single target write.
    printed_labels = [r['printed_label'] for r in inv if r['source'] not in ('index', 'idea') and r['printed_label'] != 'not printed' and r['status']]
    require(len(printed_labels) == len(set(printed_labels)), 'Duplicate printed inventory label')
    require(set(printed_labels) == {r['printed_label'] for r in tiers}, 'Source tiers do not match printed statements')
    decision_text = ast.literal_eval(next(n.value for n in ast.parse(script).body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'DECISIONS' for t in n.targets)))
    require(set(printed_labels) == {x.split('|', 1)[0] for x in decision_text.strip().splitlines()}, 'Status decision labels do not match printed inventory')
    require({L, P} <= {r['printed_label'] for r in statuses}, 'New current status absent')
    require(main.count(r'\input{chapters/free_bifibration_two_connectivity}') == 1, 'Duplicate input')
    for key in ('Abellan2026FreeBifibrations', 'GalatiusRandalWilliams2018Stability', 'Steinebrunner2021Thesis', 'Lurie2009HigherTopos'):
        require(len(re.findall(r'(?m)^@\w+\{' + re.escape(key) + ',', bibliography)) == 1, 'Duplicate new bibliography key: ' + key)
    for label, q in facts.items():
        require(next(r for r in inv if r['source_id'] == label)['statement'] == q['statement'], 'Statement inventory differs from retained v2')
    require(read('RESULTS_REGISTRY.tsv') == (target / 'RESULTS_REGISTRY.tsv').read_bytes(), 'Routine registry changed')
    receipt = dict(reconstructed_utc=STAMP, nature='mechanical restoration; no new original adjudication',
        packet_v2_sha256=sha(source), section_sha256=sha(section.encode()), proof_body_byte_identical=True,
        exact_section_edit='Only the first section-title line differs from v2', expected_numbers={L:'4.21', P:'4.22'},
        original_index_and_idea_rows_sha256=old_original_hash, original_index_and_idea_rows_changed=False,
        results_registry_sha256=sha(read('RESULTS_REGISTRY.tsv')), results_registry_changed=False,
        retained_source_records=[p.name for p in sorted(PACKET.iterdir()) if p.is_file()],
        mathematical_review='Prior full root admission announced in conversation; exact old integration timestamp and hash not reconstructed',
        production_review='No new PDF compilation or visual admission asserted by this script',
        unresolved=['Injectivity of the comparison on pi_3', 'Higher-degree equivalence', 'Weak contractibility of the ordinary free total', 'Unrestricted strict-bifibration existence'])
    put('records/two_connectivity/INTEGRATION_RECONSTRUCTION_RECEIPT.json', json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    changes = {rel:data for rel,data in pending.items() if originals[rel] != data}
    return originals, pending, changes, receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', type=Path, required=True)
    parser.add_argument('--apply', action='store_true', help='Write the reviewed plan to this explicitly selected target')
    args = parser.parse_args()
    target = args.target.resolve()
    originals, pending, changes, receipt = plan(target)
    if args.apply:
        # Check every read input again to avoid overwriting concurrent editorial work.
        for rel, before in originals.items():
            p = target / rel
            current = p.read_bytes() if p.exists() else None
            require(current == before, 'Concurrent modification: ' + rel)
        for rel, data in changes.items():
            p = target / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            temp = p.with_name(p.name + '.two_connectivity_tmp')
            temp.write_bytes(data)
            temp.replace(p)
    print(json.dumps(dict(target=str(target), applied=args.apply, changed_files=sorted(changes),
        changed_file_count=len(changes), original_index_or_idea_rows_changed=False,
        results_registry_changed=False, packet_proof_body_byte_identical=True), ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
