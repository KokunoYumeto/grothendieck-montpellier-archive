"""Replay V4 into the cleared local runtime; never build a monograph."""

from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import traceback

from local_tex import PACKAGES, tex_environment


def now():
    return datetime.now(timezone.utc).isoformat()


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


R = Path(__file__).resolve().parents[1]
base = Path('/tmp/tome_local_tex_runtime')
link = R.parent / 'tex-runtime'
assert link.is_symlink() and link.resolve() == base
logs = R / 'records/CH04_TEX_RUNTIME_REBUILD_V5_2026-12-06'
assert not logs.exists()
logs.mkdir()

predecessor_script = R / 'code/ch04_restore_tex_runtime_v4_2026-12-06.py'
predecessor_receipt = R / 'records/CH04_TEX_RUNTIME_REBUILD_V4_2026-12-06/RECEIPT.json'
helper = R / 'code/local_tex.py'
sources = Path('/etc/apt/sources.list.d/caas-snapshot.list')
tracked = [predecessor_script, predecessor_receipt, helper, sources]
before = {str(path): sha256(path) for path in tracked}
(logs / 'configured-apt-sources.list').write_bytes(sources.read_bytes())

packages = base / 'packages'
install = base / 'install'
state = base / 'apt-state'
cache = base / 'apt-cache'
for path in [packages, install, state / 'lists/partial', cache / 'archives/partial']:
    path.mkdir(parents=True, exist_ok=True)
opts = ['-o', f'Dir::State::lists={state}/lists', '-o', f'Dir::Cache={cache}']

receipt = {
    'started_utc': now(),
    'operations': [],
    'predecessor': str(predecessor_receipt.relative_to(R)),
    'predecessor_script': str(predecessor_script.relative_to(R)),
    'reason': 'The local runtime target was cleared during the host interruption. '
              'Replay V4 using separate V5 records and configured signed APT repositories. '
              'The parent retains all monograph builds.',
    'runtime_link': str(link),
    'runtime_target': str(base),
    'user_writable_apt_state': str(state),
    'user_writable_apt_cache': str(cache),
    'signature_policy': 'Use the configured signed-by keyring and APT signature verification; '
                        'this replay introduces no signature-verification bypass.',
    'input_sha256_before': before,
    'replay_script_sha256': sha256(Path(__file__)),
    'packages': [],
}


def save():
    (logs / 'RECEIPT.json').write_text(json.dumps(receipt, indent=2) + '\n')


def run(command, cwd, name, env=None):
    operation = {
        'command': command,
        'cwd': str(cwd),
        'log': str((logs / name).relative_to(R)),
        'started_utc': now(),
    }
    receipt['operations'].append(operation)
    save()
    with (logs / name).open('w') as stream:
        result = subprocess.run(command, cwd=cwd, env=env, stdout=stream,
                                stderr=subprocess.STDOUT)
    operation.update(completed_utc=now(), exit_code=result.returncode)
    save()
    if result.returncode:
        raise RuntimeError(f'{name}: process exited {result.returncode}')


save()
try:
    run(['apt-get', *opts, 'update'], packages, 'update.log')
    run(['apt-get', *opts, 'download', *PACKAGES], packages, 'download.log')
    for number, deb in enumerate(sorted(packages.glob('*.deb')), 1):
        receipt['packages'].append({
            'name': deb.name,
            'bytes': deb.stat().st_size,
            'sha256': sha256(deb),
        })
        run(['dpkg-deb', '-x', str(deb), str(install)], packages,
            f'extract_{number:02d}.log')

    run([sys.executable, str(helper)], R, 'bootstrap.log')
    env = tex_environment()
    fmt = Path(env['TEXMFVAR']) / 'web2c/luahbtex/lualatex.fmt'
    assert fmt.is_file()
    for name in ['font-map-build.txt', 'lualatex-format-build.txt']:
        path = Path(env['TEXMFVAR']) / name
        if path.exists():
            (logs / name).write_bytes(path.read_bytes())

    run(['kpsewhich', '--must-exist', '--engine=luahbtex', '--progname=lualatex',
         '--format=fmt', 'lualatex.fmt'], R, 'format-lookup.log', env=env)
    discovered = Path((logs / 'format-lookup.log').read_text().strip())
    assert discovered.resolve() == fmt.resolve()

    after = {str(path): sha256(path) for path in tracked}
    assert after == before
    receipt.update(
        completed_utc=now(),
        input_sha256_after=after,
        predecessor_and_configuration_unchanged=True,
        package_count=len(receipt['packages']),
        format_path=str(fmt),
        resolved_format_path=str(fmt.resolve()),
        format_bytes=fmt.stat().st_size,
        format_sha256=sha256(fmt),
        format_lookup_matches=True,
        status='restored; no monograph build performed',
    )
    save()
except Exception as error:
    receipt.update(failed_utc=now(), status='failed', error=str(error))
    (logs / 'failure.log').write_text(traceback.format_exc())
    save()
    raise

print(json.dumps({key: value for key, value in receipt.items()
                  if key not in ['operations', 'packages', 'input_sha256_before',
                                 'input_sha256_after']}, indent=2))
