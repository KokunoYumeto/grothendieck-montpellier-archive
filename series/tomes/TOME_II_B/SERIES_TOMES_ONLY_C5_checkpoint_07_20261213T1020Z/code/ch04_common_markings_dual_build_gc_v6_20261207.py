"""Build both editions after the common-real-markings source installation.

We retain prior outputs, preserve installed mathematical sources, and bind actual
commands, stable auxiliaries, diagnostics, and output identities.  Rendered-page
inspection and metadata publication remain separate gates.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, re, shutil, subprocess, sys
from local_tex import tex_environment

R = Path(__file__).resolve().parents[1]
D = R / 'records/CH04_COMMON_MARKINGS_DUAL_BUILD_SIXTH_GC_20261207'
S = (R.parent / 'source').resolve()

def now():
    return datetime.now(timezone.utc).isoformat()

def identity(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''):
            h.update(b)
    return {'bytes': p.stat().st_size, 'sha256': h.hexdigest()}

def save_json(p, x):
    p.write_text(json.dumps(x, indent=2) + '\n')

assert not D.exists()
installed_path = R / 'records/CH04_COMMON_MARKINGS_LAYOUT_REFLOW_V3_20261207/REFLOW_RECEIPT_V3.json'
installed = json.loads(installed_path.read_bytes())
for row in installed['all_final_source_guards']:
    assert identity(R / row['path']) == {k: row[k] for k in ('bytes', 'sha256')}
D.mkdir()
saved = []
for stem in ('TOME', 'TOME_WITH_HIS_TEXT'):
    for ext in ('pdf', 'aux', 'log', 'bbl', 'blg', 'toc', 'out'):
        p = R / (stem + '.' + ext)
        if p.is_file():
            q = D / 'before' / p.name
            q.parent.mkdir(exist_ok=True)
            shutil.copy2(p, q)
            assert identity(p) == identity(q)
            saved.append({'path': p.name, **identity(p), 'retained': str(q.relative_to(R))})
for p in sorted((R / 'logs').glob('*')):
    if p.is_file() and ('full_parallel' in p.name or p.name.startswith('bibtex_') or p.name in ('fill_his.txt', 'passage_headers.txt')):
        q = D / 'before_logs' / p.name
        q.parent.mkdir(exist_ok=True)
        shutil.copy2(p, q)
report_path = R / 'records/BUILD_REPORT.json'
if report_path.is_file():
    shutil.copy2(report_path, D / 'BEFORE_BUILD_REPORT.json')

# The fourth main pass reached the final page and wrote complete references,
# but font embedding failed. We retain those references as current inputs.
# The layout/fontmap V3 receipt binds the explicitly repaired RSFS map.
restored = []
assert r'\gdef \@abspage@last{560}' in (R / 'TOME.aux').read_text()
assert identity(R / 'code/local_tex.py') == installed['local_tex_helper']
assert identity(R.parent / 'tex-runtime/var/fonts/map/pdftex/updmap/pdftex.map') == installed['fontmap']['active_map']
for rel, expected in installed['protected_master_guards'].items():
    assert identity(R / rel) == expected

sources = sorted((R / 'chapters').glob('*.tex')) + [R / 'TOME.tex', R / 'TOME_WITH_HIS_TEXT.tex', R / 'PREAMBLE.tex', R / 'TOME_references.bib', R / 'tools/resultslinks.sty']
source_guards = [{'path': str(p.relative_to(R)), **identity(p)} for p in sources]
receipt = {'actual_started_utc': now(), 'status': 'RUNNING',
    'purpose': 'Build both editions with the installed common-real-markings section and stable references; source text unchanged.',
    'preceding_editions': 'The complete pointed editions had stable auxiliaries and accepted visuals. Attempts one through three returned -9, causes unestablished. Fourth main pass one completed the text but failed final font embedding; V3 explicitly installed the available RSFS font map and reflowed the four measured overflows.',
    'lua_gc': {'setpause': 80, 'setstepmul': 300, 'full_collection_after_each_shipout': True},
    'installation_receipt': identity(installed_path),
    'preserved_before': saved, 'restored_main_auxiliaries': restored,
    'source_guards': source_guards, 'commands': [], 'editions': {}}
save_json(D / 'ACTUAL_RUNTIME_RECEIPT.json', receipt)
env = tex_environment()
env['TEXINPUTS'] = str(R / 'tools') + os.pathsep + str(S / 'tools') + os.pathsep + env.get('TEXINPUTS', '')

def run(command, stem):
    stdout = D / (stem + '.stdout.txt')
    stats = D / (stem + '.resource.json')
    row = {'actual_started_utc': now(), 'command': command, 'stdout': str(stdout.relative_to(R)), 'resource_report': str(stats.relative_to(R))}
    with stdout.open('x') as out:
        process = subprocess.Popen(command, cwd=R, env=env, stdout=out, stderr=subprocess.STDOUT)
        waited_pid, status, usage = os.wait4(process.pid, 0)
        assert waited_pid == process.pid
        process.returncode = os.waitstatus_to_exitcode(status)
        save_json(stats, {'ru_utime': usage.ru_utime, 'ru_stime': usage.ru_stime,
            'ru_maxrss_KiB': usage.ru_maxrss, 'ru_majflt': usage.ru_majflt,
            'ru_minflt': usage.ru_minflt, 'wait_status': status, 'exit_code': process.returncode})
        result = process
    row.update(actual_completed_utc=now(), exit_code=result.returncode, stdout_identity=identity(stdout), resource_identity=identity(stats))
    receipt['commands'].append(row)
    save_json(D / 'ACTUAL_RUNTIME_RECEIPT.json', receipt)
    print(json.dumps({'step': stem, **row}), flush=True)
    if result.returncode:
        raise RuntimeError(f'{stem}: exit {result.returncode}')

try:
    run([sys.executable, str(S / 'tools/fill_his.py'), 'HIS_PASSAGES.tsv', str(S)], 'fill_his')
    run([sys.executable, str(R / 'code/passage_headers.py')], 'passage_headers')
    for name in ('TOME', 'TOME_WITH_HIS_TEXT'):
        tex_input = r'\directlua{collectgarbage("setpause",80);collectgarbage("setstepmul",300)}\AddToHook{shipout/after}{\directlua{collectgarbage("collect")}}\input{' + name + '.tex}'
        command = ['lualatex', '-interaction=nonstopmode', '-halt-on-error', '-jobname=' + name, tex_input]
        run(command, name + '_pass_1')
        if '\\bibdata' in (R / (name + '.aux')).read_text(errors='replace'):
            run(['bibtex', name], name + '_bibtex')
        stable = False
        for number in range(2, 6):
            before = (R / (name + '.aux')).read_bytes()
            (D / (name + f'_before_pass_{number}.aux')).write_bytes(before)
            run(command, name + f'_pass_{number}')
            if before == (R / (name + '.aux')).read_bytes():
                stable = True
                break
        if not stable:
            raise RuntimeError(name + ': auxiliary references did not settle')
        log = (R / (name + '.log')).read_text(errors='replace')
        widths = [float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)', log)]
        heights = [float(x) for x in re.findall(r'Overfull \\vbox \(([\d.]+)pt too high\)', log)]
        result = {'horizontal_overflows': widths, 'horizontal_overflows_above_2pt': [x for x in widths if x > 2],
            'vertical_overflows': heights, 'missing_characters': [s for s in log.splitlines() if 'Missing character:' in s],
            'unresolved_references': [s for s in log.splitlines() if 'undefined' in s.lower() and ('Reference' in s or 'Citation' in s)],
            'full_build_passes': number, 'auxiliary_bytes_stable': True,
            'visual_review': 'pending separate rendered-page inspection',
            'final_files': {ext: identity(R / (name + '.' + ext)) for ext in ('pdf', 'aux', 'log', 'toc', 'out', 'bbl')}}
        receipt['editions'][name] = result
        save_json(D / 'ACTUAL_RUNTIME_RECEIPT.json', receipt)
        if result['horizontal_overflows_above_2pt'] or result['vertical_overflows'] or result['missing_characters'] or result['unresolved_references']:
            raise RuntimeError(name + ': layout or reference diagnostics require correction before the next edition')
    for row in source_guards:
        assert identity(R / row['path']) == {k: row[k] for k in ('bytes', 'sha256')}
    for rel, expected in installed['protected_master_guards'].items():
        assert identity(R / rel) == expected
    receipt['master_guards_unchanged'] = True
    receipt['status'] = 'BUILD_COMPLETED_VISUAL_REVIEW_PENDING'
    save_json(report_path, receipt['editions'])
    shutil.copy2(report_path, D / 'AFTER_BUILD_REPORT.json')
except BaseException as exc:
    receipt['status'] = 'FAILED_NO_PUBLICATION_ACCEPTANCE'
    receipt['error'] = repr(exc)
    raise
finally:
    receipt['actual_completed_utc'] = now()
    receipt['current_outputs'] = [dict(path=p.name, **identity(p)) for p in [R / (n + '.' + e) for n in ('TOME', 'TOME_WITH_HIS_TEXT') for e in ('pdf', 'aux', 'log', 'toc', 'out')] if p.is_file()]
    save_json(D / 'ACTUAL_RUNTIME_RECEIPT.json', receipt)
    print(json.dumps({'status': receipt['status'], 'completed': receipt['actual_completed_utc']}), flush=True)
