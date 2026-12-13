"""Retain reviewed v32 sources and actual controls; install seven exact new files."""
from pathlib import Path
from datetime import datetime, timezone
import ast
import builtins
import hashlib
import json
import os
import shutil
import stat
import symtable

BASE = Path('/workspace/scratch/5bf771930fc0')
ROOT = BASE/'TOME_II_B'
S1 = BASE/'offline_exact_20261206/s1/post_return_20261206T2319Z/checkpoint27_v32_preparation_v1_20261207'
S2 = BASE/'offline_exact_20261206/s2/post_return_20261206T2319Z/checkpoint27_v32_independent_verify_cold_v1_20261207'
PLAN = S1.parent/'checkpoint27_v32_production_integration_plan_v1_20261207'
REC = ROOT/'records/CHECKPOINT27_V32_ROOT_SOURCE_REVIEW_AND_RETENTION_V1_20261207'
EXPECTED = {
    'code/checkpoint27_text_bundle_prepare_v32_20261207.py': (78089, 'c86089c6d501ca282de09f9428cbc2bdc3869c5791fea5efa2e29364bbda8c2b'),
    'code/checkpoint27_lossless_reuse_writer_v32_20261207.py': (76884, '41f6b90d81f199b7a397e7b3c512e5e91232fd5b17252a96a9ed079ac5873308'),
    'code/checkpoint27_lossless_verify_v32_20261207.py': (166219, '61620a6e6dbfcf72bd565f86675a1f0a3f334fc03fcf87fb3ccc208643302273'),
    'code/checkpoint27_archive_only_cold_replay_v32_20261207.py': (41055, 'b80e63088203f6ae333135ccaacb72e76637237b80c6617a0f2938b7f609a03f'),
    'code/checkpoint27_run_external_gate_v32_v1_20261207.py': (5551, 'ca06c5da0818ad027e9b1ac38c8b67ef94b7f3cef093877dfa23a7e2f11967cd'),
    'code/checkpoint27_writer_with_size_receipt_v32_v1_20261207.py': (1668, '7c1115f1e290b14b462e2da79520e2760349b5516daeab34c5268f93262574eb'),
    'code/checkpoint27_freeze_v32_v1_20261207.py': (19088, 'cf89a85006083176840c4b5fccf4a7b58819991c1f922c3ce6205a7737526354'),
}


def now():
    return datetime.now(timezone.utc).isoformat()


def fp(path, root=None):
    assert path.is_file() and not path.is_symlink() and stat.S_ISREG(path.lstat().st_mode)
    digest = hashlib.sha256()
    size = 0
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
            size += len(block)
    row = {'bytes': size, 'sha256': digest.hexdigest(), 'mode': stat.S_IMODE(path.stat().st_mode)}
    if root is not None:
        row = {'path': path.relative_to(root).as_posix(), **row}
    return row


def require_row(path, row):
    assert fp(path) == {key: row[key] for key in ('bytes', 'sha256', 'mode')}, str(path)


def write(path, value):
    with path.open('x') as output:
        json.dump(value, output, ensure_ascii=False, indent=2)
        output.write('\n')
        output.flush()
        os.fsync(output.fileno())


def packet(source, census_name, digest, count):
    census = source/census_name
    assert fp(census)['sha256'] == digest
    value = json.loads(census.read_bytes())
    files = sorted(path for path in source.rglob('*') if path.is_file())
    assert len(files) == count
    rows = value['entries']
    assert len(rows) == count - 1
    assert {row['path'] for row in rows} == {path.relative_to(source).as_posix() for path in files if path != census}
    for row in rows:
        require_row(source/row['path'], row)
    assert sum(row['bytes'] for row in rows) == value.get('total_bytes_excluding_this_census', value.get('payload_bytes_excluding_this_census'))
    return {path.relative_to(source).as_posix(): fp(path) for path in files}


def copy_packet(source, target, identities):
    target.mkdir()
    for directory in sorted((path for path in source.rglob('*') if path.is_dir()), key=lambda path: len(path.parts)):
        assert not directory.is_symlink()
        destination = target/directory.relative_to(source)
        destination.mkdir()
        destination.chmod(stat.S_IMODE(directory.stat().st_mode))
    for name, row in identities.items():
        source_file = source/name
        destination = target/name
        with source_file.open('rb') as stream, destination.open('xb') as output:
            shutil.copyfileobj(stream, output, 1024 * 1024)
        destination.chmod(row['mode'])
        require_row(destination, row)
        require_row(source_file, row)
    assert set(identities) == {path.relative_to(source).as_posix() for path in source.rglob('*') if path.is_file()}


def unbound_globals(source):
    table = symtable.symtable(source, 'reviewed_source', 'exec')
    defined = {symbol.get_name() for symbol in table.get_symbols()
               if symbol.is_assigned() or symbol.is_imported() or symbol.is_namespace()}
    allowed = set(dir(builtins)) | {'__name__', '__file__', '__doc__', '__package__', '__builtins__'}
    missing = set()
    def visit(scope):
        for symbol in scope.get_symbols():
            if symbol.is_global() and symbol.is_referenced() and symbol.get_name() not in defined | allowed:
                missing.add(symbol.get_name())
        for child in scope.get_children():
            visit(child)
    visit(table)
    return sorted(missing)


def predecessor_analysis(before, after):
    old_source = before.read_text().replace('v31', 'v32').replace('V31', 'V32')
    new_source = after.read_text()
    old_tree, new_tree = ast.parse(old_source), ast.parse(new_source)
    def methods(tree):
        return {node.name: node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.ClassDef))}
    old, new = methods(old_tree), methods(new_tree)
    unchanged = [name for name in new if name in old and ast.dump(old[name]) == ast.dump(new[name])]
    changed = [name for name in new if name in old and ast.dump(old[name]) != ast.dump(new[name])]
    return {'predecessor': fp(before, ROOT), 'successor': fp(after, ROOT),
            'normalization': 'Only v31/V31 strings become v32/V32 before AST comparison; no source is executed or rewritten.',
            'unchanged_functions_and_classes': unchanged, 'changed_functions_and_classes': changed,
            'added_functions_and_classes': sorted(set(new) - set(old)),
            'removed_functions_and_classes': sorted(set(old) - set(new)),
            'unbound_referenced_globals': unbound_globals(new_source)}


def validate_actual_controls():
    result = []
    actual = S1/'successor_v2/actual_metadata_controls_v1_20261207T0411Z'
    for name, count in [('core_policy_and_output_guards_v2', 50), ('helper_metadata_controls_v2', 14)]:
        path = actual/name/'ACTUAL_EXECUTION.json'
        value = json.loads(path.read_bytes())
        assert value['exit_code'] == 0 and value['sources_unchanged'] is True
        assert value['sources_before'] == value['sources_after']
        for row in value['sources_before']:
            require_row(Path(row['path']), row)
        for key in ('stdout', 'stderr'):
            require_row(Path(value[key]['path']), value[key])
        output = json.loads(Path(value['stdout']['path']).read_bytes())
        assert output['passed'] is True and output['total'] == count
        result.append({'kind': name, 'execution': fp(path, S1), 'cases': count,
                       'actual_started_utc': value['actual_started_utc'], 'actual_completed_utc': value['actual_completed_utc']})
    path = S2/'admitted_metadata_actual_v3_20261207/ACTUAL_ADMITTED_CONTROL_EXECUTION_V3.json'
    value = json.loads(path.read_bytes())
    assert value['actual_exit_code'] == 0 and value['status'] == 'PASS'
    assert value['source_and_metadata_before'] == value['source_and_metadata_after']
    for row in value['source_and_metadata_before']:
        require_row(Path(row['path']), row)
    for key in ('stdout', 'stderr'):
        require_row(Path(value[key]['path']), value[key])
    output = json.loads(Path(value['stdout']['path']).read_bytes())
    assert (output['checks'], output['accepted'], output['expected_rejections']) == (57, 16, 41)
    assert output['tiny_payload_routines_used_identity_reader_not_codec'] is True
    result.append({'kind': 'independent_admitted_consumer_fixture_v3', 'execution': fp(path, S2),
                   'cases': 57, 'accepted': 16, 'expected_rejections': 41,
                   'actual_started_utc': value['actual_child_started_utc'], 'actual_completed_utc': value['actual_completed_utc']})
    return result


def main():
    started = now()
    assert not REC.exists()
    assert not (ROOT/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V32_20261207.json').exists()
    for name in EXPECTED:
        assert not (ROOT/name).exists(), name
    checker_path = ROOT/'records/CH04_COMMON_MARKINGS_FINAL_MECHANICAL_CHECK_V1_20261207/ACTUAL_CHECKER_RECEIPT.json'
    checker_row = fp(checker_path, ROOT)
    assert (checker_row['bytes'], checker_row['sha256']) == (7310, 'fa8b974b10fd0db8750e33e2d7b8c4c2a78ca78a0ec47bb3e7eff14d41f6ff15')
    protected = json.loads(checker_path.read_bytes())['protected_files_before_and_after']
    for name, row in protected.items():
        require_row(ROOT/name, row)
    groups = [
        ('producer', S1, packet(S1, 'CENSUS_FINAL_V1.json', '314154157f132e735ca8086dc0e8a7730d880224477a6c8128969ecbb0d8bc0b', 43)),
        ('independent_consumer', S2, packet(S2, 'FINAL_ADMITTED_AND_HISTORICAL_PACKET_CENSUS_V3_20261207.json', '2bb6299e7e63900e2e647920f82e09e40e85e4cf9593d329bc2cf7bc3d47ab20', 62)),
        ('historical_current_census', PLAN, packet(PLAN, 'CENSUS_FINAL_V1.json', '861f7ea77860dd4f569db55f58bf5c0a0965e2fb17f512da73ee024d06212034', 8)),
    ]
    inventory = json.loads((S1/'FINAL_SEVEN_SOURCE_IDENTITIES_V1.json').read_bytes())['installed_targets']
    assert {row['path'] for row in inventory} == set(EXPECTED)
    for row in inventory:
        assert (row['bytes'], row['sha256']) == EXPECTED[row['path']]
        assert row['mode'] == 0o644
        require_row(Path(row['staging_path']), row)
        assert not unbound_globals(Path(row['staging_path']).read_text())
    controls = validate_actual_controls()
    alignment = S2/'admitted_v2/review/STATIC_INTERFACE_ALIGNMENT_V3.json'
    assert fp(alignment)['sha256'] == '5c6887a554801e7a4fa9837ed506148ebcbf469b68672d60cb8a92fa97cc4ca5'
    assert json.loads(alignment.read_bytes())['status'] == 'STATIC_INTERFACE_ALIGNMENT_PASS'
    REC.mkdir()
    retained = []
    for name, source, identities in groups:
        copy_packet(source, REC/name, identities)
        retained.append({'packet': name, 'source': str(source), 'files': len(identities),
                         'bytes': sum(row['bytes'] for row in identities.values()),
                         'identities': [{'path': name+'/'+path, **row} for path, row in identities.items()]})
    for row in inventory:
        target = ROOT/row['path']
        with Path(row['staging_path']).open('rb') as stream, target.open('xb') as output:
            shutil.copyfileobj(stream, output)
        target.chmod(row['mode'])
        require_row(target, row)
    analyses = [predecessor_analysis(ROOT/'code'/f'{name}_v31_20261207.py', ROOT/'code'/f'{name}_v32_20261207.py')
                for name in ('checkpoint27_text_bundle_prepare', 'checkpoint27_lossless_reuse_writer')]
    assert all(not row['unbound_referenced_globals'] for row in analyses)
    write(REC/'ROOT_ACTUAL_AST_DELTA_READBACK_V1.json', {'actual_utc': now(), 'sources': analyses,
          'scope': 'Root static comparison of the exact source bodies after reading every changed/new function and top-level binding. No entry point or codec is called.'})
    review = {
        'status': 'SEVEN_EXACT_SOURCES_REVIEWED_AND_INSTALLED_FINAL_STATE_AND_FREEZE_PENDING',
        'actual_started_utc': started, 'actual_completed_utc': now(), 'reviewer': 'root', 'checkpoint': 27,
        'reviewed_sources': [fp(ROOT/name, ROOT) for name in EXPECTED],
        'root_read_scope': {
            'producer_writer': 'The complete v31 predecessors were previously read. Root read all added and changed v32 function/class bodies, both complete main routines, every changed top-level assignment and the full compact descriptor. Root then read the complete narrow V1-to-V2 constant restoration and checked all top-level global references. AST readback identifies exactly the unchanged inherited functions; version normalization alone is explicit.',
            'independent_consumer': 'Root previously read the complete v31 consumer, the added compact semantic core and strict TAR parser, conditional integration/assembly and changed functions, and the complete cold predecessor diff. Root now read both full conditional-to-admitted diffs, the assembly/descriptor binding, and exact57-case successor control changes and outputs. No second full reading of all166219 unchanged-and-new verifier bytes is claimed.',
            'helpers': 'Root read every line of the final19088-byte freezer,5551-byte external gate and1668-byte size wrapper. Root read the full independent helper/interface review, exact static alignment receipt, fresh-state schema and production invocation plan.',
            'controls': 'Root read both full producer/helper control programs and their complete50/14-case outputs. Root read the complete admitted22891-byte consumer control, its actual failed output, the complete1552-byte fixture-only successor diff, and all57-case successful output. Exact actual before/after inputs and outputs are freshly hashed.'},
        'independent_consumer_scope': 'S1 authored producer/writer; S2 authored the separate consumer and reviewed the shared interface after exposure. This is same-model independent implementation and exposed interface review, not independent mathematics or human verification.',
        'known_failures_retained': [
            'Unexecuted writer V1 omitted fourteen adjacent immutable assignments. Its source and static failure are unchanged. V2 restores exactly that block; all seven final sources have no unbound referenced globals.',
            'The first admitted tiny cold fixture lacked its declared parent and failed the unchanged directory guard. Its empty stdout, complete stderr and actual execution are retained as failure. The successor prepares the fixed parent and explicitly tests rejection without it.',
            'Old v30/v31 archive size failures and released freezes remain exact historical records.'],
        'actual_finite_controls': controls,
        'conditional_controls': 'The separate earlier34-case conditional run remains historical; it is not misattributed to the admitted source.',
        'enforced_gates': [
            'Exact accepted compact representation and three byte/hash/mode-bearing actual receipt identities; original CP24 logical bytes remain recoverable and checked.',
            'Four full physical streams plus full exact original CP24 and CP25 regeneration, with distinct logical/nonlogical roles and complete EOF checks.',
            'Every original/current path, directory and mode retained; immutable provider and COPY/LITERAL bounds, source exclusions and complete frozen censuses remain mandatory.',
            'Fresh8MiB/direct4MiB/original4MiB profiles; non-increasing192MiB process caps; actual simultaneous disk bounds and enforced encoding output limits.',
            'Exact535822336-byte pre-ZIP maximum, actual complete archive size/hash, independent full verification and archive-only disk replay before save.'],
        'source_installation_changes_only_seven_new_files': True,
        'all_eleven_protected_files_unchanged': True,
        'final_mechanical_check': checker_row,
        'not_yet_authorized_or_claimed': ['Final root state and root production approval', 'Active freeze', 'Preparation or archive construction', 'Current archive fit', 'Full verification or cold replay', 'Durable checkpoint save'],
        'mathematical_status': 'INCOMPLETE; Chapter4 active and unadmitted',
        'retained_packets': retained,
    }
    for name, row in protected.items():
        require_row(ROOT/name, row)
    write(REC/'ROOT_SOURCE_REVIEW_AND_RETENTION_V1.json', review)
    print(json.dumps({'status': review['status'], 'actual_completed_utc': review['actual_completed_utc'],
                      'retained_files': sum(item['files'] for item in retained),
                      'retained_bytes': sum(item['bytes'] for item in retained),
                      'review': fp(REC/'ROOT_SOURCE_REVIEW_AND_RETENTION_V1.json', ROOT)}, indent=2))


if __name__ == '__main__':
    main()
