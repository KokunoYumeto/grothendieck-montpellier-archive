"""Relocate obsolete scratch build copies without deleting any checkpoints."""
import datetime, hashlib, json, pathlib, shutil
base = pathlib.Path('/workspace/scratch/5bf771930fc0')
target = pathlib.Path('/tmp/tome_old_build_copies')
receipt = base/'TOME_II_B/records/CH04_TEMP_BUILD_RELOCATION_2026-12-06.json'
assert not receipt.exists()
target.mkdir(exist_ok=True)
def manifest(directory):
    return {str(p.relative_to(directory)): [p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()]
            for p in directory.rglob('*') if p.is_file()}
rows=[]
for name in ['tmp_work_cp06', 'tmp_ch02_primary_label_backup', 'tmp_ch02_admission_backups']:
    source, destination = base/name, target/name
    assert source.is_dir() and not source.is_symlink() and not destination.exists()
    before=manifest(source)
    assert not any(n.lower().endswith('.zip') for n in before), 'Never move a checkpoint ZIP'
    shutil.move(str(source), str(destination))
    assert before == manifest(destination)
    source.symlink_to(destination, target_is_directory=True)
    rows.append({'source':str(source), 'destination':str(destination), 'files':len(before),
                 'bytes':sum(x[0] for x in before.values()), 'all_sha256_match':True,
                 'original_path_preserved_by_symlink':True})
with receipt.open('x') as out:
    json.dump({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'reason':'Free workspace capacity for continued dual-edition builds; no checkpoint ZIP or deliverable changed',
               'relocations':rows},out,indent=2)
    out.write('\n')
print(receipt.read_text())
