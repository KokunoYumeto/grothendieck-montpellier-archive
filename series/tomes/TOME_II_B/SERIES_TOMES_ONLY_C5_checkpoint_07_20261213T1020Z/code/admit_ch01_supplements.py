"""Prepare/apply the explicitly reviewed Chapter 1 supplement admission.

Default: prepare inspectable row/event changes without changing either master.
--apply: apply that exact prepared plan, provided all frozen inputs still match.
No proof status is inferred from a topic keyword. Later destinations remain
pending; every old event is retained, and all 8,436 indexed texts remain exact.
"""
from pathlib import Path
import argparse
import collections
import copy
import csv
import datetime
import hashlib
import json
import re

BASE = Path(__file__).resolve().parents[1]
REC = BASE / 'records'
csv.field_size_limit(10**9)
WHO = ('GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately '
       'exposed; TOME_II_B/inventory, this run; actual derivation/review worker '
       'and exposure chronology are identified in the linked record')
DATE = '2026-12-05'
PLAN = REC / 'CH01_SUPPLEMENT_ADMISSION_PLAN.json'
RECEIPT = REC / 'CH01_SUPPLEMENT_ADMISSION_RECEIPT.json'
LABEL_RX = re.compile(r'\b(?:prop|lem|thm|cor|ex|known|eq|sec|def):[A-Za-z0-9_-]+')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(',', ':')).encode()).hexdigest()

def read(path):
    with path.open(newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        return reader.fieldnames, list(reader)

def write(path, fields, rows):
    temporary = path.with_name(path.name + '.preparing')
    with temporary.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t',
                                lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(path)

def attach_check(previous, event_id):
    try:
        parsed = json.loads(previous)
    except (ValueError, TypeError):
        parsed = None
    if not isinstance(parsed, dict) or 'retained_previous_checks' not in parsed:
        parsed = {'retained_previous_checks': previous, 'current_run_events': []}
    parsed.setdefault('current_run_events', [])
    if event_id not in parsed['current_run_events']:
        parsed['current_run_events'].append(event_id)
    return json.dumps(parsed, ensure_ascii=False)

def reason_add(row, event_id, detail):
    marker = '[Supplement event ' + event_id + ']'
    if marker not in row['reason']:
        row['reason'] += '\n' + marker + ' ' + detail
    row['checks'] = attach_check(row['checks'], event_id)

def row_links(text):
    return re.findall(r'\b(?:IDX-\d{5}|IDEA-[0-9a-f]{16}|DRAFT-[0-9a-f]{16}|ADD-[0-9a-f]{16}|FIND-[0-9a-f]{16})\b', text)

# These are explicit dispositions, not a keyword classifier for mathematical truth.
DIRECT_IDEAS = {
    'IIB-C01': 'Grothendieck, cote11/003–019; classical Chow category/graph input credited to Stacks Tag0FFZ; conditional abstract reconstruction in this run',
    'IIB-C02': 'Grothendieck stable-family/seed and monoid proposals; present parity-qualified proofs and counterexamples; Bertram2021 credited separately for the central-sign tensor framework',
    'IIB-C03': 'Grothendieck gauged-algebra manuscript and classical trace duality; current precise coefficient-ring and Koszul-sign proofs, with exposure recorded',
    'IIB-C04': 'Grothendieck finite-set bivariant proposal; classical Frobenius comparison Kock and ungraded special-target theorem Hua2026; stated variants and counterexamples proved here',
    'IIB-C17': 'Milne2008/2022, exact abelian/duality statements; SGA4half IV for the actual rational cycle class; Stacks proper-cycle push; displayed consequences proved here',
    'IIB-C17-SGA4': 'Verdier, SGA4 ExposesIII andV, exact source locators in CH01_CLASSICAL_SOURCES and CH01_SITE_BRIDGE; represented-nerve bridge reconstructed after source exposure',
}
INDEX_PLACED = {'IDX-02643', 'IDX-02990', 'IDX-02206', 'IDX-02694', 'IDX-02982', 'IDX-02983'}
INDEX_LATER = {'IDX-00005', 'IDX-00006', 'IDX-02985'}

# The records below are actual saved derivations/reviews, not generated check claims.
CURRENT = {
 'def:epsilon-graded-bivariant-monoid': {
  'kind':'definition', 'status':'definition placed; explicit sufficient even-shift axioms',
  'credit':'ours, current-run sufficient formulation of Grothendieck’s monoid proposal; Bertram2021 credited for the balanced central-sign category; no priority claim',
  'records':['records/derivations/graded_monoid_epsilon_before_source.md','records/derivations/graded_monoid_epsilon_source_comparison.md','records/GRADED_MONOID_EPSILON_PROVENANCE.json','records/CH01_REVISED_REFEREE.md','records/CH01_FINAL_CLAUSES_INTEGRATION.json'],
  'outcome':'Parent supplied candidate axioms; source019 had already been read. The derivation was saved before any new inherited-proof comparison, not blindly. The exposed referee checked that scalar projection gives epsilon-equivariance and even shifts give the needed left projection formula.'},
 'prop:epsilon-monoid-kernel-calculus': {
  'kind':'proposition', 'status':'proved under the printed epsilon and even-pushforward-shift hypotheses',
  'credit':'ours, conditional push–pull kernel application of the specified axioms; Bertram2021 supplies the separately credited ambient central-sign framework; no priority claim',
  'records':['records/derivations/graded_monoid_epsilon_before_source.md','records/derivations/graded_monoid_epsilon_source_comparison.md','records/GRADED_MONOID_EPSILON_PROVENANCE.json','records/GRADED_MONOID_EPSILON_CHECKS.json','code/graded_monoid_epsilon_checks.py','records/CH01_REVISED_REFEREE.md'],
  'outcome':'The saved derivation establishes units, associativity, graphs, signed interchange/action/transpose under even pushforward shifts. Existing worker checks report ten positives and five intended failures; the exposed referee checked the proof. Prior source exposure is disclosed; no universal arbitrary-odd-shift monoid theorem is claimed.'},
 'ex:epsilon-exterior-monoid': {
  'kind':'example', 'status':'proved concrete model and negative controls at the printed even-trace scope',
  'credit':'ours, explicit exterior-algebra model of the current sufficient monoid formulation; no novelty claim for classical exterior algebra',
  'records':['records/derivations/graded_monoid_epsilon_before_source.md','records/GRADED_MONOID_EPSILON_PROVENANCE.json','records/GRADED_MONOID_EPSILON_CHECKS.json','code/graded_monoid_epsilon_checks.py','records/CH01_REVISED_REFEREE.md'],
  'outcome':'Degree-tagged zeros retain correctly typed shifted maps. The exterior algebra on two degree-one generators has even top trace. The recorded transpose values -10/21 and +10/21 distinguish central epsilon from the parity involution. Absolute-value trace fails epsilon-equivariance and the scalar projection formula; it is not misrepresented as satisfying all other axioms.'},
 'cor:partition-diagonal-not-tensor': {
  'kind':'corollary', 'status':'proved by the printed finite partition calculation; exposed review recorded',
  'credit':'ours, explicit consequence of the partition-system example in this run; distinct from Hua’s general tautological-diagonal package',
  'records':['records/derivations/ch01_trace_and_finite_sets.md','records/CH01_FINAL_CLAUSES_INTEGRATION.json','records/CH01_REVISED_REFEREE.md'],
  'outcome':'Root inserted the finite calculation, and the exposed referee checked that the fold adjoint sends one to (0,1), outside the singleton external-product image {(r,r)}. No separate independent-worker derivation is claimed for this corollary.'},
 'lem:stable-intersections': {
  'kind':'lemma', 'status':'proved elementary intersection construction; exposed review recorded',
  'credit':'Grothendieck stable-family proposal; ours, the elementary fully stated intersection proof in this run; no priority claim',
  'records':['records/CH01_REVISED_REFEREE.md','records/CH01_FINAL_PLACEMENT_DECISIONS.tsv','records/ABSTRACT_KERNEL_INDEX_MAPPING.tsv'],
  'outcome':'The exposed referee checked that every stipulated operation preserves intersections and that the ambient family supplies a nonempty collection containing the seeds. Subset/subring/subalgebra cases retain their respective closure conditions. This does not imply the separate unrestricted one-layer seed formula.',
  'prior_events':['TOME-II-B-CH01-FINAL-IDX-02913']},
 'prop:oddseed-kernel-left-sign': {
  'kind':'proposition', 'status':'proved under the printed even-trace and ordered-kernel conventions',
  'credit':'ours, explicit Koszul kernel-left sign derivation from classical trace adjunction; no literature-priority claim',
  'records':['records/derivations/odd_seed_counterexample.tex','records/CH01_REVISED_REFEREE.md','chapters/01_correspondences.tex'],
  'outcome':'The exposed referee recomputed the two tensor-reordering exponents and used even trace support to obtain the displayed |L||alpha| correction. Even kernels allow inhomogeneous inputs; odd kernels require homogeneous decomposition. This is a targeted proof check after reading the proof, not an independent reproof.'},
 'ex:oddseed-coordinate-counterexample': {
  'kind':'counterexample', 'status':'proved in the explicitly restricted finite-set-coordinate category',
  'credit':'ours, current E4 decorated-partition counterexample; Milne I2.3 supplies the separately credited Betti exterior input; no general diagonal theorem is inferred',
  'records':['records/derivations/odd_seed_counterexample.tex','records/CH01_REVISED_REFEREE.md','records/ODD_SEED_FRAGMENT_COMPILE.json'],
  'outcome':'The exposed referee checked decorated-partition multiplication and all four coordinate operations, the exact six-dimensional one-output span, failure of multiplication closure, and the homogeneous/even controls. Multiplication by two is outside the permitted category. The compile receipt is only a layout check, not mathematical evidence.'},
 'lem:represented-covering-nerve': {
  'kind':'lemma', 'status':'proved under the printed repeated-intersection representation hypotheses; source-exposed reconstruction',
  'credit':'Verdier, SGA4 V Proposition2.3.4; ours, the explicit minimal represented-nerve proof with stated hypotheses, reconstructed after source exposure',
  'records':['records/CH01_SITE_BRIDGE.md','records/CH01_SITE_BRIDGE_PROPOSED.tex','records/CH01_SITE_INTEGRATION.json','records/CH01_REVISED_REFEREE.md'],
  'outcome':'Inventory reconstructed the representable projective resolution after reading the source; root read it before integration and the referee checked objectwise contracting homotopies and repeated finite tuples, including geometrically empty intersections. No blind-reproof chronology is claimed.'},
 'cor:primitive-intersection-sign': {
  'kind':'corollary', 'status':'proved primitive-divisor counterexample; version-specific source attribution separately verified',
  'credit':'ours, explicit primitive elliptic-product test; the signed normalization is classical and credited to Milne; version correction and known source history retained',
  'records':['records/derivations/primitive_sign_independent.md','records/MILNE_HTS_VERSION_RECEIPTS.json','records/CH01_REVISED_REFEREE.md'],
  'outcome':'The saved same-model statement-only derivation preceded source/proof opening for that assertion and gives primitive square -2 and signed value +2. The nonprimitive negative control prevents dropping the primitive hypothesis. Later exposed review checks Chow self-intersection versus degree and version attribution. The existing independent event is linked without replacement.',
  'prior_events':['TOME-II-B-INDEPENDENT-cor:primitive-intersection-sign']},
 'ex:odd-trace-kernel-obstruction': {
  'kind':'counterexample', 'status':'proved counterexample to the explicitly unchanged odd-trace convention package',
  'credit':'ours, direct exterior-algebra calculation in this run; prior exposure disclosed; no priority claim and no universal odd-shift nonexistence claim',
  'records':['records/derivations/odd_shift_trace_obstruction_before_source.md','records/derivations/odd_shift_trace_obstruction_source_comparison.md','records/ODD_SHIFT_TRACE_OBSTRUCTION_PROVENANCE.json','records/ODD_SHIFT_TRACE_OBSTRUCTION_CHECKS.json','code/odd_shift_trace_obstruction_checks.py','records/ODD_SHIFT_ROOT_INTEGRATION.json','records/CH01_REVISED_REFEREE.md'],
  'outcome':'The worker saved the derivation at13:18:35 before further source comparison, with earlier source exposure explicit. Solved left-test adjoints on Lambda_Q(x) give delta-star-delta=-delta and b-star(b-star-u)=u while (b-star-b)-star-u=-u. Ten positive checks, six false-extension controls and all4096 even-control triples were recorded; root and referee performed exposed calculations. The field characteristic-not-two qualification is retained. The model fails the unsigned product square and is not falsely said to satisfy every even-shift axiom.'},
 'prop:odd-trace-operator-normalization': {
  'kind':'proposition', 'status':'proved under finite-dimensional perfect Q-algebra and tensor-product hypotheses; post-comparison construction',
  'credit':'ours, direct finite-perfect operator-transport normalization in this run; no literature-priority claim; distinct from a general nonperfect or addition-free odd-shift theory',
  'records':['records/derivations/odd_shift_operator_transport_addendum.md','records/derivations/odd_shift_operator_transport_proposed.tex','records/ODD_SHIFT_OPERATOR_TRANSPORT_PROVENANCE.json','records/ODD_SHIFT_OPERATOR_TRANSPORT_CHECKS.json','code/odd_shift_operator_transport_checks.py','records/CH01_REVISED_REFEREE.md'],
  'outcome':'The post-comparison derivation proves the normalized kernel/operator isomorphism, composition sign, associativity and adjoint-multiplication identity kernel; the printed scope explicitly uses Q. Exposed referee Section14 independently recalculates the signs after reading the proof, not blindly. The saved controls report49 operator cases,1029 composition pairs,49 adjoint comparisons,98 unit checks and all64 odd-model associators, with three omitted-normalization failures. The accompanying normalized ordinary adjoint reverses composition but need not be involutive. No unchanged raw graph/tensor/flip conventions, nonperfect or addition-free theorem is inferred.'},
}

def prepare():
    fields, original = read(BASE / 'INVENTORY.tsv')
    event_fields, old_events = read(BASE / 'CHECK_EVENTS.tsv')
    rows = copy.deepcopy(original)
    by_id = {r['row_id']: r for r in rows}
    source_to_row = {r['source_id']: r for r in rows}
    before = {r['row_id']: copy.deepcopy(r) for r in rows}
    old_event_map = {r['event_id']: r for r in old_events}
    event_map = dict(old_event_map)
    added_events = []
    added_rows = []
    decisions = read(REC / 'CH01_IDEA_AND_SUPPLEMENT_DECISIONS.tsv')[1]
    known = read(REC / 'CH01_KNOWN_RESULT_INVENTORY_CENSUS.tsv')[1]
    primary = read(REC / 'CH01_FINAL_PLACEMENT_DECISIONS.tsv')[1]
    protected = {d['row_id'] for d in primary if d['decision_action'] != 'relocate_later_chapter'}
    assert len(protected) == 126
    assert len(decisions) == 152 and len(known) == 52
    chapter = BASE / 'chapters/01_correspondences.tex'
    text = chapter.read_text()
    labels = set(re.findall(r'\\label\{([^}]+)\}', text))
    assert all(lab in labels for lab in CURRENT)
    decision_receipts = []
    known_receipts = []

    def event(key, statement, typ, outcome, records, sources, actor=WHO):
        item = {'event_id':'TOME-II-B-SUP-'+key, 'statement_id':statement,
                'date':DATE, 'who':actor, 'type':typ, 'outcome':outcome,
                'record':records, 'provenance':'current run', 'source_ids':sources}
        if item['event_id'] in event_map and event_map[item['event_id']] != item:
            item['event_id'] += '-rev-' + digest(item)[:10]
        if item['event_id'] in event_map:
            assert event_map[item['event_id']] == item
        else:
            event_map[item['event_id']] = item
            added_events.append(item)
        return item['event_id']

    def add_new(source_id, source, kind, statement, label, status, credit, reason, eid):
        if source_id in source_to_row:
            row = source_to_row[source_id]
            assert row['printed_label'] == label
            reason_add(row, eid, reason)
            return row
        prefix = 'LIT-CH01-' if source == 'literature' else 'CUR-CH01-'
        rid = prefix + hashlib.sha256(source_id.encode()).hexdigest()[:16]
        assert rid not in by_id
        row = dict(zip(fields, [''] * len(fields)))
        row.update(row_id=rid, source=source, source_id=source_id, kind=kind,
                   statement=statement, place='Chapter 1: Cycles, correspondences and intersection pairings',
                   printed_label=label, status=status,
                   checks=attach_check('New current-run destination; no inherited check is fabricated. Actual evidence is in the named event and records.', eid),
                   credited_to=credit, reason=reason)
        assert all(str(row[c]).strip() for c in fields)
        rows.append(row); by_id[rid] = row; source_to_row[source_id] = row
        added_rows.append(rid)
        return row

    for d in decisions:
        kind = d['occurrence_type']
        targets = [lab for lab in LABEL_RX.findall(d['printed_labels']) if lab in labels]
        assert set(LABEL_RX.findall(d['printed_labels'])) <= labels
        linked = row_links(d['inventory_rows'])
        assert all(rid in by_id for rid in linked), (d['decision_id'], linked)
        details = (d['source_id'] + ' at ' + d['source_file'] + ':' + d['source_lines'] + '. '
                   + d['reason'] + ' Disposition: ' + d['disposition'] + '. Destination: '
                   + d['target_destination'] + '. Printed targets: ' + (d['printed_labels'] or 'not printed')
                   + '. Scope limit: ' + (d['missing_clause_or_limit'] or 'No additional limit beyond the stated hypotheses.')
                   + ' Reading grade: ' + d['source_reading_status'] + '.')

        if kind == 'current-run explicit statement':
            lab = d['source_id']; spec = CURRENT[lab]
            records = '; '.join(spec['records'])
            assert all((BASE / p).is_file() for p in spec['records'])
            eid = event(d['decision_id'], lab, 'recorded derivation and targeted proof-review admission',
                        spec['outcome'], records, 'CURRENT-CH01:' + lab)
            row = add_new('CURRENT-CH01:' + lab, 'paper', spec['kind'], d['exact_statement'],
                          lab, spec['status'], spec['credit'], details + ' Evidence: ' + spec['outcome'], eid)
            for prior in spec.get('prior_events', []):
                assert prior in event_map
                row['checks'] = attach_check(row['checks'], prior)
            # The separately printed current statement is not identified with a historical alias merely by label.
            decision_receipts.append({'decision_id':d['decision_id'], 'inventory_rows':[row['row_id']],
                                      'source_aliases_retained':linked, 'event_id':eid, 'action':'current statement destination'})
            continue

        direct_idea = kind == 'IDEA occurrence' and d['source_id'] in DIRECT_IDEAS
        index_placed = kind == 'index supplement' and linked[0] in INDEX_PLACED
        ledger = kind == 'source result ledger'
        canonical_placed = kind == 'canonical paper statement' and d['disposition'] == 'source occurrence mapped to existing Chapter 1 review'
        partial_block = kind == 'NEW_FINDINGS source block' and bool(targets)
        placed = direct_idea or index_placed or ledger or canonical_placed or partial_block
        typ = ('source-to-statement reconciliation; proof/source grade retained' if placed
               else 'source-to-subject allocation only; no mathematical admission')
        record_paths = 'records/CH01_IDEA_AND_SUPPLEMENT_DECISIONS.tsv; records/CH01_IDEA_AND_SUPPLEMENT_AUDIT.md'
        if placed:
            record_paths += '; records/CH01_REVISED_REFEREE.md'
        if d['decision_id'] == 'DEC-IDX-02694':
            record_paths += '; source/volumes/VOL_III_A_MOTIVES/INVENTORY.tsv:949'
        eid = event(d['decision_id'], targets[0] if targets else d['source_id'], typ, details,
                    record_paths, '; '.join(by_id[rid]['source_id'] for rid in linked))
        assert linked, d['decision_id']
        for rid in linked:
            row = by_id[rid]
            reason_add(row, eid, details)
            if rid in protected:
                # The 126 admitted primary rows retain all core fields exactly.
                continue
            if direct_idea:
                row.update(place=d['target_destination'], printed_label=targets[0],
                           status='idea clauses placed at the named statements; exact qualifications and residual formulation limits retained',
                           credited_to=DIRECT_IDEAS[d['source_id']])
            elif ledger:
                row['place'] = d['target_destination']
                row['printed_label'] = targets[0]
                if row['source_id'] == 'B-COR:stable-subtheories':
                    row['status'] = 'proved under the printed stable-family, allowed-resolution and additive-span hypotheses'
                    row['credited_to'] = 'Grothendieck, cote11/021–025; current complete stable-family proof and classical cycle-generation/resolution inputs; no priority claim'
                # Existing precise root admissions for the other sixteen ledger rows remain intact.
            elif index_placed:
                row.update(place=d['target_destination'], printed_label=targets[0])
                if rid in {'IDX-02643','IDX-02990'}:
                    row['status'] = 'known additive-envelope construction; displayed block-corner proof placed'
                    row['credited_to'] = 'Grothendieck indexed categorical construction; classical finite-biproduct matrix identities, Stacks Tag09SE; corner specialization proved here'
                else:
                    row['status'] = ('known rational construction/compatibility placed; chosen-equivalence definition reserved for Chapter2; '
                                     + ('exact-ID editorial witness only, original body absent' if rid == 'IDX-02694' else 'source and realization limits retained'))
                    row['credited_to'] = 'Historical reused English cycle-class sheet cote12/100, author not established here; Grothendieck construction written up by Deligne in SGA4half IV; Milne LEC rational comparison'
            elif partial_block:
                row.update(place=d['target_destination'], printed_label=targets[0],
                           status='composite source block only partly placed; other clauses remain pending at their named destinations')
            elif canonical_placed:
                # The already admitted definition is outside the 126 primary index rows.
                assert row['printed_label'] == targets[0]
            else:
                if row['printed_label'] in labels:
                    raise ValueError('Routing conflicts with an existing printed destination: ' + rid)
                row.update(place=d['target_destination'], printed_label='not printed',
                           status='assigned to later subject; current-run mathematical review and admission remain pending; inherited status/checks retained')
                if 'conditional' in d['disposition']:
                    row['status'] += '; source conditional scope explicitly retained'
                if 'proposed' in d['disposition']:
                    row['status'] += '; source proposed status explicitly retained'
                if kind == 'IDEA occurrence':
                    row['credited_to'] = ('Source IDEA ' + d['source_id'] + ' at ' + d['source_file'] + ':' + d['source_lines']
                                          + '; inherited attribution retained, no current priority adjudication. ' + before[rid]['credited_to'])
        decision_receipts.append({'decision_id':d['decision_id'], 'inventory_rows':linked,
                                  'event_id':eid, 'action':'placed or clause-limited' if placed else 'routed only'})

    for k in known:
        labs = LABEL_RX.findall(k['printed_labels'])
        assert labs and all(l in labels for l in labs), (k['proposed_source_id'], labs)
        detail = ('Known statement ' + k['proposed_source_id'] + ': ' + k['statement']
                  + ' Exact primary locator: ' + k['primary_locator'] + '. Source: ' + k['url']
                  + '. Opening provenance: ' + k['opening_provenance']
                  + ' Scope qualification: ' + (k['qualification'] or 'Use precisely the cited source hypotheses.')
                  + ' All printed locations: ' + k['printed_labels'] + '.')
        eid = event('KNOWN-'+k['proposed_source_id'].split(':',1)[1], labs[0],
                    'primary-source statement/hypothesis verification and known-result placement', detail,
                    'records/CH01_KNOWN_RESULT_INVENTORY_CENSUS.tsv; records/CH01_CLASSICAL_SOURCES.md; records/CH01_SITE_BRIDGE.md; records/CH01_ADDITIONAL_SOURCE_SEARCH.md; LITERATURE.tsv',
                    k['proposed_source_id'])
        if k['required_inventory_action'].startswith('retain'):
            existing = row_links(k['existing_inventory_row'])
            assert len(existing) == 1
            row = by_id[existing[0]]
            assert row['source'] == 'literature'
            reason_add(row, eid, detail)
            row['printed_label'] = labs[0]
            row['place'] = 'Chapter 1: Cycles, correspondences and intersection pairings'
            row['credited_to'] = k['credited_to'] + '; ' + k['primary_locator']
            # Preserve the three existing proved-variant statuses rather than turn them into source-only admissions.
            if not row['status'].startswith('proved'):
                row['status'] = 'known result or known consequence, precisely cited; primary statement scope verified; no new proof audit inferred'
            action = 'existing independent destination retained'
        else:
            row = add_new(k['proposed_source_id'], 'literature', 'known result', k['statement'], labs[0],
                          'known, cited at the stated source hypotheses; opening and proof-review scope recorded separately',
                          k['credited_to'] + '; ' + k['primary_locator'], detail, eid)
            action = 'new atomic literature destination'
        known_receipts.append({'known_id':k['proposed_source_id'], 'row_id':row['row_id'],
                               'event_id':eid, 'action':action,
                               'existing_composite_links_retained':k['existing_inventory_row']})

    # Six earlier primary rows receive the actual new boundary result, without replacing their admitted theorem scopes.
    boundary = read(REC / 'ODD_SHIFT_TRACE_INDEX_UPDATE.tsv')[1]
    boundary_receipts = []
    for b in boundary:
        row = by_id[b['row_id']]
        detail = (row['source_id'] + ': ' + b['final_scope'] + '. The current printed counterexample '
                  'ex:odd-trace-kernel-obstruction disproves the unchanged ordinary-trace package; '
                  'the even-shift theorem remains valid. The additional printed target prop:odd-trace-operator-normalization '
                  'supplies the finite-perfect Q-algebra repair with changed conventions. The remaining residual concerns '
                  'nonperfect/addition-free systems or separately unspecified graph/tensor normalizations; it no longer '
                  'means that the finite-perfect category construction is unproved.')
        eid = event('ODD-BOUNDARY-'+b['row_id'], 'ex:odd-trace-kernel-obstruction',
                    'source-scope update from the recorded counterexample; no repeated proof check', detail,
                    'records/ODD_SHIFT_TRACE_INDEX_UPDATE.tsv; records/derivations/odd_shift_trace_obstruction_source_comparison.md; records/ODD_SHIFT_TRACE_OBSTRUCTION_PROVENANCE.json; records/ODD_SHIFT_OPERATOR_TRANSPORT_PROVENANCE.json; records/CH01_REVISED_REFEREE.md#14',
                    row['source_id'])
        reason_add(row, eid, detail)
        boundary_receipts.append({'row_id':row['row_id'],'event_id':eid})

    protected_fields = ['row_id','source','source_id','kind','statement','place','printed_label','status','credited_to']
    for rid in protected:
        assert all(by_id[rid][c] == before[rid][c] for c in protected_fields), rid
        assert by_id[rid]['reason'].startswith(before[rid]['reason'])
    for r in original:
        assert by_id[r['row_id']]['statement'] == r['statement']
    assert sum(r['source']=='index' for r in rows) == 8436
    assert len({r['row_id'] for r in rows}) == len(rows)
    assert len({r['source_id'] for r in rows}) == len(rows)
    assert all(all(str(r[c]).strip() for c in fields) for r in rows)
    assert all(r['printed_label'] in labels or r['printed_label'].startswith('not printed') for r in rows)
    assert max(collections.Counter(' '.join(r['reason'].lower().split()) for r in rows).values()) <= 3
    updates = [r for r in rows if r['row_id'] in before and r != before[r['row_id']]]
    new = [r for r in rows if r['row_id'] not in before]
    inputs = ['INVENTORY.tsv','CHECK_EVENTS.tsv','chapters/01_correspondences.tex',
              'records/INVENTORY_AMENDMENTS.jsonl','records/CH01_ADMISSION_STATE.json',
              'records/CH01_IDEA_AND_SUPPLEMENT_DECISIONS.tsv','records/CH01_KNOWN_RESULT_INVENTORY_CENSUS.tsv',
              'records/ODD_SHIFT_TRACE_INDEX_UPDATE.tsv']
    plan = {
      'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'authority':'Explicit parent instruction to admit the supplemental decisions; masters held stable for checkpoint until continuation signal.',
      'input_sha256':{p:sha(BASE/p) for p in inputs},
      'inventory_fields':fields,'event_fields':event_fields,
      'before_counts':{'inventory_rows':len(original),'events':len(old_events),
                       'inherited_events':sum(e['provenance'].startswith('inherited') for e in old_events),
                       'current_events':sum(e['provenance']=='current run' for e in old_events)},
      'projected_counts':{'inventory_rows':len(rows),'events':len(old_events)+len(added_events),
                          'existing_rows_updated':len(updates),'new_inventory_rows':len(new),
                          'new_known_rows':sum(r['source']=='literature' for r in new),
                          'new_current_statement_rows':sum(r['source']=='paper' for r in new),
                          'new_events':len(added_events)},
      'protected_primary_rows':sorted(protected),
      'protected_primary_core_sha256':digest([{c:before[rid][c] for c in protected_fields} for rid in sorted(protected)]),
      'all_old_events_sha256':digest(old_events),
      'inherited_events_sha256':digest([e for e in old_events if e['provenance'].startswith('inherited')]),
      'index_statement_sha256':digest([(r['source_id'],r['statement']) for r in original if r['source']=='index']),
      'prior_updated_rows':[before[r['row_id']] for r in updates],
      'updated_rows':updates,'new_rows':new,'new_events':added_events,
      'decisions':decision_receipts,'known_decisions':known_receipts,'boundary_updates':boundary_receipts,
      'mathematical_scope':'Admission follows named saved proofs/source checks and root authorization; mechanical inclusion is not a proof check. Later assignments remain pending.',
    }
    PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=2)+'\n')
    write(REC/'CH01_SUPPLEMENT_ROW_UPDATES.tsv',fields,updates)
    write(REC/'CH01_SUPPLEMENT_NEW_ROWS.tsv',fields,new)
    write(REC/'CH01_SUPPLEMENT_NEW_EVENTS.tsv',event_fields,added_events)
    (REC/'CH01_SUPPLEMENT_ADMISSION_PRIOR_ROWS.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in plan['prior_updated_rows']))
    receipt = {'status':'prepared; masters unchanged','plan_sha256':sha(PLAN),
               'before_counts':plan['before_counts'],'projected_counts':plan['projected_counts'],
               'decisions':len(decisions),'known_decisions':len(known),'protected_primary_admissions':len(protected),
               'inherited_events_preserved':True,'index_texts_preserved':8436,
               'no_chapter_edit':True,'apply_requires_frozen_input_hash_match':True}
    RECEIPT.write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))

def apply():
    plan = json.loads(PLAN.read_text())
    for relative, expected in plan['input_sha256'].items():
        assert sha(BASE/relative) == expected, 'Prepared input changed; prepare again: ' + relative
    fields, rows = read(BASE/'INVENTORY.tsv')
    event_fields, events = read(BASE/'CHECK_EVENTS.tsv')
    assert digest(events) == plan['all_old_events_sha256']
    updates = {r['row_id']:r for r in plan['updated_rows']}
    result = [updates.get(r['row_id'],r) for r in rows] + plan['new_rows']
    result_events = events + plan['new_events']
    assert result_events[:len(events)] == events
    assert digest([e for e in result_events if e['provenance'].startswith('inherited')]) == plan['inherited_events_sha256']
    assert digest([(r['source_id'],r['statement']) for r in result if r['source']=='index']) == plan['index_statement_sha256']
    assert len(result)==plan['projected_counts']['inventory_rows']
    assert len({e['event_id'] for e in result_events})==len(result_events)
    # Both files are prepared entirely before either replacement; exclusive ownership was granted by root.
    write(BASE/'INVENTORY.tsv',fields,result)
    write(BASE/'CHECK_EVENTS.tsv',event_fields,result_events)
    assert read(BASE/'INVENTORY.tsv')[1] == result
    assert read(BASE/'CHECK_EVENTS.tsv')[1] == result_events
    amendments = REC/'INVENTORY_AMENDMENTS.jsonl'
    old = amendments.read_text()
    records = []
    for row in plan['updated_rows'] + plan['new_rows']:
        records.append({'row_id':row['row_id'],'set':{k:v for k,v in row.items() if k!='row_id'},
                        'admission_packet':'CH01_SUPPLEMENT_ADMISSION_PLAN',
                        'plan_sha256':sha(PLAN)})
    amendments.write_text(old + ('' if not old or old.endswith('\n') else '\n')
                          + ''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records))
    state_path = REC/'CH01_ADMISSION_STATE.json'
    state = json.loads(state_path.read_text())
    state['inventory_rows'] = len(result)
    state['current_events'] = sum(e['provenance']=='current run' for e in result_events)
    state['inherited_events_retained'] = sum(e['provenance'].startswith('inherited') for e in result_events)
    state['primary_packet_admissions_retained'] = 126
    state['supplement_decisions_applied'] = len(plan['decisions'])
    state['known_result_decisions_applied'] = len(plan['known_decisions'])
    state['supplement_new_literature_rows'] = plan['projected_counts']['new_known_rows']
    state['supplement_new_current_statement_rows'] = plan['projected_counts']['new_current_statement_rows']
    state['supplement_index_destinations'] = sorted(INDEX_PLACED)
    state['explicit_index_decisions'] = len(set(plan['protected_primary_rows']) | INDEX_PLACED)
    state['chapter_admission'] = 'Primary and supplemental source/mathematical placements recorded at their explicit scopes; later-chapter mathematics remains pending; root owns final checkpoint/build admission.'
    state_path.write_text(json.dumps(state,indent=2)+'\n')
    receipt = {'status':'applied','applied_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'plan_sha256':sha(PLAN),'before_counts':plan['before_counts'],'after_counts':plan['projected_counts'],
      'all_prior_events_preserved_in_order':True,'inherited_events_preserved':state['inherited_events_retained'],
      'all_index_source_texts_preserved':8436,'protected_primary_core_preserved':126,
      'supplement_decisions':len(plan['decisions']),'known_result_decisions':len(plan['known_decisions']),
      'source_scope_boundary_updates':len(plan['boundary_updates']),
      'new_index_destinations':sorted(INDEX_PLACED),'later_rows_not_mathematically_promoted':True,
      'no_chapter_edit':sha(BASE/'chapters/01_correspondences.tex')==plan['input_sha256']['chapters/01_correspondences.tex'],
      'output_sha256':{p:sha(BASE/p) for p in ['INVENTORY.tsv','CHECK_EVENTS.tsv','records/INVENTORY_AMENDMENTS.jsonl','records/CH01_ADMISSION_STATE.json']}}
    RECEIPT.write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true',help='apply an existing frozen plan; otherwise prepare only')
    arguments = parser.parse_args()
    apply() if arguments.apply else prepare()
