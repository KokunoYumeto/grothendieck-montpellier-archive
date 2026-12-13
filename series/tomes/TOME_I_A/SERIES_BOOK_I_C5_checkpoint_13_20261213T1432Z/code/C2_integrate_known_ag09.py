"""Integrate the eight authorized BASIC09 known-source occurrences once."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re

R = Path(__file__).resolve().parents[1]
C = R / 'records/C2_INTEGRATION'
Q = R.parent / 'records/C2/KNOWN_AG_BASIC_09'
D = C / 'KNOWN_AG09_A_DISTINCT'
SIGN = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode'
WHO = SIGN + '; TOME_I_A; /root/integrate_tome_a'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
csv.field_size_limit(10000000)

def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''):
            h.update(b)
    return h.hexdigest()

def j(p): return json.loads(p.read_text())
def dump(p, value): p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
def read(p):
    with p.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)
def write(p, fields, rows):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def diff(old, new, left, right):
    return ''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), fromfile=left, tofile=right))

state = j(C / 'CURRENT_STATE.json')
assert (state['printed_occurrences'], state['printed_units']) == (472, 311)
assert not (C / 'UNIT_MANIFEST_KNOWN_AG09.json').exists()
assert sha(Q / 'AUTHOR_PACKET_SEAL.json') == '8e087547e28aed586e9f7cf1c6a9c34e90a4d52dba38690b18e8b0b0749ab81e'
for x in j(Q / 'AUTHOR_PACKET_SEAL.json')['files']:
    p = Q / x['path']
    assert p.stat().st_size == x['bytes'] and sha(p) == x['sha256']
assert sha(Q / 'ROOT_ADMISSION_AFTER_A_R2.json') == 'a051f8d145c600298abf5bf5af2a04df69d49c50a1f456d68633bb302debcf17'
approval = j(Q / 'ROOT_ADMISSION_AFTER_A_R2.json')
assert approval['exact_original_rows'] == 8 and approval['known_result_status'] == 'known, cited'
assert sha(Q / 'ROOT_DISTINCT_REVIEW.md') == approval['root_review_sha256']
assert sha(D / 'DISTINCT_REVIEW_R2.md') == approval['A_review_sha256'] == 'c1ca771e943917c17a42c966764bf1c76dd4db3368129fc05f9812cd5a4c018f'
ar = j(D / 'REVIEW_RECEIPT_R2.json')
rr = j(Q / 'ROOT_DISTINCT_REVIEW.receipt.json')
assert ar['decision'].startswith('PASS eight') and rr['verdict'].startswith('PASS, exact eight')
rows = j(Q / 'ADMISSION_PROPOSAL.json')['rows']
meta = j(Q / 'ORIGINAL_METADATA.json')['rows']
ids = {x['row_id'] for x in rows}
assert len(rows) == 8 and ids == {x['id'] for x in ar['original_bindings']}
source = Path('/tmp/series_book_i_c2/recovery/selected_sources/AG_KNOWN_SOURCE_REVIEW_01/STACKS_INTEGRATION.jsonl')
assert sha(source) == '855e0ecf54c8f6d4793f16a4085c8a1b66794f94d0258ccdaf0a57ca5e60c6b6'
wanted = {x['original_line_number']: x for x in meta}
found = {}
with source.open('rb') as f:
    for n, raw in enumerate(f, 1):
        if n not in wanted:
            continue
        old = json.loads(raw)
        m = wanted[n]
        assert all(old[k] == m[k] for k in ['id', 'title', 'statement', 'literature', 'source', 'uses', 'origin'])
        assert hashlib.sha256(raw.rstrip(b'\r\n')).hexdigest() == m['original_line_sha256']
        assert hashlib.sha256(old['statement'].encode()).hexdigest() == m['original_statement_sha256']
        found['AG:' + old['id']] = {'source_line': n, 'raw_line_with_terminator_sha256': hashlib.sha256(raw).hexdigest(), 'raw_line_without_terminator_sha256': m['original_line_sha256'], 'original_statement_sha256': m['original_statement_sha256']}
assert set(found) == ids
_, inv = read(R / 'INVENTORY.tsv')
im = {x['row_id']: x for x in inv}
assert all(not im[r]['status'] and im[r]['printed_label'] == 'not printed' for r in ids)
af, ad = read(C / 'C2_ADJUDICATIONS.tsv')
hf, human = read(C / 'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not ids & {x['row_id'] for x in ad}

sealed = (Q / 'PRINTABLE_FRAGMENT.tex').read_text()
fragment = '\n'.join(s for s in sealed.splitlines() if not s.lstrip().startswith('%')) + '\n'
for old, new in [('c2agbasic09:GAGA', 'C2AGBasic02GAGA'), ('c2agbasic09:SGA1', 'C2AGBasic02SGA1XII'), ('c2agbasic09:Stacks', 'Stacks')]:
    fragment = fragment.replace(old, new)
needle = r'\(L_{ji}\).  Then'
assert fragment.count(needle) == 1
fragment = fragment.replace(needle, r'\(L_{ji}\). \cite[Tag 054C]{Stacks} Then')
pattern = re.compile(r'\\begin\{(lemma|proposition)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', re.S)
blocks = {m[3]: m[4].strip() for m in pattern.finditer(fragment)}
assert set(blocks) == {x['fragment_label'] for x in rows}
assert fragment.count('\\begin{proof}') == 3 and fragment.count('\\end{proof}') == 3
chapter = 'chapters/03_known_analytic_geometry.tex'
oldchapter = (R / chapter).read_text()
anchor = r'\subsection{Analytification of modules}'
assert oldchapter.count(anchor) == 1
newchapter = oldchapter.replace(anchor, '\\subsection{Dimensions, images and algebraicity}\n\n' + fragment + '\n' + anchor)
assert all(newchapter.count('\\label{' + x['fragment_label'] + '}') == 1 for x in rows)

oldbib = (R / 'TOME_BIBLIOGRAPHY.tex').read_text()
oldgaga = r'\S2, nos.~5--6, pp.~7--11;'
newgaga = r'\S2, nos.~5--8, pp.~7--15;'
assert oldbib.count(oldgaga) == 1
newbib = oldbib.replace(oldgaga, newgaga)
oldsga = r'A.~Grothendieck, 1.1--1.3, pp.~312--315 of the original pagination.'
newsga = r'''A.~Grothendieck, 1.1--1.3, pp.~312--315; 2.2--2.3,
pp.~317--318; 3.1--3.2, pp.~320--325 of the original pagination.'''
assert newbib.count(oldsga) == 1
newbib = newbib.replace(oldsga, newsga)

topology = 'chapters/02_known_topology.tex'
oldtopology = (R / topology).read_text()
at = oldtopology.index(r'\subsection{Small indexing and image cochains}')
prefix, old08 = oldtopology[:at], oldtopology[at:]
new08 = old08.replace('.\\cite', '. \\cite').replace('}\\cite', '} \\cite')
assert old08 != new08
assert new08.replace('. \\cite', '.\\cite').replace('} \\cite', '}\\cite') == old08
newtopology = prefix + new08

before = C / 'KNOWN_AG09_BEFORE'
assert not before.exists()
before.mkdir()
for name in ['C2_ADJUDICATIONS.tsv', 'C2_HUMAN_ENTRY_CENSUS.tsv', 'C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (before / name).write_bytes((C / name).read_bytes())
dump(before / 'AFFECTED_INVENTORY_ROWS.json', {rid: im[rid] for rid in sorted(ids)})
for rel, old, new in [(chapter, oldchapter, newchapter), ('TOME_BIBLIOGRAPHY.tex', oldbib, newbib), (topology, oldtopology, newtopology)]:
    (before / Path(rel).name).write_text(old)
    (R / rel).write_text(new)
    (C / ('KNOWN_AG09_' + Path(rel).stem + '.diff')).write_text(diff(old, new, rel + ' before', rel + ' after'))
(C / 'KNOWN_AG09_PRINTABLE_DERIVATIVE.tex').write_text(fragment)
(C / 'KNOWN_AG09_PRINTABLE_DERIVATIVE.diff').write_text(diff(sealed, fragment, 'sealed/PRINTABLE_FRAGMENT.tex', 'printed/KNOWN_AG09_PRINTABLE_DERIVATIVE.tex'))
dump(C / 'KNOWN_AG08_CITATION_SPACING_REPAIR.json', {'at_utc': NOW, 'who': WHO, 'source': topology, 'before_sha256': hashlib.sha256(oldtopology.encode()).hexdigest(), 'after_sha256': sha(R / topology), 'change': 'Added a normal TeX space before citations in the existing BASIC08 section.', 'mathematical_change': False, 'new_admission': False, 'new_mathematical_event': False, 'prior_472_visual_receipt_unchanged': True, 'diff': 'records/C2_INTEGRATION/KNOWN_AG09_02_known_topology.diff'})

extra = j(C / 'C2_EXTRA_HUMAN_SOURCE_KEYS.json')
with (Q / 'CLAUSE_MATRIX.tsv').open() as f:
    clauses = list(csv.DictReader(f, delimiter='\t'))
assert len(clauses) == 48
manifest, mappings = [], []
evidence = '../records/C2/KNOWN_AG_BASIC_09/INDIVIDUAL_SCOPE_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_09/ROOT_DISTINCT_REVIEW.md; records/C2_INTEGRATION/KNOWN_AG09_A_DISTINCT/DISTINCT_REVIEW_R2.md'
conventions = r'Classical varieties are reduced separated finite-type complex schemes, with points \(X(\mathbb C)\); explicitly broader scheme clauses retain their stated hypotheses.'
for x in rows:
    rid, label, tier = x['row_id'], x['fragment_label'], x['whole_formulation_access_tier']
    statement = blocks[label]
    loc = '; '.join(s['human_source'] + ': ' + s['exact_locator'] for s in x['sources'])
    if label == 'c2agbasic09:dense-image':
        loc += '; Stacks Lemma 28.2.1, Tag 054C, separately read by A and root'
    names = '; '.join(dict.fromkeys(s['author'] + ', ' + s['human_source'] for s in x['sources']))
    key = 'C2KnownAG09_' + rid.split(':', 1)[1].replace('-', '_')
    assert key not in extra['sources']
    scope_clauses = [z['preserved_clause'].replace('\\\\', '\\') for z in clauses if z['original_row_id'] == rid]
    scope = conventions + ' ' + '; '.join(scope_clauses)
    component = {'tier': 'a', 'full_source': names, 'locator': loc, 'actual_reader': SIGN + '; TOME_I_A; /root/fresh_substack_04tu, /root, /root/integrate_tome_a', 'actual_scope_read': scope, 'access_boundary': 'Exact bounded primary readings in the dated author and two distinct reviews. Whole formulation tier is retained separately; three compound scopes keep their full short assemblies. No whole-source reading, historical proof reading or blind reconstruction claimed for this batch.'}
    extra['sources'][key] = component
    cluster = 'C2 known AG09:' + rid
    credit = names + '. Known human results and explicit cited assemblies; no novelty claim.'
    if label == 'c2agbasic09:reflect-isomorphisms':
        credit += ' P. Samuel is credited through Serre for the local algebra proof in GAGA Proposition 9.'
    ad.append({k: '' for k in af} | {'row_id': rid, 'cluster': cluster, 'mathematical_status': 'known, cited', 'checked_scope': statement, 'relation_to_input': scope, 'proof_record': chapter, 'comparison_record': evidence, 'credited_to': credit, 'human_source_placement': 'Tier(' + tier + ') whole formulation; directly read human ingredients tier(a): ' + loc, 'remaining_admission_work': 'Complete scope admitted; new exact-pair build and visual gates pending.', 'who': WHO, 'human_expert_review': 'none recorded', 'formal_certificate': 'none', 'printed_label': label, 'recorded_at': NOW, 'event_id': 'C2:KNOWN_AG09:' + rid, 'proof_sha256': sha(R / chapter), 'comparison_sha256': sha(D / 'DISTINCT_REVIEW_R2.md')})
    human.append({k: '' for k in hf} | {'row_id': rid, 'whole_entry_tier': tier, 'placement_status': 'Complete exact known formulation; author and two distinct source-aware reviews passed.', 'checked_scope': statement, 'human_source_keys': key, 'human_exact_locations': json.dumps({key: loc}, ensure_ascii=False), 'human_component_tiers': json.dumps({key: component}, ensure_ascii=False), 'whole_statement_search': x['tier_reason'] + ' The complete bounded search limits and all clauses are recorded in the author packet and two distinct reviews.', 'evidence': evidence, 'original_reader': component['actual_reader'], 'root_approval_record': '../records/C2/KNOWN_AG_BASIC_09/ROOT_ADMISSION_AFTER_A_R2.json', 'printed_label': label})
    manifest.append([label, Path(chapter).name, [cluster], [rid]])
    mappings.append({'row_id': rid, 'printed_label': label, 'statement': statement, 'original_binding': found[rid], 'whole_tier': tier, 'clauses': scope_clauses, 'new_inventory_row': False})
write(C / 'C2_ADJUDICATIONS.tsv', af, ad)
write(C / 'C2_HUMAN_ENTRY_CENSUS.tsv', hf, human)
dump(C / 'C2_EXTRA_HUMAN_SOURCE_KEYS.json', extra)
dump(C / 'UNIT_MANIFEST_KNOWN_AG09.json', manifest)
labels = [x['fragment_label'] for x in rows]
events = []
for actor, date, ev, scope in [
    ('/root/fresh_substack_04tu', j(Q / 'AUTHOR_PACKET_SEAL.json')['sealed_at_utc'], '../records/C2/KNOWN_AG_BASIC_09/INDIVIDUAL_SCOPE_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_09/AUTHOR_PACKET_SEAL.json', 'Author complete source-aware comparison of eight exact original descriptive records and 48 clauses, with three full short assemblies.'),
    ('/root', rr['completed_at_utc'], '../records/C2/KNOWN_AG_BASIC_09/ROOT_DISTINCT_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_09/ROOT_DISTINCT_REVIEW.receipt.json', 'Distinct complete comparison of all eight scopes, full relevant primary passages and the three short assemblies.'),
    ('/root/integrate_tome_a', ar['finalized_at_utc'], 'records/C2_INTEGRATION/KNOWN_AG09_A_DISTINCT/DISTINCT_REVIEW_R2.md; records/C2_INTEGRATION/KNOWN_AG09_A_DISTINCT/SOURCE_READS_R2.json', 'Distinct full source-aware review of eight scopes and all48 clauses, exact bounded GAGA/FAC/SGA1 French text, official Stacks statements/proofs and additional Tag054C.')]:
    events.append({'statement_id': labels[0], 'date': date, 'who': SIGN + '; TOME_I_A; ' + actor, 'type': 'used and rechecked in this run', 'outcome': 'PASS eight complete known scopes; five whole tiers(a), three(d), all three assemblies retained', 'scope': scope + ' One actual batch review with eight linked scopes; no independent re-proof or novelty claim.', 'evidence': ev, 'independence': 'Source-aware Condition3 comparison only.', 'linked_statement_ids': ';'.join(labels)})
write(C / 'KNOWN_AG09_CHECK_EVENTS.tsv', ['statement_id', 'date', 'who', 'type', 'outcome', 'scope', 'evidence', 'independence', 'linked_statement_ids'], events)
dump(C / 'KNOWN_AG09_INTEGRATION_RECEIPT.json', {'at_utc': NOW, 'who': WHO, 'before': [472, 311], 'expected_after': [480, 319], 'new_original_rows': 0, 'new_printed_occurrences': 8, 'new_units': 8, 'actual_batch_review_events': 3, 'tiers': {'a': 5, 'd': 3}, 'clauses': 48, 'complete_short_assemblies': 3, 'bindings': mappings, 'authorization': '../records/C2/KNOWN_AG_BASIC_09/ROOT_ADMISSION_AFTER_A_R2.json', 'no_new_findings': True, 'sealed_inputs_unchanged': True, 'bibliography_reused': ['C2AGBasic02GAGA', 'C2AGBasic02SGA1XII', 'Stacks'], 'bibliography_added': [], 'documentary_changes_without_movement': ['Added the separately read exact Tag054C citation.', 'Extended scientific bibliography locators to the newly used GAGA and SGA1 passages.', 'Added missing spaces before BASIC08 citations.'], 'printable_sha256': sha(C / 'KNOWN_AG09_PRINTABLE_DERIVATIVE.tex'), 'build_status': 'Pending new exact pair; prior472 visual PASS remains bound only to its old hashes.'})
for name in ['C2_ADJUDICATIONS.tsv', 'C2_HUMAN_ENTRY_CENSUS.tsv', 'C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (C / ('KNOWN_AG09_' + name + '.diff')).write_text(diff((before / name).read_text(), (C / name).read_text(), name + ' before', name + ' after'))
print(json.dumps({'at_utc': NOW, 'expected_after': [480, 319], 'new_actual_batch_review_events': 3, 'build': 'pending'}))
