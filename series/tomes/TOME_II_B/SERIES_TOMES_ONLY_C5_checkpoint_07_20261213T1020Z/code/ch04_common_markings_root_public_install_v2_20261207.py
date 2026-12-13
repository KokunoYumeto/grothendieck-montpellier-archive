#!/usr/bin/env python3
"""Install the reviewed common-marking text; keep all metadata admissions pending."""
import copy
import csv
import difflib
import hashlib
import json
import os
from pathlib import Path
import shutil
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
SRC = ROOT.parent / 'offline_exact_20261207/real_model_fresh_reproof/integration_metadata_proposal_v1_20261207'
REC = ROOT / 'records/CH04_COMMON_MARKINGS_ROOT_PUBLIC_INTEGRATION_V2_20261207'
PUBLIC = 'chapters/04_axes_common_real_markings.tex'
MASTER_NAMES = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'LITERATURE.tsv', 'LIBRARY_LINKS.tsv', 'records/INVENTORY_AMENDMENTS.jsonl', 'NEW_FINDINGS.md', 'records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv']


def now():
    return datetime.now(timezone.utc).isoformat()


def fp(path):
    h = hashlib.sha256()
    size = 0
    with path.open('rb') as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
            size += len(chunk)
    return {'bytes': size, 'sha256': h.hexdigest()}


def bytes_id(data):
    return {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


def save(path, value):
    with path.open('x') as f:
        json.dump(value, f, indent=2, ensure_ascii=False)
        f.write('\n')


def read_table(path):
    with path.open(newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        return reader.fieldnames, list(reader)


def write_table(path, fields, rows):
    with path.open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main():
    csv.field_size_limit(3000000)
    assert not REC.exists() and not (ROOT / PUBLIC).exists()
    freeze_path = SRC / 'PACKET_FREEZE.json'
    assert fp(freeze_path)['sha256'] == '454fe9429e16b8be30399fb5edb26aa672669ffe5658c7aca519a8d84b04c867'
    freeze = json.loads(freeze_path.read_text())
    assert len(freeze['files']) == 47
    for name, identity in freeze['files'].items():
        assert '..' not in Path(name).parts and fp(SRC / name) == identity
    proposal = SRC / 'proposal'
    spec = json.loads((proposal / 'FINAL_APPLICATION_SPEC.json').read_text())
    for name, identity in spec['baseline_fingerprints'].items():
        assert fp(ROOT / name) == identity, name
    operations = json.loads((proposal / 'PUBLIC_SOURCE_OPERATIONS.json').read_text())['operations']
    assert len(operations) == 6
    bindings = json.loads((proposal / 'EXACT_STATEMENT_BINDINGS.json').read_text())
    text = (proposal / 'public/chapters/04_axes_common_real_markings.tex').read_text()
    original_text = text
    for row in bindings.values():
        assert text.count(row['literal']) == 1
    link_moves = {
        'criterion': 'axesmarkedmodelresultlink',
        'convex_rank_one': 'axesconvexrankoneresultlink',
    }
    for role, macro in link_moves.items():
        old_after = '\\noindent\\' + macro + '\\par\n'
        anchor = '\\label{' + bindings[role]['label'] + '}\n'
        inserted = '\\' + macro + '{}\n'
        assert text.count(old_after) == 1 and text.count(anchor) == 1
        text = text.replace(old_after, '').replace(anchor, anchor + inserted)
        old_literal = bindings[role]['literal']
        new_literal = old_literal.replace(anchor, anchor + inserted)
        assert new_literal.replace(inserted, '') == old_literal
        bindings[role]['literal'] = new_literal
        bindings[role]['same_bytes_as_frozen_v1'] = False
        bindings[role]['mathematical_wording_unchanged_after_removing_link_macro'] = True
        bindings[role]['frozen_v1_statement_identity'] = bindings[role]['statement_file']
        bindings[role]['statement_file'] = {'path': 'statements/' + role + '.tex', **bytes_id(new_literal.encode())}
    for row in bindings.values():
        assert text.count(row['literal']) == 1
    allowed = {PUBLIC, 'chapters/04_standard_conjectures.tex', 'tools/resultslinks.sty', 'TOME_references.bib'}
    assert {op['path'] for op in operations} == allowed
    staged = {name: (ROOT / name).read_bytes() for name in allowed if name != PUBLIC}
    staged[PUBLIC] = text.encode()
    for op in operations:
        if op['kind'] == 'create':
            assert op['path'] == PUBLIC
            continue
        value = staged[op['path']].decode()
        if op['kind'] == 'replace_exact_once':
            assert value.count(op['before']) == 1
            value = value.replace(op['before'], op['after'])
        elif op['kind'] == 'append':
            assert op['addition'] not in value
            value += op['addition']
        else:
            raise AssertionError('Unreviewed source operation')
        staged[op['path']] = value.encode()
    fields, pending = read_table(proposal / 'PENDING_INVENTORY_ROWS.tsv')
    assert len(pending) == 4
    by_label = {row['label']: row for row in bindings.values()}
    for row in pending:
        bound = by_label[row['printed_label']]
        row['statement'] = bound['literal']
        checks = json.loads(row['checks'])
        checks['current_run']['exact_statement_sha256'] = bound['statement_file']['sha256']
        checks['current_run']['public_integration_successor'] = {'version': 2, 'reason': 'The existing library macro is moved beside the proposition number; mathematical statement wording is unchanged. Frozen V1 and its original bindings are retained.'}
        row['checks'] = json.dumps(checks, ensure_ascii=False, separators=(',', ':'))
    literature_fields, literature = read_table(proposal / 'CONDITIONAL_LITERATURE_ROWS.tsv')
    direct_uses = {
        'CH04markLi1996': 'Chapter4, prop:ch04-marked-quaternionic-model, proof steps1 and5: real C-star classification and the real span of unitaries.',
        'CH04markRosenberg2015': 'Chapter4, prop:ch04-marked-quaternionic-model, proof step2: representation-type comparison for the quaternionic descent obstruction.',
        'CH04markKashiwaraKawai1987': 'Chapter4, prop:ch04-convex-rank-one, proof step2: common-filtration criterion and its explicit component-convexity inference.',
        'CH04markTateEndomorphisms1966': 'Chapter4, lem:ch04-common-markings-cm-centres, proof steps1 and2: Frobenius centre and the rational-Frobenius/supersingular-power equivalence.',
    }
    for row in literature:
        if row['identifier'] in direct_uses:
            row['where_used'] = direct_uses[row['identifier']]
        elif row['identifier'] == 'CH04quatCattani2008':
            row['where_used'] += '; prop:ch04-convex-rank-one, proof step1, for the fixed graded Hodge-Lefschetz formulation.'
        elif row['identifier'] == 'MilneAV':
            row['where_used'] += '; lem:ch04-common-markings-cm-centres, proof steps1 and2, for Frobenius-Rosati and embeddingwise conjugation.'
        else:
            raise AssertionError('Unreviewed literature row')
    REC.mkdir()
    retained = REC / 'unchanged_proposal_v1'
    retained.mkdir()
    for name in [*freeze['files'], 'PACKET_FREEZE.json']:
        target = retained / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SRC / name, target)
        assert fp(target) == fp(SRC / name)
    (REC / 'PUBLIC_LINK_PLACEMENT_DIFF_V2.patch').write_text(''.join(difflib.unified_diff(original_text.splitlines(True), text.splitlines(True), fromfile='reviewed_proposal_v1', tofile='root_integration_v2')))
    (REC / 'statements').mkdir()
    for role, row in bindings.items():
        (REC / 'statements' / (role + '.tex')).write_text(row['literal'])
    save(REC / 'EXACT_STATEMENT_BINDINGS_V2.json', bindings)
    write_table(REC / 'PENDING_INVENTORY_ROWS_V2.tsv', fields, pending)
    write_table(REC / 'CONDITIONAL_LITERATURE_ROWS_V2.tsv', literature_fields, literature)
    source_files = sorted((ROOT / 'chapters').glob('*.tex')) + [ROOT / 'TOME.tex', ROOT / 'TOME_WITH_HIS_TEXT.tex', ROOT / 'PREAMBLE.tex', ROOT / 'TOME_references.bib', ROOT / 'tools/resultslinks.sty']
    before_sources = {str(p.relative_to(ROOT)): fp(p) for p in source_files}
    protected = {name: fp(ROOT / name) for name in MASTER_NAMES}
    for name, data in staged.items():
        target = REC / 'reviewed_source_outputs' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        if (ROOT / name).exists():
            previous = REC / 'public_sources_before' / name
            previous.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, previous)
    review = {
        'actual_root_review_utc': now(),
        'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; root TOME_II_B',
        'read_scope': 'Root fully read the frozen public V1, complete integration diff, guide, final application specification, guard phases, bibliography operations, every proposed inventory field in all4 rows, all14 event outcomes/records, all6 literature rows and both pending links. The39,432-byte preparer was not executed or claimed fully read by root; its outputs were independently reviewed.',
        'decision': 'Accept the public integration with two explicitly reviewed editorial refinements: place library links beside the proposition numbers, and narrow new literature where-used fields to the actual direct uses. Mathematical statement wording is unchanged.',
        'frozen_proposal_census': fp(freeze_path),
        'retained_proposal_files': 48,
        'v2_statement_bindings': fp(REC / 'EXACT_STATEMENT_BINDINGS_V2.json'),
        'v2_pending_inventory': fp(REC / 'PENDING_INVENTORY_ROWS_V2.tsv'),
        'v2_literature': fp(REC / 'CONDITIONAL_LITERATURE_ROWS_V2.tsv'),
        'all_old_checks_and_original_literals_retained': True,
        'canonical_master_publication': False,
        'full_dual_build_and_visual_acceptance': 'pending',
        'later_metadata_requirement': 'Use the actual final V2-or-successor source bindings, actual auxiliary placements, actual build/visual receipts and the guarded baseline. The original V1 planned amendments remain historical proposals; regenerate final amended rows explicitly.',
        'chapter4_admitted': False,
    }
    save(REC / 'ROOT_PUBLIC_AND_METADATA_PROPOSAL_REVIEW_V2.json', review)
    intent = {'actual_started_utc': now(), 'before_public_sources': before_sources, 'protected_master_guards': protected, 'planned_public_outputs': {name: bytes_id(data) for name, data in staged.items()}, 'scope': 'Only four public source files; no canonical master change.'}
    save(REC / 'ACTUAL_PUBLIC_INSTALLATION_INTENT_V2.json', intent)
    applied = []
    try:
        for name, data in staged.items():
            target = ROOT / name
            if name in before_sources:
                assert fp(target) == before_sources[name]
            else:
                assert not target.exists()
            temporary = target.with_name(target.name + '.common_markings_v2_pending')
            with temporary.open('xb') as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.replace(temporary, target)
            assert fp(target) == bytes_id(data)
            applied.append({'path': name, 'actual_installed_utc': now(), **fp(target)})
        for name, identity in protected.items():
            assert fp(ROOT / name) == identity
        for name, identity in before_sources.items():
            if name not in allowed:
                assert fp(ROOT / name) == identity
        source_files = sorted((ROOT / 'chapters').glob('*.tex')) + [ROOT / 'TOME.tex', ROOT / 'TOME_WITH_HIS_TEXT.tex', ROOT / 'PREAMBLE.tex', ROOT / 'TOME_references.bib', ROOT / 'tools/resultslinks.sty']
        receipt = {'status': 'PUBLIC_SOURCES_INSTALLED_BUILD_PENDING', 'actual_started_utc': intent['actual_started_utc'], 'actual_completed_utc': now(), 'actual_public_installations': applied, 'all_final_source_guards': [{'path': str(p.relative_to(ROOT)), **fp(p)} for p in source_files], 'all_master_guards_unchanged': True, 'protected_master_guards': protected, 'root_review': fp(REC / 'ROOT_PUBLIC_AND_METADATA_PROPOSAL_REVIEW_V2.json'), 'exact_statement_bindings': fp(REC / 'EXACT_STATEMENT_BINDINGS_V2.json'), 'full_build_visual_and_master_publication_pending': True, 'chapter4_admitted': False}
        save(REC / 'ACTUAL_PUBLIC_INSTALLATION_RECEIPT_V2.json', receipt)
        print(json.dumps({'status': receipt['status'], 'actual_completed_utc': receipt['actual_completed_utc'], 'changed_public_sources': applied}, indent=2))
    except BaseException as error:
        save(REC / 'ACTUAL_PUBLIC_INSTALLATION_FAILURE_V2.json', {'actual_failed_utc': now(), 'error': repr(error), 'actually_installed': applied})
        raise


if __name__ == '__main__':
    main()
