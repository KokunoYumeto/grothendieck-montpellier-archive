"""Recreate the task-owned LuaLaTeX runtime from a hash-pinned public package.

No generated format, package cache, or extracted dependency is a checkpoint input.
Run once after extraction; an already correct runtime is reused.
Credit: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
"""
from pathlib import Path
import hashlib, json, os, shutil, subprocess, tarfile, urllib.request

CODE = Path(__file__).resolve().parent
RUNTIME = CODE.parents[2] / 'tex_runtime'
SPEC = json.loads((CODE / 'tex_dependencies.json').read_text())

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def setup():
    RUNTIME.mkdir(exist_ok=True)
    patch = SPEC['local_compatibility_patch']
    def expected(row):
        return patch['after_sha256'] if row['path'].endswith('/luacolor.lua') else row['sha256']
    ready = all((RUNTIME/'selected_texmf'/r['path']).is_file()
                and sha(RUNTIME/'selected_texmf'/r['path']) == expected(r)
                for r in SPEC['active_files'])
    if not ready:
        if shutil.disk_usage(RUNTIME).free < 256*1024*1024:
            raise RuntimeError('Insufficient free disk for runtime preparation')
        package = RUNTIME/'texlive-luatex.deb'
        if not package.exists() or sha(package) != SPEC['package_sha256']:
            with urllib.request.urlopen(SPEC['url'], timeout=30) as src, package.open('wb') as dst:
                shutil.copyfileobj(src, dst, 1024*1024)
        assert package.stat().st_size == SPEC['package_bytes']
        assert sha(package) == SPEC['package_sha256']
        wanted = {'usr/share/texlive/texmf-dist/'+r['path']:r for r in SPEC['active_files']}
        found = set()
        proc = subprocess.Popen(['dpkg-deb','--fsys-tarfile',str(package)],stdout=subprocess.PIPE)
        with tarfile.open(fileobj=proc.stdout,mode='r|') as archive:
            for member in archive:
                name = member.name.removeprefix('./')
                if name not in wanted:
                    continue
                assert member.isfile()
                row = wanted[name]; data = archive.extractfile(member).read()
                assert hashlib.sha256(data).hexdigest() == row['sha256']
                target = RUNTIME/'selected_texmf'/row['path']
                target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
                found.add(name)
        assert proc.wait() == 0 and found == set(wanted)
        target = RUNTIME/'selected_texmf/tex/latex/luacolor/luacolor.lua'
        text = target.read_text();assert text.count(patch['old']) == 1
        target.write_text(text.replace(patch['old'],patch['new']))
        assert sha(target) == patch['after_sha256']
        package.unlink()
    fmt = RUNTIME/'lualatex.fmt'
    if not fmt.exists():
        env = os.environ.copy()
        env['TEXMF'] = '{'+str(RUNTIME/'selected_texmf')+',/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
        for key,sub in [('TEXMFVAR','var'),('TEXMFCONFIG','config'),('TEXMFCACHE','cache')]:
            folder=RUNTIME/sub;folder.mkdir(exist_ok=True);env[key]=str(folder)
        subprocess.run(['luahbtex','--ini','--jobname=lualatex','--progname=lualatex',
                        '--interaction=nonstopmode','--halt-on-error','lualatex.ini'],
                       cwd=RUNTIME,env=env,check=True)
    print('LuaLaTeX runtime ready:',fmt)
    return fmt

if __name__ == '__main__':
    setup()
