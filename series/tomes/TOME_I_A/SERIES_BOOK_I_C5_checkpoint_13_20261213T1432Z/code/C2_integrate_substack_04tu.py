"""Insert the qualified 04TU account after its distinct mathematical review."""
from pathlib import Path
import csv
import datetime
import difflib
import hashlib
import json
import re
import shutil

R = Path(__file__).resolve().parents[1]
C = R / 'records/C2_INTEGRATION'
P = C / 'FRESH_SUBSTACK_04TU'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
SIGN = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode'
WHO = SIGN + '; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
RID = 'E:stacks:tag-04TU'
LABEL = 'example-substack-total-two-bases'
CHAPTER = 'chapters/06_natural_bundles.tex'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()


def read(path):
    with path.open() as f:
        reader = csv.DictReader(f, delimiter='\t')
        return reader.fieldnames, list(reader)


def write(path, fields, rows):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


state = json.loads((C / 'CURRENT_STATE.json').read_text())
assert (state['printed_occurrences'], state['printed_units']) == (415, 259)
assert not (C / 'UNIT_MANIFEST_SUBSTACK_04TU.json').exists()
seal = json.loads((P / 'DERIVATIVE.seal.json').read_text())
for name, spec in seal['documents'].items():
    assert (P / name).stat().st_size == spec['bytes'] and sha(P / name) == spec['sha256'], name
assert sha(P / 'FINAL.md') == '4439aec64f0a5f8e06bee6f1f49ae51aea5cf1cfde1323def28b136079aca53a'
assert sha(P / 'INITIAL.md') == 'e7836139ca99e459a71264648f4a0eba8bfb0aad223ed3b9f41791a302484e5e'
actual_diff = ''.join(difflib.unified_diff((P / 'INITIAL.md').read_text().splitlines(True),
                                        (P / 'FINAL.md').read_text().splitlines(True),
                                        fromfile='INITIAL.md', tofile='FINAL.md'))
# Preserve the sealed literal diff; verify its changed content separately from
# any harmless choice of file-name headers used by its original writer.
sealed_diff = (P / 'INITIAL_to_FINAL.diff').read_text()
assert actual_diff.splitlines()[2:] == sealed_diff.splitlines()[2:]
index_path = Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv')
with index_path.open() as f:
    raw = next(x for x in csv.DictReader(f, delimiter='\t') if x['eid'] == RID)
assert hashlib.sha256(raw['text'].encode()).hexdigest() == 'b04155af7b5341d63e24b65ce262f56f6a5e078fad008bcff31614477b02f871'
assert len(raw['text'].encode()) == 748
_, inventory = read(R / 'INVENTORY.tsv')
assert not next(x for x in inventory if x['row_id'] == RID)['status']
af, ad = read(C / 'C2_ADJUDICATIONS.tsv')
hf, human = read(C / 'C2_HUMAN_ENTRY_CENSUS.tsv')
assert RID not in {x['row_id'] for x in ad}

review = C / 'SUBSTACK_04TU_A_DISTINCT_REVIEW.md'
review.write_text(f'''# Distinct review of the qualified full-substack account

Author: {WHO}.
Finalized: {NOW}.

## Exact reading and preservation

I read the complete 28,078-byte sealed FINAL and complete 16,597-byte derivative, COMPARISON_AND_ADMISSION, all forty entries of PRESERVATION_MAP, SOURCE_ACCESS.md, the derivative seal and exact original binding, both root mathematical reviews, and both the original derivative erratum and its dated location-correction addendum. I verified every derivative payload and both INITIAL/FINAL hashes. The literal INITIAL-to-FINAL changed content is verified against a fresh unified diff; I do not claim a new complete reading of INITIAL. The exact 748-byte indexed statement was reopened and its full payload hash matched. No original statement, sealed proof or earlier reading record is changed.

The independent author sealed INITIAL before human-source consultation and FINAL before the recorded target access at 10:29:44.878568 UTC. Automatically displayed secondary snippets after INITIAL are disclosed and were not used; therefore I do not describe the visible source phase as exclusively primary-source exposure. This review is source-aware and distinct, with no fresh statement-blind credit for me.

## Mathematical judgment

PASS with the total/fibre qualification stated explicitly. The unqualified total-category reading fails; the usual fibrewise full-substack criterion remains known human material. I do not call the intended fibrewise assertion false or silently change the original occurrence into a different theorem.

In the two-object groupoid the identity functor has terminal fibres and descent categories. Every total object is isomorphic to the selected one, so both literal object conditions hold, while the missing source fibre prevents lifting the arrow from the other base object. In the one-object groupoid, the free two-element action gives a discrete fibration; isomorphism-cover descent is precisely the sheaf condition. The selected object's full subcategory has trivial stabilizer and cannot lift the nonidentity base automorphism. This second example has an object over every base object and therefore tests verticality rather than merely object coverage.

The positive proof in FINAL constructs a genuine lift over the specified base arrow by composing with a vertical isomorphism. Fullness supplies both that composite and its universal factors. Comparing any internally cartesian arrow with the chosen ambient-cartesian lift proves that the two cartesian structures agree; this preservation is not assumed without proof. Fullness identifies all morphism presheaves, so the argument applies to stacks in categories. Ambient effective descent and vertical local membership give a selected global object and compatible arrows. The sieve version requires no extra arbitrary fibre products. These complete known-result derivations remain in the record under Condition 3; the exact fibrewise criterion is printed with its citation.

For the total repletion, compose a cartesian pullback with a total isomorphism to a selected object. The literal pullback hypothesis then gives closure of the repletion; literal locality gives its descent closure. The resulting ordinary equivalence of total categories does not give a vertical quasi-inverse. Both mixed repairs are correct: fibrewise pullbacks create the fibration needed to turn total membership into vertical membership; alternatively fibrewise locality does so by the singleton cover given by the base isomorphism. The site convention explicitly includes those covers.

For the converse, a cartesian inclusion suffices. It is automatic for groupoid-valued stacks because every arrow factors through a cartesian lift with invertible vertical factor. In categories, the fibre-poset 0<1 example shows why that condition cannot be discarded: the selected arrow from 0 is cartesian only internally, while the ambient lift starts at 1. The three separate failures without pullback closure, fullness or locality are correctly specified. Nonrepleteness alone is harmless, and the empty-cover argument uses ambient empty descent plus the vacuous local condition. If no empty covers exist, the everywhere-empty fibration has empty descent categories on every nonempty covering, as stated.

## Actual primary-source consultation in this distinct review

I directly opened and read the complete mathematical text displayed on eight official pages: 04TU (including its omitted-proof hints), 026F (three stack axioms), 02XM (the specified-arrow lifting requirement), 00VH (all three site axioms), 02XH (exact fibres and lifts), 02XK (strong cartesianness), 02XL (three closure properties and the displayed proof), and 042G (equivalence over the base and its displayed proof). These confirm the precise definitions and citations used in the account. The source's explicitly omitted final verifications are not claimed as newly present in the published text. No Vistoli PDF was newly opened by me; the fresh author's bounded consultation remains separately attributed.

Web retrieval references, in request order: turn255924021view0, turn255924021view1, turn255924021view2, turn255924021view3, turn379751179view0, turn379751179view1, turn379751179view2, turn379751179view3. URLs are the official https://stacks.math.columbia.edu/tag/ followed by the listed tag. The actual consultation preceded this finalization; per-request timestamps were not separately captured and are not reconstructed. Source bodies are not copied into the deliverable.

## Exact placement and editorial changes

One existing occurrence, E:stacks:tag-04TU, is resolved as false as stated under the explicitly recorded total-category semantics, with both complete counterexamples and the cited corrected fibrewise statement. Its primary printed label is example-substack-total-two-bases; all supporting labels remain a single account and do not create invented inventory rows. The known criterion is c2knowngeom:full-substack. No priority, human expert review or formal proof certificate is claimed.

The new book derivative removes only operational phrases concerning registered rows, research-record preservation, admission and source-reading mechanics. All full proof environments are byte-identical to the sealed derivative, and all mathematical qualifications and citations remain. The substantive phrase 'registered hypotheses' becomes 'these hypotheses'; the final registry conclusion is replaced by the mathematical distinction between the repletion and the selected subcategory. The sealed derivative, original grammatical defect and corrected erratum-location history stay unchanged. The exact editorial diff and proof-block comparison are retained. Exact final book compilation and all-page visual gates remain pending at this admission.
''')
review.chmod(0o444)

original = (P / 'SUBSTACK_04TU_FRAGMENT.tex').read_text()
printed = original
printed = printed.replace('% Proposed insertion only. Original binding: E:stacks:tag-04TU.\n', '')
printed = printed.replace('% Known statements use Condition 3 citation treatment. No novelty is claimed.\n', '')
old = '''with the meanings of lifts and fibres made explicit. The source supplies
hints rather than a full proof. Fullness supplies morphism descent,
not just isomorphism descent. The independent detailed lifting,
morphism-descent, object-descent, and covering-sieve proofs are retained
in the research record rather than reproduced here as proofs of known
material. The formulations are independent of a choice of pullbacks,'''
new = '''with the meanings of lifts and fibres made explicit. Fullness supplies
morphism descent, not just isomorphism descent. The formulations are
independent of a choice of pullbacks,'''
assert printed.count(old) == 1
printed = printed.replace(old, new)
printed = printed.replace(r'\paragraph{The literal registered hypotheses.}', r'\paragraph{Unqualified isomorphisms.}')
printed = printed.replace('In the supplied statement, condition~(1)', 'In the unqualified formulation, condition~(1)')
printed = printed.replace('Assume all three registered hypotheses with total-category', 'Assume these three hypotheses with total-category')
printed = printed.replace('This gives the repletion viewpoint on the known criterion; its complete\nindependent proof remains in the research record. The total repletion',
                          'This gives the repletion viewpoint on the fibrewise criterion. The total repletion')
old_tail = '''The scope of the registered row is therefore explicit: the literal
total-isomorphism assertion is refuted; the intended fibrewise
criterion is admitted as known material with its citation. The
counterexamples and deductions do not create additional registered
input rows, and no claim of mathematical novelty is made.
'''
new_tail = '''The hypotheses with total isomorphisms ensure that the total repletion
is a stack. Either fibrewise control ensures that the selected full
subcategory itself is a stack.
'''
assert printed.count(old_tail) == 1
printed = printed.replace(old_tail, new_tail)
proof_pattern = r'\\begin\{proof\}(.*?)\\end\{proof\}'
assert re.findall(proof_pattern, original, re.S) == re.findall(proof_pattern, printed, re.S)
assert re.findall(r'\\label\{([^}]+)\}', original) == re.findall(r'\\label\{([^}]+)\}', printed)
assert not any(s in printed for s in ['research record', 'registered row', 'registered hypotheses', 'input rows', 'source supplies'])
(C / 'SUBSTACK_04TU_PRINTED_DERIVATIVE.tex').write_text(printed)
(C / 'SUBSTACK_04TU_EDITORIAL.diff').write_text(''.join(difflib.unified_diff(original.splitlines(True), printed.splitlines(True), fromfile='sealed fragment', tofile='book derivative')))
chapter = R / CHAPTER
before = chapter.read_text()
anchor = r'\subsection{Actions and torsor conventions}'
assert before.count(anchor) == 1 and r'\label{' + LABEL + '}' not in before
(C / 'SUBSTACK_04TU_CHAPTER_BEFORE.tex').write_text(before)
chapter.write_text(before.replace(anchor, printed + '\n' + anchor))
(C / 'SUBSTACK_04TU_CHAPTER_INSERTION.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True), chapter.read_text().splitlines(True), fromfile=CHAPTER+' before', tofile=CHAPTER+' after')))
statement = re.search(r'\\begin\{example\}\[A missing base object\]\s*\\label\{'+re.escape(LABEL)+r'\}(.*?)\\end\{example\}', printed, re.S)[1].strip()
key = 'C2Substack04TUQualified'
scope = 'Literal total-category isomorphism assertion false; usual fibrewise criterion known and cited. Two distinct counterexamples, total repletion, both mixed repairs, groupoid converse and category-valued failure, separate hypothesis failures and empty-cover qualifications retained.'
component = {'tier': 'a', 'full_source': 'The Stacks Project Authors, The Stacks Project.',
             'locator': 'Lemma 8.4.3, Tag 04TU (explicitly qualified fibrewise reading); Definitions 026F,02XM,00VH,02XH,02XK; Lemmas 02XL,042G.',
             'actual_reader': WHO + '; separately recorded fresh-substack author and root',
             'actual_scope_read': 'Eight complete official mathematical page bodies actually read; source 04TU hints distinguished from a complete proof; exact definitions and displayed 02XL/042G proofs checked.',
             'access_boundary': 'Bounded official HTML reads in SUBSTACK_04TU_A_DISTINCT_REVIEW.md; no recursive-dependency or new Vistoli reading claim. Earlier incidental search-snippet exposure remains disclosed.'}
extra_path = C / 'C2_EXTRA_HUMAN_SOURCE_KEYS.json'
extra = json.loads(extra_path.read_text()); assert key not in extra['sources']
extra['sources'][key] = component; dump(extra_path, extra)
ad.append({k: '' for k in af} | {
    'row_id': RID, 'cluster': 'C2 04TU qualified total-versus-fibre account',
    'mathematical_status': 'false as stated, with the counterexample and the corrected statement',
    'checked_scope': scope,
    'relation_to_input': 'The unchanged original wording leaves isomorphisms unqualified. The total-category reading is refuted; the usual fibrewise interpretation is explicitly preserved as the known valid criterion, not called false. One original occurrence only.',
    'proof_record': CHAPTER, 'comparison_record': str(review.relative_to(R)),
    'credited_to': 'The Stacks Project Authors, Lemma 8.4.3 and exact definitions. Counterexamples and scope deductions: GPT-6 Astra (OpenAI), ChatGPT Pro mode, independently reconstructed before target comparison; overlap with the earlier two-base counterexample explicitly acknowledged. No novelty claim.',
    'human_source_placement': 'Tier (d) qualified correction using exactly cited known category/stack ingredients; the intended criterion itself is known human material.',
    'remaining_admission_work': 'Exact account admitted. New source-matched PDF build and complete exact-pair visual inspection remain pending.',
    'who': WHO, 'human_expert_review': 'none recorded', 'formal_certificate': 'none',
    'printed_label': LABEL, 'recorded_at': NOW, 'event_id': 'C2:SUBSTACK04TU',
    'proof_sha256': sha(chapter), 'comparison_sha256': sha(review)})
human.append({k: '' for k in hf} | {
    'row_id': RID, 'whole_entry_tier': 'd', 'placement_status': 'Exact semantic qualification with literal counterexamples and separately cited known fibrewise criterion.',
    'checked_scope': scope, 'human_source_keys': key,
    'human_exact_locations': json.dumps({key: component['locator']}, ensure_ascii=False),
    'human_component_tiers': json.dumps({key: component}, ensure_ascii=False),
    'whole_statement_search': 'Exact published human statement and definitions read; explicitly qualified semantic comparison, no exhaustive priority claim.',
    'evidence': str(review.relative_to(R)) + '; records/C2_INTEGRATION/SUBSTACK_04TU_EXACT_BINDING.json',
    'original_reader': component['actual_reader'],
    'root_approval_record': '../records/C2/SUBSTACK_04TU_ROOT_DISTINCT_REVIEW.md; ../records/C2/SUBSTACK_04TU_ROOT_DERIVATIVE_REVIEW.md',
    'printed_label': LABEL})
write(C / 'C2_ADJUDICATIONS.tsv', af, ad)
write(C / 'C2_HUMAN_ENTRY_CENSUS.tsv', hf, human)
dump(C / 'UNIT_MANIFEST_SUBSTACK_04TU.json', [[LABEL, '06_natural_bundles.tex', [ad[-1]['cluster']], [RID]]])
linked = ';'.join(re.findall(r'\\label\{([^}]+)\}', printed))
events = []
checks = [
    ('2026-12-11T10:28:37.315796+00:00', '/root/fresh_substack_04tu', 'independent re-proof', 'records/C2_INTEGRATION/FRESH_SUBSTACK_04TU/FINAL.md', 'Statement-only INITIAL before consultation; FINAL before target release. Incidental automatically displayed secondary snippets after INITIAL are disclosed and not used. Full exact qualified scope, not a refutation of the fibrewise criterion.'),
    ('2026-12-11T10:30:33.598386+00:00', '/root', 'targeted proof check', '../records/C2/SUBSTACK_04TU_ROOT_DISTINCT_REVIEW.md', 'Distinct source-aware full FINAL reading; no fresh blind credit.'),
    (seal['sealed_at_utc'], '/root/fresh_substack_04tu', 'targeted proof check', 'records/C2_INTEGRATION/FRESH_SUBSTACK_04TU/COMPARISON_AND_ADMISSION.md', 'Post-FINAL exact source/index comparison and derivative preservation; no new blind credit.'),
    ('2026-12-11T10:47:53.590678+00:00', '/root', 'targeted proof check', '../records/C2/SUBSTACK_04TU_ROOT_DERIVATIVE_REVIEW.md', 'Distinct complete derivative and preservation-map reading after FINAL; no PDF approval.'),
    (NOW, '/root/integrate_tome_a', 'targeted proof check', str(review.relative_to(R)), 'Distinct complete FINAL/derivative/source review; source-aware, not a fresh independent reproof.'),
]
for when, actor, method, evidence, independence in checks:
    events.append({'statement_id': LABEL, 'date': when, 'who': SIGN + '; SERIES_BOOK_I_C2 / TOME_I_A; ' + actor,
                   'type': method, 'outcome': 'PASS qualified scope: literal total-category assertion refuted; fibrewise known criterion and all stated deductions retained.',
                   'scope': scope, 'linked_statement_ids': linked, 'evidence': evidence, 'independence': independence})
write(C / 'SUBSTACK_04TU_CHECK_EVENTS.tsv', list(events[0]), events)
access_fields, access = read(R / 'records/SOURCE_ACCESS.tsv')
for tag, ref in [('04TU','turn255924021view0'),('026F','turn255924021view1'),('02XM','turn255924021view2'),('00VH','turn255924021view3'),('02XH','turn379751179view0'),('02XK','turn379751179view1'),('02XL','turn379751179view2'),('042G','turn379751179view3')]:
    access.append({k: '' for k in access_fields} | {'source_key': key + ':' + tag, 'authors': 'The Stacks Project Authors', 'title': 'The Stacks Project', 'locator': 'Tag ' + tag, 'access': 'Official HTML mathematical body actually read', 'path_or_url': 'https://stacks.math.columbia.edu/tag/' + tag, 'scope_read': 'Complete displayed mathematical statement/definitions and displayed proof where present; retrieval ' + ref, 'edition_caveat': 'Current official HTML; no local raw-body hash or image inspection. 04TU explicitly has proof hints. Finalization time, not a reconstructed per-request timestamp.', 'who': WHO, 'checked_at': NOW})
write(R / 'records/SOURCE_ACCESS.tsv', access_fields, access)
dump(C / 'SUBSTACK_04TU_EXACT_BINDING.json', {'at': NOW, 'who': WHO, 'row_id': RID,
    'source_record': raw, 'source_statement_sha256': hashlib.sha256(raw['text'].encode()).hexdigest(),
    'printed_label': LABEL, 'printed_statement': statement,
    'corrected_known_label': 'c2knowngeom:full-substack', 'all_support_labels': linked.split(';'),
    'new_original_occurrences': 1, 'new_units': 1, 'invented_original_rows': 0,
    'all_proof_blocks_unchanged': True, 'proof_block_count': len(re.findall(proof_pattern, original, re.S)),
    'sealed_derivative_sha256': sha(P / 'SUBSTACK_04TU_FRAGMENT.tex'),
    'book_derivative_sha256': sha(C / 'SUBSTACK_04TU_PRINTED_DERIVATIVE.tex'),
    'review_sha256': sha(review), 'pdf_gate': 'pending source-matched build and all-page observer review',
    'new_findings': False})
print(json.dumps({'at': NOW, 'expected_after': [416,260], 'new_events': 5,
                  'review_sha256': sha(review), 'proof_blocks_unchanged': True}))
