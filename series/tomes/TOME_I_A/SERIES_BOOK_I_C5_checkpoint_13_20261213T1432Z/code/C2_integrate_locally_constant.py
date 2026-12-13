"""Integrate the single authorized known locally-constant sheaf occurrence."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re

R = Path(__file__).resolve().parents[1]
C = R / 'records/C2_INTEGRATION'
P = R.parent / 'records/C2/FRESH_LOCALLY_CONSTANT'
D = C / 'FRESH_LOCALLY_CONSTANT_A_DISTINCT'
SIGN = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode'
WHO = SIGN + '; TOME_I_A; /root/integrate_tome_a'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
RID = 'AG:sheaves-lemma-locally-constant-irreducible'
LABEL = 'known-ag-locally-constant-irreducible'
csv.field_size_limit(10000000)

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def j(p): return json.loads(p.read_text())
def dump(p, value): p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
def read(p):
    with p.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)
def write(p, fields, rows):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)
def diff(old, new, left, right):
    return ''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), fromfile=left, tofile=right))

state = j(C / 'CURRENT_STATE.json')
assert (state['printed_occurrences'], state['printed_units']) == (480, 319)
assert not (C / 'UNIT_MANIFEST_LOCALLY_CONSTANT.json').exists()
assert sha(P / 'ROOT_ADMISSION_AFTER_A_R2.json') == 'a0c0ac0990f4d77d8f82c9884ebb3c6c7c7ac218cf662665d2c5419fa38246ea'
approval = j(P / 'ROOT_ADMISSION_AFTER_A_R2.json')
assert approval['row_id'] == RID and approval['status'] == 'known, cited' and approval['whole_formulation_tier'] == 'd'
gates = {P / 'FINAL/SEAL.json': 'db717250c15dcf9b48d7541455f3703bc1cda849d05c82d62455a02a6e5e9f01', P / 'COMPARISON/SEAL.json': '094637d871e5dc11ad75ba6fa7bc31dafa452732604a9fcaadd9a5756e33645e', D / 'DISTINCT_REVIEW_R1.md': '1c8c6b7f86f214f3ddf52a4e0a243ef8d79d18bd89769bc9f0a4bc2fabc4756a', D / 'DISTINCT_REVIEW_R2.md': 'a1ab5d56ca31d49e23549efdc849e49cb445dbc8b82c72b004c219c15b61468a', P / 'ROOT_COMPARISON_MATHEMATICAL_REVIEW.md': 'fdecea032b577b7236f11396b3289032e2772b1afb842f796b347fa7615c5cec'}
assert all(sha(p) == h for p, h in gates.items())
for x in j(P / 'COMPARISON/SEAL.json')['files']:
    p = P / 'COMPARISON' / x['path']
    assert p.stat().st_size == x['bytes'] and sha(p) == x['sha256']
oldrow = j(P / 'COMPARISON/RELEASED_INPUTS_VERBATIM/ORIGINAL_ROW_481.jsonl')
statement = (P / 'FINAL/STATEMENT.tex').read_text()
assert oldrow['statement'] == statement
assert hashlib.sha256(statement.encode()).hexdigest() == approval['statement_sha256']
source = Path('/tmp/series_book_i_c2/recovery/selected_sources/AG_KNOWN_SOURCE_REVIEW_01/STACKS_INTEGRATION.jsonl')
with source.open('rb') as f:
    for n, raw in enumerate(f, 1):
        if n == 481:
            assert raw == (P / 'COMPARISON/RELEASED_INPUTS_VERBATIM/ORIGINAL_ROW_481.jsonl').read_bytes()
            raw_hash = hashlib.sha256(raw).hexdigest()
            break
assert raw_hash == '401f9744269bf598e5ec29327adc528cc5381b742ca1877d52db26443b9a2211'
_, inv = read(R / 'INVENTORY.tsv')
im = {x['row_id']: x for x in inv}
assert not im[RID]['status'] and im[RID]['printed_label'] == 'not printed'
af, ad = read(C / 'C2_ADJUDICATIONS.tsv')
hf, human = read(C / 'C2_HUMAN_ENTRY_CENSUS.tsv')
assert RID not in {x['row_id'] for x in ad}

sealed = (P / 'COMPARISON/PROPOSED_MAIN_FRAGMENT.tex').read_text()
assert sha(P / 'COMPARISON/PROPOSED_MAIN_FRAGMENT.tex') == approval['fragment_sha256']
short = (P / 'COMPARISON/PROPOSED_MAIN_PROOF.tex').read_text()
assert short.count('(Stacks, Tag 006W)') == 1
short = short.replace('(Stacks, Tag 006W)', r'\cite[Tag 006W]{Stacks}')
fragment = '\\subsection{Constant sheaves on irreducible spaces}\n\n' + '\\begin{proposition}[Constant sections and locally constant sheaves]\n\\label{' + LABEL + '}\n' + statement + '\n\\end{proposition}\n\n\\paragraph{Sources and the set-valued passage.}\n\n' + short
extracted = re.search(r'\\label\{' + re.escape(LABEL) + r'\}\n(.*?)\n\\end\{proposition\}', fragment, re.S)[1]
assert extracted == statement
chapter = 'chapters/02_known_topology.tex'
oldchapter = (R / chapter).read_text()
anchor = r'\subsection{Operators and comparisons for \v{C}ech cohomology}'
assert oldchapter.count(anchor) == 1 and ('\\label{' + LABEL + '}') not in oldchapter
newchapter = oldchapter.replace(anchor, fragment + '\n' + anchor)
oldbib = (R / 'TOME_BIBLIOGRAPHY.tex').read_text()
oldfac = r'II, \S1, no.~30, pp.~223--224.'
newfac = r'II, \S1, no.~30, pp.~223--224; no.~36, Lemmas~1--2, p.~229.'
assert oldbib.count(oldfac) == 1
newbib = oldbib.replace(oldfac, newfac)
oldega = r'Proposition~5.1.6, and 5.3.1.2--5.3.15.'
newega = r'''Proposition~5.1.6, and 5.3.1.2--5.3.15.
Chapter~0, 3.6.1--3.6.2, p.~33, and 3.7.1.'''
assert newbib.count(oldega) == 1
newbib = newbib.replace(oldega, newega)

before = C / 'LOCALLY_CONSTANT_BEFORE'
assert not before.exists(); before.mkdir()
for name in ['C2_ADJUDICATIONS.tsv', 'C2_HUMAN_ENTRY_CENSUS.tsv', 'C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (before / name).write_bytes((C / name).read_bytes())
dump(before / 'AFFECTED_INVENTORY_ROW.json', im[RID])
input_checks_hash = sha(R / 'records/INPUT_CHECKS.tsv')
for rel, old, new in [(chapter, oldchapter, newchapter), ('TOME_BIBLIOGRAPHY.tex', oldbib, newbib)]:
    (before / Path(rel).name).write_text(old)
    (R / rel).write_text(new)
    (C / ('LOCALLY_CONSTANT_' + Path(rel).stem + '.diff')).write_text(diff(old, new, rel + ' before', rel + ' after'))
(C / 'LOCALLY_CONSTANT_PRINTABLE_DERIVATIVE.tex').write_text(fragment)
(C / 'LOCALLY_CONSTANT_PRINTABLE_DERIVATIVE.diff').write_text(diff(sealed, fragment, 'sealed/PROPOSED_MAIN_FRAGMENT.tex', 'printed/LOCALLY_CONSTANT_PRINTABLE_DERIVATIVE.tex'))

scope = r'Two complete original clauses: arbitrary set coefficients on connected nonempty \(X\), and every locally constant sheaf of sets on irreducible \(X\); no finiteness, generic-point, separation or path-connectedness assumption. Empty coefficient sets and the optional empty-space irreducibility convention are handled explicitly.'
evidence = 'records/C2_INTEGRATION/FRESH_LOCALLY_CONSTANT_A_DISTINCT/DISTINCT_REVIEW_R1.md; records/C2_INTEGRATION/FRESH_LOCALLY_CONSTANT_A_DISTINCT/DISTINCT_REVIEW_R2.md; ../records/C2/FRESH_LOCALLY_CONSTANT/ROOT_COMPARISON_MATHEMATICAL_REVIEW.md; ../records/C2/FRESH_LOCALLY_CONSTANT/COMPARISON/COMPARISON_ANALYSIS.md'
extra = j(C / 'C2_EXTRA_HUMAN_SOURCE_KEYS.json')
reader = SIGN + '; TOME_I_A; /root/fresh_locally_constant, /root, /root/integrate_tome_a'
components = {
    'C2LocallyConstantFAC': {'tier': 'a', 'full_source': 'Jean-Pierre Serre, Faisceaux algébriques cohérents, Annals of Mathematics 61 (1955), 197–278', 'locator': 'II, Section1, no.36, Lemmas1–2, p.229', 'actual_reader': reader, 'actual_scope_read': 'Complete abelian-group statements and proof, with the explicit elementary set-valued first-clause transfer retained in the printed text.', 'access_boundary': 'Not a claimed directly read identical set-valued FAC statement. Full set-valued germ-evaluation reconstruction remains in the sealed records.'},
    'C2LocallyConstantEGA': {'tier': 'a', 'full_source': 'Alexander Grothendieck, with Jean Dieudonné, Éléments de géométrie algébrique I, Publications Mathématiques de l’IHÉS4 (1960), 5–228', 'locator': 'Chapter0, 3.6.1–3.6.2, p.33; category context and sets in3.7.1', 'actual_reader': reader, 'actual_scope_read': 'Full category-valued local-constancy theorem and proof, contextual set-valued definitions, original D11_EGAI extraction and corrected French witness.', 'access_boundary': 'Direct exact second-clause coverage. New actual bounded reading, not retrospectively assigned to source audit008; no unrelated chapterI3.6.2 substitution.'},
    'C2LocallyConstantStacks': {'tier': 'a', 'full_source': 'The Stacks Project Authors, The Stacks Project', 'locator': 'Tags004S,006W,007T', 'actual_reader': reader, 'actual_scope_read': 'Connectedness convention, constant sheaf of sets as locally constant functions, and actual stalkwise isomorphism criterion used by the archived full proof.', 'access_boundary': 'Supporting definitions and criterion, not claimed to state the entire target. The inherited Görtz–Wedhorn lead remains in the original and comparison records with its partial-access limitation.'}
}
for key, value in components.items():
    assert key not in extra['sources']; extra['sources'][key] = value
cluster = 'C2 known locally constant sheaves:' + RID
ad.append({k: '' for k in af} | {'row_id': RID, 'cluster': cluster, 'mathematical_status': 'known, cited', 'checked_scope': statement, 'relation_to_input': scope, 'proof_record': chapter, 'comparison_record': evidence, 'credited_to': 'Jean-Pierre Serre (FAC abelian-group formulation); Alexander Grothendieck with Jean Dieudonné (EGA chapter0 direct set-valued second clause); The Stacks Project Authors (definitions and criterion). Explicit elementary set-valued transfer; no novelty claim. Historical Görtz–Wedhorn lead and all actual access limits retained in the sealed records.', 'human_source_placement': 'Tier(d) whole compound, with directly read FAC/EGA/Stacks ingredients(a); precise category qualifications in provenance.', 'remaining_admission_work': 'Complete existing occurrence admitted; new exact-pair build and visual gates pending.', 'who': WHO, 'human_expert_review': 'none recorded', 'formal_certificate': 'none', 'printed_label': LABEL, 'recorded_at': NOW, 'event_id': 'C2:LOCALLY_CONSTANT:' + RID, 'proof_sha256': sha(R / chapter), 'comparison_sha256': sha(D / 'DISTINCT_REVIEW_R2.md')})
human.append({k: '' for k in hf} | {'row_id': RID, 'whole_entry_tier': 'd', 'placement_status': 'Complete unchanged known occurrence, both phased reconstruction and distinct full comparison passed.', 'checked_scope': statement, 'human_source_keys': ';'.join(components), 'human_exact_locations': json.dumps({k: v['locator'] for k, v in components.items()}, ensure_ascii=False), 'human_component_tiers': json.dumps(components, ensure_ascii=False), 'whole_statement_search': 'EGA directly covers the second clause for sets. FAC first-clause source is group-valued; the complete elementary transfer is printed. No uniform exact-form tier(a) for the compound. Inherited Görtz–Wedhorn lead remains qualified, with no full-book access claimed.', 'evidence': evidence, 'original_reader': reader, 'root_approval_record': '../records/C2/FRESH_LOCALLY_CONSTANT/ROOT_ADMISSION_AFTER_A_R2.json', 'printed_label': LABEL})
write(C / 'C2_ADJUDICATIONS.tsv', af, ad)
write(C / 'C2_HUMAN_ENTRY_CENSUS.tsv', hf, human)
dump(C / 'C2_EXTRA_HUMAN_SOURCE_KEYS.json', extra)
dump(C / 'UNIT_MANIFEST_LOCALLY_CONSTANT.json', [[LABEL, Path(chapter).name, [cluster], [RID]]])

event_specs = [
    ('/root/fresh_locally_constant', j(P / 'FINAL/SEAL.json')['sealed_at_utc'], 'independent re-proof', 'Complete statement-only INITIAL followed by authorized primary-source FINAL, with all methods and scope tests preserved before historical release.', '../records/C2/FRESH_LOCALLY_CONSTANT/FINAL/FINAL_ANALYSIS.md; ../records/C2/FRESH_LOCALLY_CONSTANT/INITIAL/ANALYSIS.md'),
    ('/root', j(P / 'ROOT_INITIAL_MATHEMATICAL_REVIEW.receipt.json')['recorded_at_utc'], 'targeted proof check', 'Distinct complete INITIAL mathematical review before primary-source FINAL and historical comparison.', '../records/C2/FRESH_LOCALLY_CONSTANT/ROOT_INITIAL_MATHEMATICAL_REVIEW.md'),
    ('/root', j(P / 'ROOT_FINAL_MATHEMATICAL_REVIEW.receipt.json')['utc'], 'targeted proof check', 'Distinct full FINAL and primary-source scope review before historical release.', '../records/C2/FRESH_LOCALLY_CONSTANT/ROOT_FINAL_MATHEMATICAL_REVIEW.md'),
    ('/root/integrate_tome_a', j(D / 'REVIEW_RECEIPT_R1.json')['actual_sealed_at_utc'], 'targeted proof check', 'Distinct full FINAL/INITIAL and source review, all variants and counterexamples, before historical proof exposure.', 'records/C2_INTEGRATION/FRESH_LOCALLY_CONSTANT_A_DISTINCT/DISTINCT_REVIEW_R1.md'),
    ('/root/fresh_locally_constant', j(P / 'COMPARISON/SEAL.json')['sealed_at_utc'], 'targeted proof check', 'Complete authorized post-FINAL comparison of exact original proof and sole historical transition check; old event identity and blank attribution preserved.', '../records/C2/FRESH_LOCALLY_CONSTANT/COMPARISON/COMPARISON_ANALYSIS.md'),
    ('/root', j(P / 'ROOT_COMPARISON_MATHEMATICAL_REVIEW.receipt.json')['completed_at_utc'], 'targeted proof check', 'Distinct complete new comparison, short known-result fragment, exact original proof and historical check review.', '../records/C2/FRESH_LOCALLY_CONSTANT/ROOT_COMPARISON_MATHEMATICAL_REVIEW.md'),
    ('/root/integrate_tome_a', j(D / 'REVIEW_RECEIPT_R2.json')['finalized_at_utc'], 'targeted proof check', 'Distinct complete comparison and concise fragment review; historical canonical morphism and transition proof valid; exact annexe identities and true diffs verified.', 'records/C2_INTEGRATION/FRESH_LOCALLY_CONSTANT_A_DISTINCT/DISTINCT_REVIEW_R2.md')
]
events = [{'statement_id': LABEL, 'date': date, 'who': SIGN + '; TOME_I_A; ' + actor, 'type': typ, 'outcome': 'PASS complete unchanged known two-clause scope; mixed source access and historical limits retained', 'scope': scope, 'evidence': ev, 'independence': ('Fresh statement-only reconstruction before authorized human-source and historical phases; no novelty claim.' if typ == 'independent re-proof' else 'Distinct targeted proof review; no new statement-only reconstruction claimed.')} for actor, date, typ, scope, ev in event_specs]
write(C / 'LOCALLY_CONSTANT_CHECK_EVENTS.tsv', ['statement_id', 'date', 'who', 'type', 'outcome', 'scope', 'evidence', 'independence'], events)
assert sha(R / 'records/INPUT_CHECKS.tsv') == input_checks_hash
dump(C / 'LOCALLY_CONSTANT_INTEGRATION_RECEIPT.json', {'at_utc': NOW, 'who': WHO, 'before': [480, 319], 'expected_after': [481, 320], 'row_id': RID, 'printed_label': LABEL, 'original_line': 481, 'original_raw_line_sha256': raw_hash, 'statement_sha256': hashlib.sha256(statement.encode()).hexdigest(), 'statement_unchanged': True, 'status': 'known, cited', 'whole_tier': 'd', 'new_inventory_rows': 0, 'new_occurrences': 1, 'new_units': 1, 'new_actual_phase_review_events': len(events), 'all_long_proofs_and_scope_counterexamples_preserved_in_sealed_records': True, 'old_input_check_unchanged_sha256': input_checks_hash, 'old_check_id': 'INPUT:821b13c62ee3ab8811ff', 'historical_blank_fields_not_backfilled': True, 'source_ledger_unchanged': True, 'new_findings': False, 'bibliography_reused': ['C2AGBasic02FAC', 'C2AGBasic02EGAI', 'Stacks'], 'printable_sha256': sha(C / 'LOCALLY_CONSTANT_PRINTABLE_DERIVATIVE.tex'), 'build': 'Pending new exact pair; prior472 visual PASS is not transferred.', 'gates_verified': {str(p.relative_to(R.parent)): h for p, h in gates.items()}})
for name in ['C2_ADJUDICATIONS.tsv', 'C2_HUMAN_ENTRY_CENSUS.tsv', 'C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (C / ('LOCALLY_CONSTANT_' + name + '.diff')).write_text(diff((before / name).read_text(), (C / name).read_text(), name + ' before', name + ' after'))
print(json.dumps({'at_utc': NOW, 'expected_after': [481, 320], 'new_actual_phase_review_events': len(events), 'build': 'pending'}))
