"""One-time prospective admission of the two exact full aggregate occurrences."""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT / 'records/C2_INTEGRATION'
SOURCE = Path('/tmp/series_book_i_c2/fresh_aggregate_nerve')
DEST = REC / 'FRESH_AGGREGATE_NERVE'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
IDS = ['E:VOL_III_D_SCHEMES:theorem-nerve', 'PAPER:d62d89e1cccd:theorem-nerve']
LABEL = 'c2oldnerve-theorem-nerve'
CLUSTER = 'C2 full aggregate nerve theorem'

def sha(x):
    return hashlib.sha256(x.read_bytes() if isinstance(x, Path) else x if isinstance(x, bytes) else x.encode()).hexdigest()

def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def read_tsv(path):
    with path.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)

def write_tsv(path, fields, rows):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

historical = {str(p.relative_to(ROOT)): sha(p) for p in [
    ROOT/'records/ADJUDICATIONS.tsv', ROOT/'records/HUMAN_ENTRY_CENSUS.tsv',
    ROOT/'records/CURRENT_RUN_CHECK_EVENTS.tsv']}
manifest_path = SOURCE/'DERIVATIVE_AUTHORED_MANIFEST.json'
assert sha(manifest_path) == 'bfa7ddbc0ffaa94389f30150afa02d524748432948f1f366d88d83fa4eaa12bc'
manifest = json.loads(manifest_path.read_text())
DEST.mkdir(exist_ok=False)
copied = []
for item in manifest['authored_files']:
    relative = Path(item['name'])
    assert not relative.is_absolute() and '..' not in relative.parts
    source = SOURCE/relative
    assert source.stat().st_size == item['bytes'] and sha(source) == item['sha256']
    target = DEST/relative
    target.parent.mkdir(exist_ok=True, parents=True)
    shutil.copy2(source, target)
    assert sha(target) == item['sha256']
    copied.append(item)
shutil.copy2(manifest_path, DEST/manifest_path.name)
assert sha(DEST/'FINAL.md') == 'd269fec531560720afe691fbfd41686afe3cf1faf0e88f03f07306b6734229b7'
assert sha(DEST/'AGGREGATE_NERVE_INTEGRATION.tex') == '8f36b426179c6d91877bfc53590dd92798879439bb69698b52f9c9fd6437efa8'
assert sha(DEST/'AGGREGATE_NERVE_SUPPLEMENT.tex') == '03f3bac6c42a17ef535244d7c60e102d556b2b2cefe1351611d399190047c3ff'

source_paths = {
    'original_E_context': Path('/tmp/series_book_i_c2/recovery/selected_sources/83465f79741e__VOL_III_D_SCHEMES_18_derived_adjoints.tex'),
    'current_paper': Path('/tmp/series_book_i_c2/recovery/selected_sources/d62d89e1cccd__paper.tex'),
}
proposal = json.loads((REC/'OLD_NERVE_AUXILIARY_PROSPECTIVE/AUXILIARY_EXACT_BINDINGS_PROPOSED.json').read_text())
rows = [x for x in proposal['rows'] if x['id'] in IDS]
assert len(rows) == 2
lines = {key: path.read_text().splitlines() for key, path in source_paths.items()}
index = {}
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open() as f:
    for row in csv.DictReader(f, delimiter='\t'):
        if row['eid'] in IDS:
            index[row['eid']] = row
bindings = []
for row in rows:
    key = row['source_kind']
    assert sha(source_paths[key]) == row['source_whole_file_sha256']
    start, end = row['source_statement_lines']
    block = '\n'.join(lines[key][start-1:end])
    assert sha(block) == row['source_statement_sha256'] == '8e0d019d293b060adc351029317fc9cf3402e7ea6f93814ef98c7f6e91f9597f'
    item = {'id': row['id'], 'source_path_outside_project': str(source_paths[key]),
            'whole_source_sha256': sha(source_paths[key]), 'statement_lines': [start,end],
            'statement_sha256_no_terminal_newline': sha(block),
            'context_269_397_byte_equal_E_and_current': lines['original_E_context'][268:397] == lines['current_paper'][268:397]}
    assert item['context_269_397_byte_equal_E_and_current']
    if row['id'] in index:
        raw = index[row['id']]
        assert sha(raw['text']) == row['registered_raw_text_sha256']
        item['original_index_raw_text_sha256'] = sha(raw['text'])
        item['original_index_statement_locator'] = raw['statement_at']
    else:
        item['index_boundary'] = 'PAPER occurrence is in the independently imported paper census, not asserted to be present in the original E index.'
    bindings.append(item)
dump(REC/'AGGREGATE_NERVE_A_EXACT_BINDINGS.json', {'at':NOW,'who':WHO,'rows':bindings,'source_bodies_copied':False})

chapter = ROOT/'chapters/10_old_nerve_examples.tex'
before = chapter.read_text()
assert sha(chapter) == 'bf2df36339721609692ff624c9feab84bd5231dff3cc04004332cac248ba0331'
pattern = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|example|remark)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', re.S)
matches = {m[2]:m for m in pattern.findall(before)}
original_statement = matches[LABEL][3].strip()
full_block = next(m.group(0) for m in pattern.finditer(before) if m.group(3) == LABEL)
theorem_block = full_block.replace('\\begin{proposition}', '\\begin{theorem}', 1).replace('\\end{proposition}', '\\end{theorem}', 1)
after = before.replace(full_block, theorem_block, 1)
after = after.replace('The remaining assertions of Proposition~\\ref{c2oldnerve-theorem-nerve}', 'The remaining assertions of Theorem~\\ref{c2oldnerve-theorem-nerve}')
anchor = r'\subsection{The bar at a point with arbitrary coefficients}'
assert after.count(anchor) == 1
addition = (DEST/'AGGREGATE_NERVE_INTEGRATION.tex').read_text().rstrip()
after = after.replace(anchor, addition+'\n\n'+anchor)
old_flat = 'provide epimorphisms from this class onto every total module.'
new_flat = old_flat + r''' The sectionwise free-module and
sheafification argument is the flat-generator construction in the
Stacks Project, Lemmas18.28.7--8, Tags03EV and03EW. For left modules
over a noncommutative ring, tensor with right modules in that order.'''
assert after.count(old_flat) == 1
after = after.replace(old_flat, new_flat)
old_diag = 'first-quadrant indexing and finite diagonal sums.'
new_diag = old_diag + r''' The resulting finite-filtration convergence
is the Stacks Project, Lemma12.25.3, Tag0132.'''
assert after.count(old_diag) == 1
after = after.replace(old_diag, new_diag)
now_statement = {m[2]:m[3].strip() for m in pattern.findall(after)}[LABEL]
assert now_statement == original_statement
labels = re.findall(r'\\label\{([^}]+)\}',after)
refs = re.findall(r'\\(?:eqref|ref|pageref)\{([^}]+)\}',after)
assert len(labels) == len(set(labels))
assert set(refs) <= set(labels)
chapter.write_text(after)

ad_fields, adjudications = read_tsv(REC/'C2_ADJUDICATIONS.tsv')
human_fields, human = read_tsv(REC/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not set(IDS) & {x['row_id'] for x in adjudications}
assert not set(IDS) & {x['row_id'] for x in human}
review = REC/'AGGREGATE_NERVE_A_DISTINCT_REVIEW.md'
root_review = REC/'AGGREGATE_NERVE_ROOT_DISTINCT_REVIEW.md'
assert sha(root_review) == '9ed692b9749da299eff281227549525c211f69df8a9c81b03106436d994fb613'
credits = ('Human categorical and homological ingredients: The Stacks Project Authors, at exact tags recorded below. '
           'Earlier mathematical source and inherited proofs: GPT-6 Astra (OpenAI), ChatGPT Pro mode. '
           'Complete fresh statement-only reconstruction: /root/fresh_aggregate_nerve, same model, INITIAL07:44 and FINAL07:54 before target07:57; incidental search exposure disclosed. '
           'Distinct full source-aware checks: /root and /root/integrate_tome_a, SERIES_BOOK_I_C2 / TOME_I_A. '
           'Earlier reconstructed chapter: /root/fresh_old_nerve. All valid distinct methods retained; no novelty, human-review or formal-certificate claim.')
extra_path = REC/'C2_EXTRA_HUMAN_SOURCE_KEYS.json'
extra = json.loads(extra_path.read_text())
components = {k:extra['sources'][k] for k in ['C2NerveAdjunction','C2NerveAdjunctionBar','C2NerveAdapted','C2NerveCones']}
new_components = {
    'C2NerveFiniteDiagonal': {'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project, Lemma12.25.3.', 'locator':'Tag0132, displayed lines23–32.', 'actual_reader':WHO, 'actual_scope_read':'Complete displayed finite-diagonal statement and its one-line proof reference.', 'access_boundary':'Current actual aggregate review; the cited previous lemma was not recursively opened.'},
    'C2NerveFlatGenerators': {'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project, Lemmas18.28.7–8.', 'locator':'Tags03EV and03EW, displayed statements and proofs.', 'actual_reader':WHO, 'actual_scope_read':'Full sectionwise-free, sheafification and enough-flat-generators proofs; right/left noncommutative variant explicitly checked.', 'access_boundary':'Current primary readings; not claimed to be the whole specialized aggregate theorem.'},
    'C2NerveSimplicialHomotopy': {'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project, Lemma14.27.2.', 'locator':'Tag019T, lines22–24.', 'actual_reader':WHO, 'actual_scope_read':'Complete displayed simplicial-to-chain-homotopy statement and omitted-proof pointer.', 'access_boundary':'The page explicitly omits its proof; no original full proof reading is claimed.'},
}
components.update(new_components)
for rid in IDS:
    adjudications.append({'row_id':rid,'cluster':CLUSTER,'mathematical_status':'proved','checked_scope':now_statement,
        'relation_to_input':'Exact E and current PAPER aggregate statement and surrounding conventions verified; full current independent reconstruction and separately checked derivative. No title-only equivalence.',
        'proof_record':str(chapter.relative_to(ROOT)), 'comparison_record':str(review.relative_to(ROOT)),
        'credited_to':credits,'human_source_placement':'Tier(d): complete explicit checked assembly of named human categorical/homological inputs; no whole-statement priority claim.',
        'remaining_admission_work':'Exact aggregate scope passed; global manuscript, remaining fixed-boundary and full inventory gates remain separate.',
        'who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':LABEL,'recorded_at':NOW,
        'event_id':'C2:AGGREGATE_NERVE:'+rid,'proof_sha256':sha(chapter),'comparison_sha256':sha(review)})
    human.append({'row_id':rid,'whole_entry_tier':'d','placement_status':'C2 full aggregate exact statement and complete proof individually checked',
        'checked_scope':now_statement,'human_source_keys':'; '.join(components),
        'human_exact_locations':json.dumps({k:v['locator'] for k,v in components.items()},ensure_ascii=False),
        'human_component_tiers':json.dumps(components,ensure_ascii=False),
        'whole_statement_search':'Named human sources supply checked ingredients; whole specialized aggregate assertion reconstructed and proved. No exhaustive priority search or novelty claim.',
        'evidence':str(review.relative_to(ROOT))+'; records/C2_INTEGRATION/AGGREGATE_NERVE_A_EXACT_BINDINGS.json; records/C2_INTEGRATION/FRESH_AGGREGATE_NERVE/DERIVATIVE_RECEIPT.json',
        'original_reader':WHO,'root_approval_record':str(root_review.relative_to(ROOT)),'printed_label':LABEL})
write_tsv(REC/'C2_ADJUDICATIONS.tsv',ad_fields,adjudications)
write_tsv(REC/'C2_HUMAN_ENTRY_CENSUS.tsv',human_fields,human)
extra['sources'].update(new_components)
dump(extra_path,extra)
dump(REC/'UNIT_MANIFEST_AGGREGATE_NERVE_C2.json',[[LABEL,chapter.name,[CLUSTER],IDS]])

event_fields=['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids']
links=';'.join([LABEL,'c2oldnerve-lemma-derived-induced-action','c2oldnerve-proposition-derived-psi','c2oldnerve-proposition-derived-underived','c2oldnerve-proposition-derived-contraction'])
evidence_base='records/C2_INTEGRATION/FRESH_AGGREGATE_NERVE/'
events=[
    {'statement_id':LABEL,'date':'2026-12-11T07:54:53.259625+00:00','who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/fresh_aggregate_nerve',
     'type':'complete independent statement-only main reconstruction','outcome':'PASS entire aggregate theorem including bounded-above existence and every auxiliary clause',
     'scope':'Noncommutative left modules, exact packet conventions, arbitrary coefficient in underived/homotopy clauses and flat specified coefficient in derived bar/cone clauses.',
     'evidence':evidence_base+'INITIAL.md; '+evidence_base+'FINAL.md; '+evidence_base+'FINAL_SEAL.json; '+evidence_base+'INITIAL_TO_FINAL.diff',
     'independence':'Only statement packet/direction conventions before INITIAL; primary research after INITIAL; unsolicited AI-mirror snippets disclosed, not used; target first read07:57:21 after FINAL.', 'linked_statement_ids':links},
    {'statement_id':LABEL,'date':'2026-12-11T08:10:13.028457+00:00','who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/fresh_aggregate_nerve',
     'type':'complete post-FINAL source-aware proof comparison','outcome':'PASS released current target and full derivative; original E proof not separately read by this worker',
     'scope':'Exact current target96–141,200–209,269–397,1226–1554; all methods compared and complete distinct methods retained.',
     'evidence':evidence_base+'SOURCE_AWARE_COMPARISON.md; '+evidence_base+'DERIVATIVE_RECEIPT.json; '+evidence_base+'TARGET_FIRST_READ.json',
     'independence':'After independent FINAL seal; comparison is source-aware and not a second independent reconstruction. E context separately verified by integration.', 'linked_statement_ids':links},
    {'statement_id':LABEL,'date':'2026-12-11T08:05:43+00:00','who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root',
     'type':'distinct full source-aware aggregate mathematical review','outcome':'PASS complete exact aggregate scope; prospective admission authorized after derivative binding',
     'scope':'Full independent FINAL, monad coherence, direct adjunction, adapted class, constant-bar/cone formulas, with primary-source read limits.',
     'evidence':str(root_review.relative_to(ROOT)),'independence':'Distinct source-aware root review; prior root auxiliary proof exposure explicitly retained.', 'linked_statement_ids':links},
    {'statement_id':LABEL,'date':NOW,'who':WHO,'type':'distinct complete source-aware proof and exact derivative review',
     'outcome':'PASS full aggregate scope; exact pair admitted prospectively and complete additional methods physically integrated',
     'scope':'Full31332-byte FINAL, complete corrected25172-byte supplement, full comparison, exact original/current statements/contexts and actual four primary-page readings;14,502-byte consolidated proof addition.',
     'evidence':str(review.relative_to(ROOT))+'; records/C2_INTEGRATION/AGGREGATE_NERVE_A_EXACT_BINDINGS.json; records/C2_INTEGRATION/AGGREGATE_NERVE_A_DISTINCT_RECEIPT.json',
     'independence':'Source-aware after previous nerve support exposure; not a new statement-only reconstruction or human review.', 'linked_statement_ids':links},
]
write_tsv(REC/'AGGREGATE_NERVE_C2_CHECK_EVENTS.tsv',event_fields,events)
for path,digest in historical.items():
    assert sha(ROOT/path) == digest
dump(REC/'AGGREGATE_NERVE_A_DISTINCT_RECEIPT.json',{
    'completed_at_utc':NOW,'who':WHO,'verdict':'PASS complete aggregate scope; two exact occurrences/one canonical unit',
    'ids':IDS,'printed_label':LABEL,'events_added':4,'source_body_copied':False,
    'copied_authored_files':copied,'manifest_sha256':sha(manifest_path),
    'source_statement_sha256':'8e0d019d293b060adc351029317fc9cf3402e7ea6f93814ef98c7f6e91f9597f',
    'printed_statement_unchanged':True,'printed_statement_sha256':sha(now_statement),
    'chapter_before_sha256':sha(before),'chapter_after_sha256':sha(chapter),
    'integration_block_sha256':sha(DEST/'AGGREGATE_NERVE_INTEGRATION.tex'),
    'review_sha256':sha(review),'root_review_sha256':sha(root_review),'exact_bindings_sha256':sha(REC/'AGGREGATE_NERVE_A_EXACT_BINDINGS.json'),
    'retained_methods':['coinduced split-monomorphism action','universal-generator monad action','all-operator mate compatibility','cocone and edge comparison','direct first-total Hom adjunction','full adapted double-bar derived realization','suffix retraction contraction','corrected append-vertex contraction with both constant-bar homotopies','homotopy and derived cone tests'],
    'consolidation':'Two complete new methods and short constant-bar variant inserted byte-for-byte. Full supplement preserved in evidence. Existing complete overlapping proofs retained without duplicate full printing.',
    'editorial_changes':'Aggregate proposition promoted to theorem with identical statement body and one reference-type change; exact checked flat-generator and finite-diagonal citations added.',
    'historical_immutable_files_verified':historical,'current_PDF_rebuild_and_new_exact_visual_review_required':True,
    'previous_205_208_visual_receipt_not_reused':True})
print(json.dumps({'admitted_occurrences':2,'admitted_units':1,'events_added':4,'at':NOW,'chapter_sha256':sha(chapter)}))
