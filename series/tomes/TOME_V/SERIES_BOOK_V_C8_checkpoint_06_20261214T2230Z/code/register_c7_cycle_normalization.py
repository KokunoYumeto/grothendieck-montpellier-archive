"""HELD: print/register the whole cycle-normalization proposition once.

Prepared for root; not executed by the preparer.  Root has read the complete
proof, source comparison, controls and additive dimension maps.  This direct
updater preserves all old source fields/events and unrelated chapter text.
It performs no build, checker, control rerun, source-finding edit or save.
"""
from pathlib import Path
import collections, copy, csv, datetime, hashlib, io, json, re

BASE = Path('/workspace/scratch/4aab80735829')
P = BASE / 'SERIES_BOOK_V_C7/TOME_V'
W = 'records/work_in_progress/'
PREFIX = W + 'period_cycle_normalization_'
ACTOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C7'
LABEL, PROOF = 'prop:cycle-normalization', 'proof:cycle-normalization'
EID = 'E:POLISH_TOPOLOGY_PERIODS:' + LABEL
AID = 'weil-additions-proposition-prop-cycle-normalization'
ORIGINALS = ['BV-E-003455', 'BV-A-004520']
CHAPTER = 'chapters/04_period_comparison.tex'
PACKET, WRITER, ROOT = [PREFIX + x for x in
    ['statements_only.md', 'source_proof.tex', 'root_reproof.tex']]
FRAGMENT, COMPARISON, BIB, PROGRAM, CONTROL, SCOPE_NOTE = [PREFIX + x for x in
    ['chapter_fragment_complete.tex', 'source_comparison_complete.md',
     'bibliography_additions_complete.bib', 'controls.py', 'controls.json',
     'dimension_scope_analysis.md']]
CONTROL_UTC = '2026-12-14T13:20:55.373322+00:00'
EXPECTED = {
    PACKET: '305122d594dc25e979d85bfbbfbff98010e1b23d480942456f5d547722a62dcf',
    WRITER: 'c98d7447ad2e98b5e74cf6bb9f120798b5f4cbb733b5a0d49bd4f523fde168e7',
    ROOT: '754857f426368a0114a140cd87a2ce672893bf37dbea7516912fedcf82822edc',
    FRAGMENT: '024f0c18cd1f4626bebed479a1ac94316219b5ab110d7f26f5de0c57d8053249',
    COMPARISON: '10b557cf6e53c318ed706dfe4a77c810c39b23d93f8b99918ce3c2ed22970e89',
    BIB: 'fe1ef27506ba0fbd4c30d4fc148c1293d27cc7c8ad8b7948f512b09b14bb6c50',
    PROGRAM: '752740d2f101a57117ea064242fc81af54729a18d1f36e7eee1f05bb57d7e16c',
    CONTROL: '77601f09685debe9f926c7b3fe3aae6bfe23559d764286a02559bc322f5a669e',
    SCOPE_NOTE: '2fb41b0de8348b9a3930a91bbd17d805987d4a42804884e7e28697087b7475c0',
}
SCOPE = ('Whole literal E003455/A004520: inverse integration takes every '
    'integral codimension-p cycle, including singular supports and signed '
    'multiplicities, to c^{-p} times its residue-normalized de Rham class. '
    'Every proper map between smooth varieties of dimensions d,e has '
    'factor c^{d-e} in every degree, including odd degrees and negative '
    'dimension differences. Every codimension-r correspondence has degree '
    'shift 2(r-d), factor c^{d-r}, and exact cancellation by target twist '
    '(r-d). The cited 0FGS/020C integral-variety convention gives constant '
    'smooth dimension; explicit component maps relate the general scheme '
    'extension without asserting a uniform maximum-dimension formula.')
STEPS = ('Positive normal contours give c^p with the boundary order fixed. '
    'The support-cone chain map has an explicit inverse lifting procedure; '
    'the two mapping-cone sign conventions are related by (a,u)->(a,-u). '
    'Graded Cech/form tensor rebracketing and its multidegree same-sign '
    'inverse precede the exterior-product map. Borel--Moore vanishing in '
    'degrees2p and2p+1 gives both unique extension inverses across singular '
    'supports. The compact logarithmic-minus boundary contraction and '
    'comparison maps supply the full nonproper adjoint scope. Point bases '
    'give the trace factor; the compact pairing gives the signed Gysin '
    'map, and pull/cup/push gives every correspondence factor. The actual '
    'Tate tensor map and its inverse cancel it. Cotangent generic rank, '
    'primitive interpolation idempotents with both inverses, and '
    'restriction/extension by zero recover the exact variety and finite '
    'scalar-restriction scopes. On arbitrary components, alpha_Y f_B = '
    'D_Y f_dR D_X^{-1} alpha_X, D_X=c^{-d_i}; componentwise grading and '
    'Tate maps recover all actual operators.')
DIAGNOSTICS = ('Once-run exact Fraction/Laurent controls:441 projective '
    'product pushforwards,2250 successive projections,1911 correspondence '
    'maps and1911 twisted versions,60 elliptic product maps including '
    '10 nonzero odd maps,4 elliptic diagonal maps,765 signed Tate inverse '
    'checks,50 compact-boundary contraction inverse checks,25 signed '
    'integer cusp cycles, and14 intended failing normalizations. Nested '
    'nonzero/odd counters are not added as independent tests. Negative '
    'controls fail at actual c=2pi i by the displayed modulus/sign '
    'arguments. The additional hand calculation P1 disjoint-union point '
    'proves the component-degree/scalar and maximum-dimension-pairing '
    'claims; it is not represented as a new executable run.')

def require(value, message):
    if not value:
        raise RuntimeError(message)

def sha(name):
    return hashlib.sha256((P / name).read_bytes()).hexdigest()

def read_tsv(name):
    with (P / name).open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        return reader.fieldnames, list(reader)

def encode_tsv(fields, rows, header=True):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
    if header:
        writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()

def row(fields, **values):
    require(set(values) <= set(fields), 'Unexpected register field')
    return dict({key: '' for key in fields}, **values)

def checks(item):
    value = json.loads(item['checks']) if item['checks'] else []
    return value if isinstance(value, list) else [value]

def entry_end(text, opening):
    depth = 1
    for pos in range(opening + 1, len(text)):
        depth += (text[pos] == '{') - (text[pos] == '}')
        if depth == 0:
            return pos
    raise RuntimeError('Unclosed bibliography entry')

def add_bib_field(text, key, field, value):
    match = re.search(r'@[A-Za-z]+\s*\{\s*' + re.escape(key) + r'\s*,', text)
    require(match is not None, 'Missing bibliography key: ' + key)
    end = entry_end(text, text.index('{', match.start()))
    entry = text[match.start():end + 1]
    require(not re.search(r'\b' + re.escape(field) + r'\s*=', entry), 'Duplicate scope field')
    replacement = entry[:-1].rstrip().rstrip(',') + ',\n  ' + field + '={' + value + '}\n}'
    return text[:match.start()] + replacement + text[end + 1:]

def main():
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    for name, digest in EXPECTED.items():
        require(sha(name) == digest, 'Frozen proof/input changed: ' + name)
    names = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'PROVENANCE.tsv',
        'PROVENANCE_ACCESS.tsv', 'VERDICTS.tsv', 'LIBRARY_LINKS.tsv',
        'QUESTIONS.tsv', 'GLOSSARY.tsv']
    tables = {name: read_tsv(name) for name in names}
    ih, inv = tables['INVENTORY.tsv']; eh, events = tables['CHECK_EVENTS.tsv']
    ph, prov = tables['PROVENANCE.tsv']; ah, access = tables['PROVENANCE_ACCESS.tsv']
    vh, verdicts = tables['VERDICTS.tsv']; lh, links = tables['LIBRARY_LINKS.tsv']
    qh, questions = tables['QUESTIONS.tsv']; gh, glossary = tables['GLOSSARY.tsv']
    _, findings = read_tsv('SOURCE_FINDINGS.tsv')
    require((len(inv), sum(not r['status'].strip() for r in inv),
        sum(r['row_id'].startswith('BV-CURRENT-') for r in inv), len(events),
        len(links), len(verdicts), len(findings), len(access), len(prov)) ==
        (5597, 4635, 446, 1945, 311, 275, 101, 447, 801), 'Canonical baseline changed')
    old_tables = copy.deepcopy(tables)
    old_by = {r['row_id']: r for r in old_tables['INVENTORY.tsv'][1]}
    by = {r['row_id']: r for r in inv}
    require('BV-CURRENT-0447' not in by, 'Already registered')
    for oid, sid in zip(ORIGINALS, [EID, AID]):
        require(not by[oid]['status'].strip() and by[oid]['source_id'] == sid
            and by[oid]['source_core_eid'] == EID, 'Original identity/scope changed')
    require(not any(r['statement'] == LABEL for r in prov), 'Duplicate provenance')
    require(not any(r['statement_id'] == LABEL for r in access), 'Duplicate access')
    require(not any(r['item'] == EID for r in verdicts), 'Duplicate verdict')
    require(not any(r['eid'] == EID for r in links), 'Duplicate library link')
    worklist = BASE / ('reference_inputs/tome_v_original/stratified/'
        'VOL_IV_A_STRATIFIED__supplement_2026-12-03_2023UTC/WORKLIST.tsv')
    with worklist.open(newline='') as stream:
        unit = {r['unit']: r for r in csv.DictReader(stream, delimiter='\t')}['U01214']
    require(unit['item'] == EID and unit['batch'] == 'B013'
        and unit['kind'] == 'proposition' and unit['subject'] == LABEL
        and unit['source_locator'] == 'papers/03_periods/main.tex:3093-3108'
        and not unit['additional_locator'] and unit['first_stage_destination'] == 'III.A'
        and unit['first_stage_reason'] == 'Period transcendence and algebraic cycles.', 'WORKLIST mismatch')
    with (BASE / 'reference_inputs/tome_v_original/index/LIBRARY.tsv').open(newline='') as stream:
        library = [r for r in csv.DictReader(stream, delimiter='\t') if r['eid'] == EID]
    require(len(library) == 1 and library[0]['library_number'] == '400.60'
        and library[0]['as_tag'] == '02E8' and not library[0]['survivor'], 'Library identity mismatch')
    control = json.loads((P / CONTROL).read_text())
    require(control['completed_utc'] == CONTROL_UTC and control['script_sha256'] == EXPECTED[PROGRAM]
        and control['status'] == 'PASS' and len(control['negative_controls']) == 14, 'Control receipt mismatch')
    require(control['positive_counts']['projective_correspondence_maps'] == 1911
        and control['positive_counts']['successive_projection_maps'] == 2250
        and control['positive_counts']['tate_inverse_and_cancellation_checks'] == 765, 'Control counts changed')
    textfiles = [CHAPTER, 'TOME_references.bib', 'PROGRESS_LEDGER.md', 'REPORT.md',
        'OPEN_DECISIONS.md', 'DECISIVE_STEPS.md', 'SOURCE_FINDINGS.tsv']
    before = {name: (P / name).read_bytes() for name in names + textfiles}
    chapter = before[CHAPTER].decode(); fragment = (P / FRAGMENT).read_text()
    require(len(fragment.splitlines()) == 759, 'Complete fragment length changed')
    require(not re.search(r'\\(?:paragraph|subsubsection)\*?\{', fragment), 'Unexpected internal heading')
    require(not any(ord(c) < 32 and c not in '\n\t' for c in fragment), 'Control byte')
    labels = re.findall(r'\\label\{([^}]+)\}', fragment)
    require(len(labels) == len(set(labels)) and not set(labels) & set(re.findall(r'\\label\{([^}]+)\}', chapter)), 'Duplicate labels')
    marker = r'\section{Exact relationships with the human literature}'
    require(chapter.count(marker) == 1, 'Insertion marker mismatch')
    inserted = fragment.rstrip() + '\n\n'
    chapter = chapter.replace(marker, inserted + marker)
    require(chapter.replace(inserted + marker, marker, 1).encode() == before[CHAPTER], 'Unrelated chapter text changed')
    envs = [m for m in re.finditer(r'\\begin\{proposition\}.*?\\end\{proposition\}', chapter, re.S)
        if '\\label{' + LABEL + '}' in m.group()]
    require(len(envs) == 1, 'Literal current statement absent')
    env = envs[0]
    require(' '.join(env.group().split()) == ' '.join(by[ORIGINALS[0]]['source_statement'].split()), 'Literal E statement altered')
    bib = before['TOME_references.bib'].decode(); additions = (P / BIB).read_text()
    for match in re.finditer(r'(?m)^@[A-Za-z]+\s*\{\s*([^,]+),', additions):
        key = match.group(1).strip()
        require(not re.search(r'@[A-Za-z]+\s*\{\s*' + re.escape(key) + r'\s*,', bib), 'New bibliography key already present: ' + key)
        end = entry_end(additions, additions.index('{', match.start()))
        bib += '\n\n' + additions[match.start():end + 1] + '\n'
    active_key = None; field = None; pieces = []
    for line in additions.splitlines():
        heading = re.match(r'% (?:APPEND to|ADDITIONAL append-only field to) ([A-Za-z0-9]+)', line)
        if heading:
            active_key = heading.group(1)
        start = re.match(r'% (c7_[A-Za-z0-9_]+)=\{(.*)', line)
        if start:
            field, pieces = start.group(1), [start.group(2)]
        elif field and line.startswith('%'):
            pieces.append(line[1:].strip())
        if field and pieces[-1].endswith('}'):
            value = ' '.join(pieces)[:-1]
            require(active_key is not None, 'Unbound bibliography scope')
            bib = add_bib_field(bib, active_key, field, value)
            field, pieces = None, []
    require(field is None, 'Unfinished bibliography scope')
    bib = add_bib_field(bib, 'Stacks', 'c7_cycle_root_component_read_20261214',
        'Verified: after the full additive scope proof was frozen, root read all179 fragment lines and172 analysis lines, checked the exact complete-fragment diff and preserved comparison, and additionally read saved weil.tex145--206 and2350--2445 in full. Earlier official0FGS and020C reading and all earlier bounded source scopes remain separately recorded. No control rerun or whole-chapter read claim.')

    def event(sid, who, kind, outcome, date=None):
        require(kind in {'targeted proof check', 'independent re-proof', 'computation or formal certificate', 'used and rechecked in this run'}, 'Unexpected check type')
        item = dict(statement_id=sid, date=date or now, who=ACTOR + '; ' + who, type=kind, outcome=outcome)
        events.append(item)
        return dict(item, record_at='CHECK_EVENTS.tsv:' + str(len(events) + 1))

    evs = [
        event(LABEL, '/root/q7_statement_reproof', 'targeted proof check',
            'Complete source-exposed590-line derivation ' + WRITER + ' SHA256' + sha(WRITER)
            + ', frozen13:21:46.665452UTC. Full165-line packet preceded original E proof3109--3122 and actualA477 access. Root detailed13:10:42 map/control outline was received before writer freeze; full root310 was opened only afterward. No statement-only independence claimed for this writer or its controls. ' + STEPS.split('Cotangent generic rank,', 1)[0], '2026-12-14T13:21:46.665452+00:00'),
        event(LABEL, '/root', 'independent re-proof',
            'Complete310-line root reconstruction ' + ROOT + ' SHA256' + sha(ROOT)
            + ', frozen13:10:42.030952UTC after full165-line literal packet and named inputs, before original or writer target-proof access. Earlier checked cycle/Gysin exposure is retained. Full fixed-dimension and compact-support derivation, integral singular extension and actual tensor maps. ' + 'The additional convention/component expansion belongs to the later joint check.', '2026-12-14T13:10:42.030952+00:00'),
        event(LABEL, '/root; /root/q7_statement_reproof', 'targeted proof check',
            'After their freezes, complete root310/writer590, originalE3093--3122, wholeA477, program270/result222, comparison328 and fragment580 were read. Root then read all179 additive dimension lines and172 analysis lines, the exact revised diff,35 additional bib lines and full scope receipt; full comparison504 preserves all328 previous lines. Final759-line print copy ' + FRAGMENT + ' SHA256' + sha(FRAGMENT)
            + '; complete comparison ' + COMPARISON + ' SHA256' + sha(COMPARISON)
            + '. The actual root outline exposure, Koszul rebracketing correction and joint post-freeze convention clarification are explicit. Root also read local weil145--206,2350--2445 in full after the official0FGS/020C inputs. All clauses and maps agree; no source finding.'),
        event(LABEL, '/root/q7_statement_reproof; root full program/result review', 'computation or formal certificate',
            'Actual once-run controls ' + PROGRAM + ' SHA256' + sha(PROGRAM) + '; result ' + CONTROL + ' SHA256' + sha(CONTROL) + '. ' + DIAGNOSTICS.split('The additional hand calculation', 1)[0] + ' No rerun during registration. The subsequent hand component calculation belongs to the later targeted comparison event, not this executable run.', CONTROL_UTC)]
    refs = '; '.join(x['record_at'] for x in evs)
    credit = ('Whole supplied AI source/integration C3EllipticOriginal2026AI and C6AGFinal2026, actualA477; U01214/B013; Library400.60 with original tag02E8 preserved. Human primary inputs Alexander Grothendieck, Robin Hartshorne, Pierre Deligne and the Stacks Project at exactly recorded bounded scopes. Complete separately frozen root reconstruction, source-exposed writer reconstruction, and post-freeze full comparison by ' + ACTOR + '; /root; /root/q7_statement_reproof. Historical checks preserved; no human expert review recorded.')
    inv.append(row(ih, row_id='BV-CURRENT-0447', source='paper', source_id=LABEL,
        kind='proposition', statement=env.group(), place=CHAPTER, printed_label=LABEL,
        status='proved', checks=json.dumps(evs, ensure_ascii=False), credited_to=credit,
        reason=LABEL + ': ' + SCOPE, assessment_state='whole source assertion proved and printed; next matching build pending',
        source_statement=env.group(), source_statement_at=CHAPTER + ':' + str(chapter[:env.start()].count('\n') + 1),
        source_proof_at=CHAPTER + '#' + PROOF, source_label=LABEL, source_credit=credit,
        current_statement_ids=json.dumps([LABEL]), assessment_note=SCOPE + ' ' + COMPARISON))
    prov.append(row(ph, statement=LABEL, role='statement and method', names='Supplied AI authors/integrators; Alexander Grothendieck; Robin Hartshorne; Pierre Deligne; Stacks Project; ' + ACTOR,
        sources='C3EllipticOriginal2026AI; C6AGFinal2026; PeriodGrothendieckDeRham1966; PeriodHartshorneDeRham1975; PeriodDeligneHodgeII1971; Stacks',
        locators='Original3093--3122; actualA477; U01214/B013; Library400.60; ' + COMPARISON,
        new_and_whose=credit + ' ' + STEPS + ' ' + DIAGNOSTICS, read=refs,
        checked_by=ACTOR + '; /root; /root/q7_statement_reproof', checked_at=now))
    access.append(row(ah, statement_id=LABEL, tier='d',
        origin='Whole supplied-AI-source assertion; separately frozen root reconstruction, source-exposed writer proof and explicit post-freeze scope comparison.',
        statement_faithfulness=SCOPE, formal_or_ai_check=refs, human_expert_review='None recorded.',
        source_locators='Complete E/A target proofs; exact bounded Grothendieck/Hartshorne/Deligne native pages and Stacks definitions/formulas; ' + COMPARISON,
        page='New full proposition; next matching AUX/page binding pending.'))
    for oid in ORIGINALS:
        item = by[oid]
        ev = event(oid, '/root; /root/q7_statement_reproof', 'used and rechecked in this run',
            oid + ' whole literal statement/proof compared with ' + LABEL + '. ' + SCOPE + ' Every original source field, locator, identity, record and historical check is preserved. ' + refs)
        item.update(statement=env.group(), place=CHAPTER, printed_label=LABEL, status='proved',
            checks=json.dumps(checks(item) + [ev], ensure_ascii=False), credited_to=credit,
            reason=oid + ': ' + SCOPE, assessment_state='whole source assertion proved and printed',
            current_statement_ids=json.dumps([LABEL]), assessment_note=SCOPE + ' ' + COMPARISON)
    verdicts.append(row(vh, unit='U01214', item=EID, statement=env.group(), verdict='IN_PAPER',
        paper='TOME_V', label=LABEL, reason='BV-E-003455: ' + SCOPE,
        source_opened='Complete E3093--3122 and whole actualA477; ' + COMPARISON, check=refs))
    links.append(row(lh, eid=EID, library_number='400.60', tome='TOME_V', label=LABEL,
        theorem_number='matching build pending', page='matching build pending'))
    er = [r for r in inv if r['row_id'].startswith('BV-E-') and 'papers/03_periods/main.tex' in r['source_statement_at']]
    eids = {r['source_id'] for r in er}
    ar = [r for r in inv if r['row_id'].startswith('BV-A-') and r['source_id'] in eids]
    ec = dict(collections.Counter(r['status'] or 'blank' for r in er)); ac = dict(collections.Counter(r['status'] or 'blank' for r in ar))
    require(len(er) == 65 and len(ar) == 48 and ec == {'blank':26,'proved':37,'known, cited':1,'false as stated':1}
        and ac == {'blank':21,'proved':25,'known, cited':1,'false as stated':1}, 'Exact period census differs')
    for q in questions:
        if q['item'] == '10':
            previous = q['status']
            q['status'] = ('Assessed in part. Current ' + now + ':65 exact E originals have26 blank,37 proved,1 known cited,1 false;48 same-ID A companions have21 blank,25 proved,1 known cited,1 false. Different-ID A004520 is also proved in full with E003455: every integral singular-cycle, signed proper-map, correspondence and target Tate normalization is printed, with the exact variety convention and broader component maps. The full integral Q-diagram image equality with {1,c}, actual comparison-point genericity, general non-CM h algebraicity and remaining blank original assertions retain their recorded unresolved scope.')
            q['evidence'] += '; CURRENT0447 settles whole E003455/A004520, U01214/B013 Library400.60; ' + COMPARISON
            q['assessment_state'] += ' Prior current status retained at ' + now + ': ' + previous + ' At ' + now + ': whole cycle normalization printed;65E census' + json.dumps(ec) + ';48same-ID-A census' + json.dumps(ac) + '; different-ID A004520 also proved in full.'
    if not any(r['english'] == 'residue-normalized cycle comparison' for r in glossary):
        glossary.append(row(gh, english='residue-normalized cycle comparison', notation='alpha_X(cl_B z)=(2pi i)^(-p)cl_dR z',
            meaning='Inverse ordinary integration takes integral codimension-p cycle classes to the stated multiple of the residue-normalized de Rham class, with unique extension across singular supports.',
            defined_tome=LABEL, notes='The signed proper-map and correspondence factors follow by actual compact trace and target Tate tensor maps.'))
    mutable = {'statement','place','printed_label','status','checks','credited_to','reason','assessment_state','current_statement_ids','assessment_note'}
    for oid, prior in old_by.items():
        current = by[oid]
        if oid not in ORIGINALS:
            require(current == prior, 'Unrelated inventory row changed: ' + oid)
        else:
            require(all(current[f] == prior[f] for f in ih if f not in mutable), 'Protected source field changed')
            require(checks(current)[:-1] == checks(prior), 'Historical checks changed')
    require((len(inv),sum(not r['status'].strip() for r in inv),len(events),len(links),len(verdicts),len(findings),len(access),len(prov))
        == (5598,4633,1951,312,276,101,448,802), 'Registration delta differs')
    require(sum(r['row_id'].startswith('BV-CURRENT-') for r in inv) == 447
        and not any(r['status'].upper() == 'SCOPED' for r in inv)
        and sum(r['status'] == 'documentary record retained' for r in inv) == 5, 'Status counts changed')
    summary = ('Printed CURRENT0447 and settled whole E003455/A004520, U01214/B013 Library400.60. ' + SCOPE + ' ' + STEPS + ' Source-exposed writer590 and separate root310 were fully compared, with the actual prior root outline exposure retained. The final179-line convention/component clarification was completely read after freeze. Inventory5598, blank4633, current447, events1951, links312, verdicts276, SF101, access448, provenance802. CP10 stays immutable; next matching build/page binding pending.')
    staged = {CHAPTER:chapter.encode(), 'TOME_references.bib':bib.encode()}
    append_only = {'CHECK_EVENTS.tsv','PROVENANCE.tsv','PROVENANCE_ACCESS.tsv','VERDICTS.tsv','LIBRARY_LINKS.tsv'}
    for name,(fields,values) in tables.items():
        old_values = old_tables[name][1]
        if name in append_only:
            require(values[:len(old_values)] == old_values, 'Old register records changed: ' + name)
            require(before[name].endswith(b'\n'), 'Register lacks final newline')
            staged[name] = before[name] + encode_tsv(fields, values[len(old_values):], False)
        else:
            staged[name] = encode_tsv(fields, values)
    for name in ['PROGRESS_LEDGER.md','REPORT.md','OPEN_DECISIONS.md']:
        staged[name] = before[name] + ('\n\n## ' + now + ' — Whole cycle and Gysin normalization\n\n' + summary + '\n').encode()
    require('CURRENT0447' not in before['DECISIVE_STEPS.md'].decode(), 'Decisive entry already exists')
    staged['DECISIVE_STEPS.md'] = before['DECISIVE_STEPS.md'] + ('\n\n## Cycle normalization — ' + now + '\n\nCURRENT0447. ' + STEPS + '\n\nPositive and failing controls: ' + DIAGNOSTICS + '\n\nActual program/result ' + CONTROL_UTC + '; program SHA256' + sha(PROGRAM) + '; result SHA256' + sha(CONTROL) + '. Full proof and exact component comparison printed.\n').encode()
    require('SOURCE_FINDINGS.tsv' not in staged, 'Source findings must remain unchanged')
    for name,content in before.items():
        require((P/name).read_bytes() == content, 'Concurrent canonical mutation: ' + name)
    for name,digest in EXPECTED.items():
        require(sha(name) == digest, 'Concurrent frozen input mutation')
    for name,content in staged.items():
        (P/name).write_bytes(content)
    print(json.dumps(dict(at=now,inventory=len(inv),blank=4633,current=447,events=len(events),
        links=len(links),verdicts=len(verdicts),findings=len(findings),access=len(access),provenance=len(prov),
        period_E=ec,period_sameid_A=ac,chapter_sha256=sha(CHAPTER),fragment_sha256=sha(FRAGMENT),
        build='not run; next matching build pending')))

if __name__ == '__main__':
    main()
