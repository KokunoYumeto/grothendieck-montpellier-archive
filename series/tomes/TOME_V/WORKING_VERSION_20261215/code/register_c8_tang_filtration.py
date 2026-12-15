"""Register the checked Tang intermediate-step finding once, without a build."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import io
import json
import re

B = Path('/workspace/scratch/296bc080f52a')
R = B / 'work/TOME_V'
W = R / 'records/work_in_progress'
now = datetime.now(timezone.utc).isoformat()
credit = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8'
prop = 'prop:tang-filtration-kernel-sequence'
example = 'ex:tang-hodge-projector-infinite-frobenius'
finding_label = 'source-finding:110'
appendix_name = 'chapters/appendix_source_findings.tex'
chapter_name = 'chapters/04_period_comparison.tex'
staged = {}
tables = {}

def sha_bytes(value):
    return hashlib.sha256(value).hexdigest()

def sha(path):
    return sha_bytes(path.read_bytes())

def read_table(name):
    if name not in tables:
        with (R / name).open(newline='') as handle:
            reader = csv.DictReader(handle, delimiter='\t')
            tables[name] = (reader.fieldnames, list(reader))
    return tables[name]

def add(name, data, key):
    fields, rows = read_table(name)
    assert not any(row[key] == data[key] for row in rows), (name, data[key])
    rows.append({field: data.get(field, '') for field in fields})

def put_text(path, text):
    staged[path] = text.encode()

def append_text(path, text):
    previous = staged.get(path, path.read_bytes())
    staged[path] = previous + text.encode()

source = B / 'agent_work/tang_filtration_source_finding.tex'
bib_source = B / 'agent_work/tang_filtration_bibliography_additions.bib'
assert sha(source) == '074778fc9070aacb5fa9319882b55a1a7e53855e9d6618e95ad5abbd945242df'
assert sha(B / 'agent_work/tang_filtration_root_counterexample.md') == 'd806d651337974204dedb8b9a32e2f23619b5e00e72cb7f9f9236f9dcf35e13d'
assert sha(B / 'primary_review_c8/TangCycles2017v3.pdf') == '12bb0ab534c7c0993dea410e0d73d8316cad27921949193227e003021b432e37'
assert len(source.read_text().splitlines()) == 432
raw = source.read_text()
assert '$' not in raw and '\\tag{' not in raw
assert raw.count('\\begin{proof}') == 2
assert raw.count('\\label{' + finding_label + '}') == 1
appendix = R / appendix_name
old_appendix = appendix.read_text()
assert '\\label{' + finding_label + '}' not in old_appendix
for label in [prop, example]:
    assert '\\label{' + label + '}' not in old_appendix
assert not any(row['row_id'] in ['BV-CURRENT-0461', 'BV-CURRENT-0462']
               for row in read_table('INVENTORY.tsv')[1])
assert not any(row['finding_id'] == 'BV-SF-0110'
               for row in read_table('SOURCE_FINDINGS.tsv')[1])
assert not any(row['identifier'] == 'PeriodTangCycles2017v3'
               for row in read_table('LITERATURE.tsv')[1])

fragment = raw
old_exposure = """We performed this review after reading the root worker's
complete counterexample and exact sequence; it is a
post-exposure verification.
We then read the entire target pp.~3--7 and 23, and
viewed native pp.~4, 7, and 23.
The local v3 PDF has 545052 bytes and SHA256
\\texttt{12bb0ab534c7c0993dea410e0d73d8316cad27921949193227e003021b432e37}.
"""
new_exposure = """We record a source-exposed construction by the root worker,
who had received an earlier density-worker alert before
reconstructing the explicit elliptic example.
The checking worker read that complete root note before
verifying the construction and exact sequence.
That worker read the entire target pp.~3--7 and 23,
and viewed native pp.~4, 7, and 23.
The root worker read the complete 432-line publication
fragment, comparison and delivery records, and bibliography
entry; its direct primary reads for this finding were
native pp.~4 and 23 and extracted pp.~3 and 7.
We claim post-exposure verification and record each read
at its actual scope.
The exact source bytes and digest are retained in the
comparison and delivery records.
"""
assert fragment.count(old_exposure) == 1
fragment = fragment.replace(old_exposure, new_exposure, 1)
assert '12bb0ab534c7c0993dea410e0d73d8316cad27921949193227e003021b432e37' not in fragment
put_text(appendix, old_appendix + '\n\n' + fragment + '\n')

chapter = R / chapter_name
chapter_text = chapter.read_text()
anchor = '\\subsection{Absolute Frobenius at one good place}'
assert chapter_text.count(anchor) == 1
bridge = r'''\paragraph{The action on a Hodge quotient.}
For a two-step Hodge filtration \(F\subset H\),
Proposition~\ref{prop:tang-filtration-kernel-sequence}
computes the exact kernel of the action on \(H/F\),
including its quotient by
\(\operatorname{Fil}^1\operatorname{End}(H)\).
The elliptic projector in
Counterexample~\ref{ex:tang-hodge-projector-infinite-frobenius}
has zero quotient action, identity restriction to \(F\),
and infinitely many absolute Frobenius fixities.
Both complete proofs and the scoped finding about Tang's
intermediate inference appear in
Section~\ref{source-finding:110}.
That finding assigns no verdict to the corollary under
its density hypothesis \(\beta>3/4\).

'''
put_text(chapter, chapter_text.replace(anchor, bridge + anchor, 1))

copies = {
    'tang_filtration_root_counterexample.md': 'c8_tang_filtration_root_counterexample.md',
    'tang_filtration_comparison.md': 'c8_tang_filtration_comparison.md',
    'tang_filtration_delivery.json': 'c8_tang_filtration_delivery.json',
    'tang_filtration_source_finding.tex': 'c8_tang_filtration_source_finding_reviewed.tex',
    'tang_filtration_bibliography_additions.bib': 'c8_tang_filtration_bibliography_reviewed.bib',
}
for src, dest in copies.items():
    assert not (W / dest).exists(), dest
    staged[W / dest] = (B / 'agent_work' / src).read_bytes()

root_record = W / 'c8_tang_filtration_root_comparison.md'
assert not root_record.exists()
put_text(root_record, f"""# Tang intermediate-step construction: completed root read and registration

Credit: {credit}.

At {now}, we register the exact-sequence proposition as CURRENT0461, the elliptic counterexample as CURRENT0462, and the scoped source finding as SF110.

The root worker had received an earlier alert from the density worker, then reconstructed the explicit Q(i) elliptic example and its kernel sequence. The reviewer /root/abelian_lift_equivalence read the complete root note first and checked the construction afterwards. This is source-exposed work; no independent-discovery or statement-first claim is made.

Before authorizing this integration, root read the entire 432-line publication, the complete comparison and delivery records, and the pure bibliography entry. Root's direct primary-source reads for this finding are native Tang pages 4 and 23 and extracted pages 3 and 7. The reviewer's direct source reads are the complete extracted pages 3–7 and 23, title/version page, and native pages 4, 7 and 23. We do not assign the reviewer's larger read scope to root.

Both complete proofs, all exact-sequence inverse maps, the projector decomposition, the rational-isogeny inverse, and both-place split-prime Frobenius calculation were checked. Only infinitude is used. The finding refutes the stronger intermediate implication and its passage to Fil1 End; it assigns no verdict to Corollary 5.2.3 under beta greater than three quarters.

The printed source preserves the mathematical text. Its long SHA sentence is replaced by a record reference and the actor-specific provenance is made explicit. The Tang bibliography note is publication metadata only. The original reviewed source, pure bibliography, root note, comparison, and delivery record are copied unchanged beside this record.

We make no new E/A disposition. No build is run by this registration.
""")

fields, events = read_table('CHECK_EVENTS.tsv')
checks = {}
root_outcome = (
    'Root read the entire 432-line publication, complete comparison and delivery records, '
    'and pure Tang bibliography entry before integration. Both proofs and every stated inverse checked. '
    'Direct primary scope: Tang native pp.4,23 and extracted pp.3,7. '
    'Root had an earlier density-worker alert, then reconstructed the explicit example. '
    'No independent-discovery or statement-first claim; no verdict on the full corollary under beta>3/4.'
)
worker_outcome = (
    'Complete post-exposure verification after reading the root counterexample and exact sequence. '
    'Full Tang v3 extracted pp.3–7,23 and native pp.4,7,23 checked; '
    'source End^0 convention, all exact-sequence maps/inverses, Hodge eigenspaces, rational-isogeny inverse, '
    'and fixity at both places above every p=1 mod4 verified. Elementary infinitude only. '
    'Author-hosted proof retains the assessed passage; no official correction located in the scoped checks. '
    'No density-worker derivation read; no independent claim; no full-corollary verdict.'
)
for label in [prop, example]:
    for actor, outcome in [('/root', root_outcome), ('/root/abelian_lift_equivalence', worker_outcome)]:
        event = dict(statement_id=label, date=now, who=credit + '; ' + actor,
                     type='targeted proof check', outcome=outcome)
        events.append(event)
        checks.setdefault(label, []).append(dict(event, record_at=f'CHECK_EVENTS.tsv:{len(events)+1}'))
event = dict(
    statement_id=finding_label, date=now,
    who=credit + '; /root; /root/abelian_lift_equivalence',
    type="refuted, with the refined statement's id",
    outcome='Tang v3 Corollary5.2.3 proofp23: the stronger infinitude-plus-algebraic-quotient implication '
            'and the passage from equal quotient actions to Fil1 End are refuted by '
            + example + '. The exact kernel and remaining restriction obstruction are proved in '
            + prop + '. Source scope is the intermediate argument only; no verdict on Corollary5.2.3 '
            'with beta>3/4. Root and reviewer actual reads and post-exposure provenance are retained.'
)
events.append(event)
checks[finding_label] = [dict(event, record_at=f'CHECK_EVENTS.tsv:{len(events)+1}')]

humans = ('Yunqing Tang for the assessed source; James S. Milne and '
          'Pierre Berthelot–William Messing for the cited established inputs')
locators = ('Tang arXiv:1510.01357v3 (5 October 2017), notation pp.3–4, '
            'Definition2.1.1 and Lemma2.1.3 pp.4–5, Definition2.3.1 and Theorem2.3.3 p.7, '
            'complete Corollary5.2.3 proof and context p.23; '
            'Milne2008 I Remark8.6 p.36; Berthelot–Messing1979 §3 Proposition2 p.27. '
            'Root actual Tang native4,23 and extracted3,7; reviewer full extracted3–7,23 and native4,7,23.')
reasons = {
    prop: 'The quotient-action kernel consists of maps with image in F. Restriction to F has kernel '
          'Hom(H/F,F), precisely Fil1 End. Factorization, section, direct-sum coordinate inverses, and '
          'the complement-independent quotient inverse are all printed and proved.',
    example: 'For E:y^2=x^3-x over Q(i), e=(a^*+iI)/(2i) has zero quotient action and identity '
             'restriction to F. It is fixed at both places above every p=1 mod4, with elementary infinitude proved. '
             'Its rank one excludes the image of every nonzero rational geometric endomorphism, '
             'whose cohomology action has an explicit inverse. The exact restriction obstruction excludes Fil1 End. '
             'No density greater than three quarters or full-corollary counterexample is claimed.'
}
receipts = ('records/work_in_progress/c8_tang_filtration_root_comparison.md; '
            'records/work_in_progress/c8_tang_filtration_comparison.md; '
            'records/work_in_progress/c8_tang_filtration_delivery.json')
for number, label, env in [(461, prop, 'proposition'), (462, example, 'counterexample')]:
    begin = fragment.index('\\begin{' + env + '}')
    end = fragment.index('\\end{' + env + '}', begin) + len('\\end{' + env + '}')
    statement = fragment[begin:end]
    add('INVENTORY.tsv', dict(
        row_id=f'BV-CURRENT-{number:04d}', source='paper', source_id=label, kind=env,
        statement=statement, place=appendix_name, printed_label=label, status='proved',
        checks=json.dumps(checks[label], ensure_ascii=False),
        credited_to=humans + '; construction and checks: ' + credit,
        reason=reasons[label], assessment_state='assessed',
        current_statement_ids=f'BV-CURRENT-{number:04d}', source_record_refs=receipts,
        assessment_note='Complete source-exposed construction and post-exposure check. '
                        'No new original E/A disposition or inherited worklist decision. '
                        'No independent-discovery claim; no verdict on the corollary under beta>3/4.'
    ), 'row_id')
    add('PROVENANCE_ACCESS.tsv', dict(
        statement_id=label, tier='d',
        origin='Root construction after an earlier density-worker alert; full reviewer check after root-note exposure. '
               'Human primary inputs and the exact source claim are explicitly credited.',
        statement_faithfulness=reasons[label],
        formal_or_ai_check='; '.join(x['record_at'] for x in checks[label]),
        human_expert_review='None newly recorded.', source_locators=locators,
        page='Awaiting next matching build.'
    ), 'statement_id')
    add('PROVENANCE.tsv', dict(
        statement=label, role='uses', names=humans,
        sources='PeriodTangCycles2017v3; PeriodMilneAV2008; PeriodBerthelotMessingCrystalline1979',
        locators=locators,
        new_and_whose='Exact construction by ' + credit + ' /root after prior alert; '
                     'complete check by /root/abelian_lift_equivalence after exposure. No independence claim.',
        read=receipts, checked_by=credit + '; /root; /root/abelian_lift_equivalence', checked_at=now
    ), 'statement')

add('SOURCE_FINDINGS.tsv', dict(
    finding_id='BV-SF-0110', finding_key='TANG-HODGE-QUOTIENT-END-FILTRATION',
    source='Yunqing Tang, Cycles in the de Rham cohomology of abelian varieties over number fields',
    source_version='arXiv:1510.01357v3, 5 October 2017; 26-page PDF, 545052 bytes; '
                   'SHA256 12bb0ab534c7c0993dea410e0d73d8316cad27921949193227e003021b432e37',
    bibliography_key_or_inline_id='PeriodTangCycles2017v3',
    exact_source_locator='Corollary5.2.3 proof p.23, first intermediate assertion and the step '
                         'from equal quotient actions to Fil1 End; notation/definitions pp.3–7.',
    source_claim_in_its_notation='The proof proposes that infinitely many fixed crystalline Frobenii '
                                'and algebraicity of bar(s) suffice for algebraicity of s; after choosing '
                                'algebraic t with bar(t)=bar(s), it asserts s-t belongs to Fil1 End.',
    finding_kind='False stronger intermediate implication and false filtration inference; '
                 'explicit elliptic counterexample and exact kernel sequence.',
    exact_evidence=reasons[example],
    corrected_statement_or_repair=reasons[prop],
    surviving_source_results='No verdict is assigned to Corollary5.2.3 under its actual weighted-density '
                             'hypothesis beta>3/4. No replacement proof of that corollary is claimed.',
    printed_source_path=appendix_name, printed_anchor=finding_label,
    review_group='C8 Tang intermediate quotient-filtration verification',
    finding_specific_check_limits='Root whole 432-line publication, all comparison/delivery records and bib read; '
                                  'reviewer complete proof and source-context check after root-note exposure. '
                                  'All exact inverses and split-place Frobenius fixities proved. '
                                  'Infinitude only; no full-corollary or publisher-typeset verdict.',
    root_resolution_needed='No outstanding step in this scoped intermediate-assertion finding.',
    printed_source_sha256=sha_bytes(staged[appendix]),
    printed_location_basis='Integrated source; next matching AUX binding pending.',
    registration_status='registered; printed; matching build pending',
    check_event_refs='; '.join(x['record_at'] for x in checks[finding_label]),
    review_receipt_refs=receipts,
    worker_and_check_limits=credit + '; /root; /root/abelian_lift_equivalence. '
                            'Root received an earlier alert and reconstructed the example; '
                            'reviewer checked after reading root note. No independence or human-expert claim.',
    bibliography_binding_refs='PeriodTangCycles2017v3; PeriodMilneAV2008; PeriodBerthelotMessingCrystalline1979'
), 'finding_id')

bib = R / 'TOME_references.bib'
entry = bib_source.read_text()
old_note = 'Version 3, dated 5 October 2017; cited page numbers refer to the 26-page arXiv manuscript'
assert entry.count(old_note) == 1
entry = entry.replace(old_note, 'Version 3, dated 5 October 2017', 1)
assert '{PeriodTangCycles2017v3,' not in bib.read_text()
append_text(bib, '\n' + entry)
add('LITERATURE.tsv', dict(
    identifier='PeriodTangCycles2017v3', authors='Yunqing Tang',
    title='Cycles in the de Rham cohomology of abelian varieties over number fields',
    date='5 October 2017, arXiv version3',
    used_for='Source finding110: intermediate infinitude-plus-quotient assertion and Fil1 End inference '
             'in Corollary5.2.3 proof. Exact kernel sequence and actual elliptic counterexample printed.',
    reading_scope=credit + '; root direct native4,23 and extracted3,7; '
                  'reviewer complete extracted3–7,23 and native4,7,23, after root-note exposure. '
                  'Root whole432-line publication and all comparison/delivery/bib records read. '
                  'Author-hosted p.23 proof retains passage; scoped official correction search found none. '
                  'Publisher landing metadata checked, typeset body not compared. No full-corollary verdict.',
    address='https://arxiv.org/abs/1510.01357v3',
    local_source_sha256='12bb0ab534c7c0993dea410e0d73d8316cad27921949193227e003021b432e37'
), 'identifier')
add('GLOSSARY.tsv', dict(
    french="noyau de l'action sur le quotient de Hodge",
    english='kernel of the action on the Hodge quotient',
    notation=r'\(\ker\rho/\operatorname{Fil}^1\operatorname{End}(H)\simeq\operatorname{End}(F)\)',
    meaning='For a two-step Hodge filtration, the quotient-action kernel consists of maps into F. '
            'Its restriction to F measures precisely the obstruction to the first positive End filtration.',
    defined_tome=prop,
    notes='The exact sequence, factorization inverse, splitting, and complement-independent quotient inverse are printed.'
), 'english')

append_text(R / 'NEW_FINDINGS.md', '\n\n## Tang quotient-filtration step — ' + now + '\n\n'
            'CURRENT0461 proves the full kernel sequence with every inverse; CURRENT0462 is the explicit '
            'Q(i) elliptic Hodge projector fixed at both places above every prime1mod4. '
            'Source finding110 refutes only the stronger intermediate assertion and Fil1 End inference '
            'in the inspected v3 proof. We give no verdict on the corollary with beta>3/4. '
            'The construction and its check are source-exposed; no new original E/A disposition is made.\n')
append_text(R / 'PROGRESS_LEDGER.md', '\n\n## Tang intermediate-step correction printed — ' + now + '\n\n'
            'CURRENT0461–0462 and source-finding110 are integrated with both complete proofs, actor-specific '
            'source reads, root whole-read event and post-exposure verification. '
            'The 18 original C8 decisions remain unchanged. No build is run by this registration.\n')
tome = R / 'TOME.tex'
tome_text = tome.read_text()
tome_anchor = 'source finding~\\ref{source-finding:109}.\n\\end{enumerate}'
assert tome_text.count(tome_anchor) == 1
tome_replacement = r'''source finding~\ref{source-finding:109}.
\item We compute the exact kernel of the action on a Hodge quotient
and construct an elliptic projector over \(\mathbf Q(i)\) with
zero quotient action and infinitely many fixed absolute Frobenii.
This refutes the stronger intermediate assertion and filtration
inference in the inspected Tang proof;
Proposition~\ref{prop:tang-filtration-kernel-sequence},
Counterexample~\ref{ex:tang-hodge-projector-infinite-frobenius},
and source finding~\ref{source-finding:110}.
The finding assigns no verdict to the corollary with \(\beta>3/4\).
\end{enumerate}'''
put_text(tome, tome_text.replace(tome_anchor, tome_replacement, 1))
plan = R / 'PLAN_OF_TOME.tex'
plan_text = plan.read_text()
plan_anchor = 'The appendix gives each source statement, its exact evidence and repair, its surviving conclusions and its recorded checks;'
assert plan_text.count(plan_anchor) == 1
plan_text = plan_text.replace(plan_anchor, 'The appendix gives each source statement, its exact evidence and repair, its surviving conclusions and its recorded checks. '
                             'The exact Hodge-quotient kernel sequence and elliptic projector are printed in finding~\\ref{source-finding:110}, '
                             'whose scope is the intermediate inference in the proof by Tang;', 1)
put_text(plan, plan_text)
append_text(R / 'TOME_PLAN.md', '\n\nThe exact Hodge-quotient kernel and explicit Q(i) projector are printed as '
            'CURRENT0461–0462 in source-finding110. The finding concerns the intermediate infinitude assertion '
            'and Fil1 End inference in Tang v3; the corollary under beta>3/4 is assigned no verdict. '
            'Root construction followed an earlier alert, and the complete check followed root-note exposure.\n')

state_path = W / 'c8_current_state.json'
state = json.loads(state_path.read_text())
old_state = json.loads(state_path.read_text())
original_verdict_digest = sha(R / 'VERDICTS.tsv')
for name in ['INVENTORY', 'CHECK_EVENTS', 'PROVENANCE_ACCESS', 'PROVENANCE',
             'LIBRARY_LINKS', 'VERDICTS', 'SOURCE_FINDINGS', 'LITERATURE']:
    state['counts'][name] = len(read_table(name + '.tsv')[1])
inventory = read_table('INVENTORY.tsv')[1]
state['counts']['blank_status'] = sum(not row['status'].strip() for row in inventory)
state['counts']['current_statements'] = sum(row['row_id'].startswith('BV-CURRENT-') for row in inventory)
state['counts']['bib_entries'] = len(re.findall(rb'@\w+\s*\{', staged[bib]))
state['utc'] = now
state['current_results_added_this_session'] += 2
state['source_findings_added_this_session'] += 1
state['provenance_tiers']['d'] += 2
state['active_work'] = [x for x in state['active_work']
                        if not x.startswith('Complete bounded comparison of Tang')]
state['tang_filtration'] = (
    'CURRENT0461–0462 and SF110 printed after complete root and post-exposure reviewer checks. '
    'Only the intermediate infinitude assertion and Fil1 End inference are assessed; '
    'no full-corollary verdict under beta>3/4. No E/A disposition.'
)
assert state['original_rows_decided_this_session'] == old_state['original_rows_decided_this_session'] == 18
assert state['counts']['VERDICTS'] == old_state['counts']['VERDICTS']
assert state['counts']['blank_status'] == old_state['counts']['blank_status']
assert state['counts']['current_statements'] == 462
assert state['counts']['SOURCE_FINDINGS'] == 110
put_text(state_path, json.dumps(state, ensure_ascii=False, indent=2) + '\n')

for name, (fields, rows) in tables.items():
    if name in ['VERDICTS.tsv', 'LIBRARY_LINKS.tsv']:
        continue
    buffer = io.StringIO(newline='')
    writer = csv.DictWriter(buffer, fieldnames=fields, delimiter='\t')
    writer.writeheader()
    writer.writerows(rows)
    put_text(R / name, buffer.getvalue())

labels = re.findall(r'\\label\{([^}]+)\}', fragment)
assert len(labels) == len(set(labels))
assert not any('\\label{' + label + '}' in old_appendix for label in labels)
assert '\\texttt{12bb0' not in staged[appendix].decode()
assert b'note = {Version 3, dated 5 October 2017}' in staged[bib]
assert '$' not in fragment and '\\tag{' not in fragment
assert (R / 'VERDICTS.tsv') not in staged
before = {str(path.relative_to(R)): sha(path) if path.exists() else None for path in staged}

# Every uniqueness, scope, count, and source assertion above is checked before writing.
for path, data in staged.items():
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.c8_tang.tmp')
    assert not temp.exists()
    temp.write_bytes(data)
    temp.replace(path)
assert sha(R / 'VERDICTS.tsv') == original_verdict_digest
receipt = {
    'utc': now, 'credit': credit, 'script': 'code/register_c8_tang_filtration.py',
    'script_sha256': sha(Path(__file__)),
    'current': ['BV-CURRENT-0461', 'BV-CURRENT-0462'],
    'source_finding': 'BV-SF-0110', 'bibliography_key': 'PeriodTangCycles2017v3',
    'counts': state['counts'], 'glossary_rows': len(read_table('GLOSSARY.tsv')[1]),
    'current_results_added_this_session': state['current_results_added_this_session'],
    'source_findings_added_this_session': state['source_findings_added_this_session'],
    'new_original_EA_dispositions': 0, 'original_rows_decided_this_session': 18,
    'full_corollary_verdict': None, 'independent_discovery_claim': False,
    'build_run': False, 'checks': checks,
    'changed': [{'path': key, 'before_sha256': before[key],
                 'after_sha256': sha(R / key), 'bytes': (R / key).stat().st_size}
                for key in before]
}
receipt_path = W / 'c8_tang_filtration_registration.json'
assert not receipt_path.exists()
receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({
    'utc': now, 'script': str(Path(__file__)), 'script_sha256': receipt['script_sha256'],
    'current': receipt['current'], 'source_finding': receipt['source_finding'],
    'counts': receipt['counts'], 'glossary_rows': receipt['glossary_rows'],
    'new_original_EA_dispositions': 0, 'build_run': False,
    'receipt': str(receipt_path), 'receipt_sha256': sha(receipt_path),
    'appendix_sha256': sha(appendix), 'chapter_sha256': sha(chapter),
    'bib_sha256': sha(bib), 'state_sha256': sha(state_path),
    'check_records': {key: [row['record_at'] for row in value] for key, value in checks.items()}
}, ensure_ascii=False, indent=2))
