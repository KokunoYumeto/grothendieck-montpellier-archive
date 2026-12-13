"""Prospectively admit exactly eight source-aware checked auxiliary occurrences."""
from pathlib import Path
import csv, datetime, hashlib, json, re

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT / 'records/C2_INTEGRATION'
PROPOSAL = REC / 'OLD_NERVE_AUXILIARY_PROSPECTIVE'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()

def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()

def read_tsv(path):
    with path.open(newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        return reader.fieldnames, list(reader)

def write_tsv(path, fields, rows):
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

paths = {
    'original_E_context': Path('/tmp/series_book_i_c2/recovery/selected_sources/83465f79741e__VOL_III_D_SCHEMES_18_derived_adjoints.tex'),
    'current_paper': Path('/tmp/series_book_i_c2/recovery/selected_sources/d62d89e1cccd__paper.tex'),
}
binding = json.loads((PROPOSAL / 'AUXILIARY_EXACT_BINDINGS_PROPOSED.json').read_text())
proposal = json.loads((PROPOSAL / 'AUXILIARY_UNIT_MANIFEST_PROPOSAL.json').read_text())
candidate_units = [u for u in proposal['units'] if not u['aggregate_fresh_main_check_required']]
candidate_ids = {rid for u in candidate_units for rid in u['ids']}
assert len(candidate_ids) == 8 and len(candidate_units) == 4
all_ids = {row['id'] for row in binding['rows']}
source_lines = {k: p.read_text().splitlines() for k, p in paths.items()}
index_rows = {}
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open() as stream:
    for row in csv.DictReader(stream, delimiter='\t'):
        if row['eid'] in all_ids:
            index_rows[row['eid']] = row
rechecks = []
for row in binding['rows']:
    kind = row['source_kind']
    start, end = row['source_statement_lines']
    statement = '\n'.join(source_lines[kind][start-1:end])
    proof = ''
    if row['source_proof_lines']:
        pstart, end = row['source_proof_lines']
        proof = '\n'.join(source_lines[kind][pstart-1:end])
    block = '\n'.join(source_lines[kind][start-1:end])
    other = 'current_paper' if kind == 'original_E_context' else 'original_E_context'
    other_block = '\n'.join(source_lines[other][start-1:end])
    item = {
        'id': row['id'],
        'whole_source_sha256': sha(paths[kind].read_bytes()),
        'statement_sha256_no_terminal_newline': sha(statement),
        'proof_sha256_no_terminal_newline': sha(proof) if proof else None,
        'full_block_sha256_no_terminal_newline': sha(block),
        'full_block_sha256_with_terminal_newline': sha(block + '\n'),
        'E_current_complete_block_byte_equal': block == other_block,
    }
    assert item['whole_source_sha256'] == row['source_whole_file_sha256']
    assert item['statement_sha256_no_terminal_newline'] == row['source_statement_sha256']
    assert item['proof_sha256_no_terminal_newline'] == row['source_proof_sha256']
    assert item['full_block_sha256_no_terminal_newline'] == row['source_full_block_sha256']
    assert item['E_current_complete_block_byte_equal']
    if row['id'] in index_rows:
        index = index_rows[row['id']]
        item.update({
            'registered_index_text_sha256': sha(index['text']),
            'statement_locator': index['statement_at'],
            'proof_locator': index['proof_at'],
        })
        assert item['registered_index_text_sha256'] == row['registered_raw_text_sha256']
    rechecks.append(item)
dump(REC / 'OLD_NERVE_AUXILIARY_DISTINCT_BINDING_RECHECK.json', {
    'recorded_at': NOW, 'who': WHO,
    'purpose': 'Actual byte and exact registered-index linkage check; not an additional proof execution.',
    'slice_convention': 'Worker hashes join inclusive lines with LF and omit final LF. The first attempted verification retained final LF and therefore failed those hashes; no source content differed.',
    'source_paths_outside_project': {k: str(p) for k, p in paths.items()},
    'raw_source_bodies_copied': False,
    'rows': rechecks,
    'aggregate_admission': False,
})

review_path = REC / 'OLD_NERVE_AUXILIARY_DISTINCT_REVIEW.md'
review_path.write_text(review_path.read_text().replace('sealed at\n2026-12-11T07:45:47.379412', 'finalized at\n2026-12-11T07:45:47.379412'))
root_review = REC / 'OLD_NERVE_AUXILIARY_ROOT_FINAL_SOURCE_REVIEW.md'
assert sha(root_review.read_bytes()) == 'c8794ea7b45bb41103c226cacef29809f3a642200e22e3b02357bd8ea4795f7a'
chapter = ROOT / 'chapters/10_old_nerve_examples.tex'
old_chapter = chapter.read_text()
assert sha(chapter.read_bytes()) == 'cba5abda30bfbcf0241ab2993e000f7bec14a94f144e1e74f853233e9e2881c0'
supplement = (PROPOSAL / 'AUXILIARY_APPEND_CONTRACTION_EN.tex').read_text()
old_convention = r'''Also \(\epsilon s=1\).  These are the augmented contraction
identities in every degree.  Thus the formula works without
normalizing the bar.'''
new_convention = r'''This displayed identity uses the nonaugmented differential:
in degree zero it says
\(\partial h_0=1-s\epsilon\), and in every positive degree it
says \(\partial h+h\partial=1\).
With the augmented differential \(\partial_0=\epsilon\) and
\(h_{-1}=s\), the remaining identities are explicitly
\[
 \partial h_0+h_{-1}\epsilon=1,
 \qquad \epsilon h_{-1}=1.
\]
Thus \(\partial h+h\partial=1\) in every augmented degree,
including degrees zero and minus one.  The formula works without
normalizing the bar.'''
assert supplement.count(old_convention) == 1
supplement = supplement.replace(old_convention, new_convention)
anchor = r'\subsection{The bar at a point with arbitrary coefficients}'
assert old_chapter.count(anchor) == 1
new_chapter = old_chapter.replace(anchor, supplement.rstrip() + '\n\n' + anchor)
assert new_chapter.replace(supplement.rstrip() + '\n\n', '', 1) == old_chapter
chapter.write_text(new_chapter)

statement_pattern = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|example|remark)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', re.S)
statements = {m[2]: m[3].strip() for m in statement_pattern.findall(new_chapter)}
ad_fields, adjudications = read_tsv(REC / 'C2_ADJUDICATIONS.tsv')
human_fields, human = read_tsv(REC / 'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not candidate_ids.intersection(row['row_id'] for row in adjudications)
assert not candidate_ids.intersection(row['row_id'] for row in human)
historical_hashes = {
    str(p.relative_to(ROOT)): sha(p.read_bytes())
    for p in [ROOT/'records/ADJUDICATIONS.tsv', ROOT/'records/HUMAN_ENTRY_CENSUS.tsv',
              ROOT/'records/CURRENT_RUN_CHECK_EVENTS.tsv']
}
credits = (
    'The Stacks Project Authors: adjunction identities, standard adjunction bars, '
    'bounded-above adapted resolutions and triangulated cone criteria at exact tags below. '
    'Earlier original/current proof: GPT-6 Astra (OpenAI), ChatGPT Pro mode. '
    'Complete reconstructed exposition and exact source comparison: /root/fresh_old_nerve. '
    'New targeted source-aware reviews: /root and /root/integrate_tome_a, '
    'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A. '
    'Append-vertex alternative: root proposal corrected through the constant bar by '
    'fresh_old_nerve, distinctly checked by root and integrate_tome_a. '
    'No independent-main or priority claim.'
)
components = {
    'C2NerveAdjunction': {
        'tier': 'a',
        'full_source': 'The Stacks Project Authors, The Stacks Project, Section4.24, Adjoint functors (Tag0036).',
        'locator': 'Definition4.24.1 through Lemma4.24.8; displayed lines18–99.',
        'actual_reader': WHO,
        'actual_scope_read': 'The displayed definitions, statements and proofs, unit/counit formulas, colimit preservation and mates; triangle-identity proof is explicitly omitted by source.',
        'access_boundary': 'Current primary-page reading during this review; no recursively cited proof or later Lemma4.24.9 proof claimed.',
    },
    'C2NerveAdjunctionBar': {
        'tier': 'a',
        'full_source': 'The Stacks Project Authors, The Stacks Project, Section14.34, Standard resolutions (Tag08N8).',
        'locator': 'Situation14.34.1 and Lemmas14.34.2–3, displayed lines19–73.',
        'actual_reader': WHO,
        'actual_scope_read': 'Full displayed standard-bar formulas and proofs of the simplicial identities and split homotopy equivalences.',
        'access_boundary': 'Current primary-page reading; Godement and cotangent references mentioned there were not opened here.',
    },
    'C2NerveAdapted': {
        'tier': 'a',
        'full_source': 'The Stacks Project Authors, The Stacks Project, Lemmas13.15.4 and13.14.15.',
        'locator': 'Tags05T7 and06XN.',
        'actual_reader': WHO + '; separate current source reader /root',
        'actual_scope_read': 'Complete displayed statements and proofs of bounded-above resolutions and the adapted left-derived criterion.',
        'access_boundary': 'Current bounded primary readings; no unbounded extension imported from these results.',
    },
    'C2NerveCones': {
        'tier': 'a',
        'full_source': 'The Stacks Project Authors, The Stacks Project, Proposition13.10.3 and Lemma13.4.9.',
        'locator': 'Tags014S and05QR.',
        'actual_reader': WHO,
        'actual_scope_read': 'Entire displayed statements and proofs: triangulated homotopy category of an additive category and cone-zero isomorphism criterion.',
        'access_boundary': 'Current primary reading; no projectivity assumption added and no recursive source-reading claim.',
    },
}
manifest = []
for unit in candidate_units:
    label = unit['label']
    suffix = label.removeprefix('c2oldnerve-')
    cluster = 'C2 nerve auxiliary: ' + suffix
    if suffix == 'lemma-derived-induced-action' or suffix == 'proposition-derived-psi':
        source_keys = ['C2NerveAdjunction']
    elif suffix == 'proposition-derived-underived':
        source_keys = ['C2NerveAdjunction', 'C2NerveAdjunctionBar']
    else:
        source_keys = ['C2NerveAdjunctionBar', 'C2NerveCones', 'C2NerveAdapted']
    subcomponents = {key: components[key] for key in source_keys}
    statement = statements[label]
    for rid in unit['ids']:
        adjudications.append({
            'row_id': rid, 'cluster': cluster, 'mathematical_status': 'proved',
            'checked_scope': statement,
            'relation_to_input': 'Exact original E/current PAPER source statements and full proofs match; current complete printed scope checked. Original index raw text and source contexts reverified; no title-only binding.',
            'proof_record': str(chapter.relative_to(ROOT)),
            'comparison_record': str(review_path.relative_to(ROOT)),
            'credited_to': credits,
            'human_source_placement': 'Tier(d): explicit checked assembly from named human categorical/homological inputs, not a novelty claim.',
            'remaining_admission_work': 'Exact auxiliary scope passed; aggregate theorem and global manuscript gates remain separate.',
            'who': WHO, 'human_expert_review': 'none recorded', 'formal_certificate': 'none',
            'printed_label': label, 'recorded_at': NOW,
            'event_id': 'C2:NERVE:AUXILIARY:' + rid,
            'proof_sha256': sha(chapter.read_bytes()),
            'comparison_sha256': sha(review_path.read_bytes()),
        })
        human.append({
            'row_id': rid, 'whole_entry_tier': 'd',
            'placement_status': 'C2 exact auxiliary statement and full proof individually checked',
            'checked_scope': statement,
            'human_source_keys': '; '.join(source_keys),
            'human_exact_locations': json.dumps({key: components[key]['locator'] for key in source_keys}, ensure_ascii=False),
            'human_component_tiers': json.dumps(subcomponents, ensure_ascii=False),
            'whole_statement_search': 'The specialized claim is checked as an explicit assembly. The named human sources supply ingredients, not the whole statement. No exhaustive priority search or novelty assertion.',
            'evidence': str(review_path.relative_to(ROOT)) + '; records/C2_INTEGRATION/OLD_NERVE_AUXILIARY_DISTINCT_BINDING_RECHECK.json',
            'original_reader': WHO,
            'root_approval_record': str(root_review.relative_to(ROOT)),
            'printed_label': label,
        })
    manifest.append([label, chapter.name, [cluster], unit['ids']])
write_tsv(REC/'C2_ADJUDICATIONS.tsv', ad_fields, adjudications)
write_tsv(REC/'C2_HUMAN_ENTRY_CENSUS.tsv', human_fields, human)
dump(REC/'UNIT_MANIFEST_NERVE_AUXILIARIES_C2.json', manifest)
extra_path = REC/'C2_EXTRA_HUMAN_SOURCE_KEYS.json'
extra = json.loads(extra_path.read_text())
extra['sources'].update(components)
dump(extra_path, extra)

labels = ';'.join(unit['label'] for unit in candidate_units)
controls = json.loads((REC/'APPEND_PRISM_DISTINCT_CONTROLS.json').read_text())
event_fields = ['statement_id', 'date', 'who', 'type', 'outcome', 'scope', 'evidence', 'independence', 'linked_statement_ids']
events = [
    {
        'statement_id': candidate_units[0]['label'], 'date': NOW, 'who': WHO,
        'type': 'complete exact auxiliary source-aware distinct review',
        'outcome': 'PASS eight exact auxiliary occurrences; aggregate pair held',
        'scope': 'Four complete auxiliary statements/proofs; noncircular induction, all indexing maps, edge-only underived colimit, D-minus adapted support and both contractions.',
        'evidence': str(review_path.relative_to(ROOT)) + '; records/C2_INTEGRATION/OLD_NERVE_AUXILIARY_DISTINCT_BINDING_RECHECK.json',
        'independence': 'Source-aware current review after prior supporting-proof exposure. No independent-main credit.',
        'linked_statement_ids': labels,
    },
    {
        'statement_id': candidate_units[0]['label'], 'date': '2026-12-11T07:45:47.379412+00:00',
        'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root',
        'type': 'complete targeted source-aware auxiliary review',
        'outcome': 'PASS eight exact auxiliary scopes; preliminary gaps and correction disclosed',
        'scope': 'Complete target1226–1554; coinduced split-mono action, every operator, edge colimit, adapted proof and corrected alternative contraction.',
        'evidence': str(root_review.relative_to(ROOT)),
        'independence': 'Root precomparison was explicitly incomplete and the final review followed target-proof reading. No blind-main claim.',
        'linked_statement_ids': labels,
    },
    {
        'statement_id': candidate_units[0]['label'], 'date': binding['recorded_at_utc'],
        'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/fresh_old_nerve',
        'type': 'exact source-aware statement-proof and scope comparison',
        'outcome': 'PASS exact original/current blocks and printed scopes; proposal only at original execution',
        'scope': 'Five source blocks compared; this registration links only the four now-admitted auxiliary units and does not admit the aggregate pair.',
        'evidence': 'records/C2_INTEGRATION/OLD_NERVE_AUXILIARY_PROSPECTIVE/AUXILIARY_SOURCE_AWARE_COMPARISON.md; AUXILIARY_EXACT_BINDINGS_PROPOSED.json',
        'independence': 'Source-aware auxiliary comparison after original chapter exposure; no new independent-main execution.',
        'linked_statement_ids': labels,
    },
    {
        'statement_id': 'c2oldnerve-proposition-derived-contraction', 'date': controls['completed_at_utc'], 'who': WHO,
        'type': 'new exact category-bar finite prism computation',
        'outcome': 'PASS 71018 tested generators; zero corrected-identity failures; omitted constant-bar term rejected',
        'scope': 'n=0,1,2; simplex domains at most2; chain degrees0–3; F(j)=Z and F(j≤k)=2^(k−j); degenerate and identity strings retained.',
        'evidence': 'code/C2_append_prism_controls.py; records/C2_INTEGRATION/APPEND_PRISM_DISTINCT_CONTROLS.json',
        'independence': 'Independently authored finite computation after proof exposure. No universal theorem or independent-main credit.',
        'linked_statement_ids': 'c2oldnerve-proposition-derived-contraction;c2oldnerve-append-contraction',
    },
    {
        'statement_id': 'c2oldnerve-proposition-derived-contraction', 'date': '2026-12-11T07:32:31.388199+00:00',
        'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/fresh_old_nerve',
        'type': 'exact constant-bar negative and correction controls',
        'outcome': 'PASS false identification rejected in degree1 and corrected contraction verified through degree12',
        'scope': 'One-object unnormalized integer bar only; full supplement supplies arbitrary-degree proof.',
        'evidence': 'records/C2_INTEGRATION/OLD_NERVE_AUXILIARY_PROSPECTIVE/CONSTANT_BAR_NEGATIVE_CONTROL.json; constant_bar_negative_control.py',
        'independence': 'Actual source-aware finite controls; not a main proof or formal certificate.',
        'linked_statement_ids': 'c2oldnerve-proposition-derived-contraction;c2oldnerve-append-contraction',
    },
]
write_tsv(REC/'NERVE_AUXILIARIES_C2_CHECK_EVENTS.tsv', event_fields, events)
for name, digest in historical_hashes.items():
    assert sha((ROOT/name).read_bytes()) == digest
dump(REC/'OLD_NERVE_AUXILIARY_DISTINCT_RECEIPT.json', {
    'completed_at_utc': NOW, 'who': WHO,
    'verdict': 'PASS eight exact source-aware auxiliaries and complete corrected append-vertex proof.',
    'newly_admitted_ids': sorted(candidate_ids),
    'newly_admitted_units': 4,
    'aggregate_pair_admitted': False,
    'actual_event_rows_added': 5,
    'original_chapter_sha256': sha(old_chapter),
    'new_chapter_sha256': sha(chapter.read_bytes()),
    'unchanged_original_chapter_bytes_after_removing_full_insert': True,
    'sealed_supplement_sha256': sha((PROPOSAL/'AUXILIARY_APPEND_CONTRACTION_EN.tex').read_bytes()),
    'printed_supplement_sha256': sha(supplement),
    'printed_change': 'Only explicit nonaugmented versus augmented differential convention; full method retained.',
    'review_sha256': sha(review_path.read_bytes()),
    'root_review_sha256': sha(root_review.read_bytes()),
    'exact_binding_recheck_sha256': sha((REC/'OLD_NERVE_AUXILIARY_DISTINCT_BINDING_RECHECK.json').read_bytes()),
    'finite_controls_sha256': sha((REC/'APPEND_PRISM_DISTINCT_CONTROLS.json').read_bytes()),
    'historical_immutable_files_verified': historical_hashes,
    'primary_reading_scopes': components,
    'current_pdf_rebuild_required': True,
    'prior_visual_receipt_remains_valid_only_for_its_exact_203_and_206_page_hash_pair': True,
})
print(json.dumps({'admitted_occurrences': 8, 'admitted_units': 4,
                  'events_added': 5, 'chapter_sha256': sha(chapter.read_bytes()),
                  'recorded_at': NOW}))
