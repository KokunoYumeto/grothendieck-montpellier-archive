"""Compile an actual C4 edition and retain exact source and pass receipts.

The task-local, pinned TeX installation is external to the authored output.
No source or compilation warning threshold is altered by this program.
"""
from pathlib import Path
import datetime, hashlib, json, os, re, shutil, subprocess, sys

B = Path(__file__).resolve().parents[1]
WORK = B.parent.parent
edition = sys.argv[1]
tag = sys.argv[2]
assert edition in {'TOME', 'TOME_WITH_HIS_TEXT'}
assert re.fullmatch(r'[A-Za-z0-9_]+', tag)
D = B/'records'/('C4_'+tag+'_build')
D.mkdir(parents=True, exist_ok=True)
runtime = WORK/'runtime/tex_environment'
env = os.environ.copy()
env['TEXMFVAR'] = str(runtime/'texmf-var')
env['TEXMFCACHE'] = str(runtime/'texmf-var')
env['TEXMF'] = '{'+','.join([str(runtime/'texmf-local'), str(runtime/'texmf-var'),
                           '/usr/share/texlive/texmf-dist', '/usr/share/texmf', '/etc/texmf'])+'}'
env['TEXINPUTS'] = '.:'+str(WORK/'inputs/TOME_III_B/tools')+'//:'

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

sources = sorted(set([
    *B.glob('*.tex'), *B.glob('*.bib'), *B.glob('*.sty'),
    *(B/'chapters').glob('*.tex'), *(B/'chapters').glob('*.bib'),
    *(B/'his').glob('*.tex'),
]))
source_hashes = {str(p.relative_to(B)): sha(p) for p in sources}
attempt = 1
while (D/f'{edition}_attempt{attempt}_BUILD.json').exists():
    attempt += 1
started = datetime.datetime.now(datetime.timezone.utc).isoformat()
commands = [['lualatex', '-interaction=nonstopmode', '-halt-on-error', edition+'.tex'],
            ['bibtex', edition],
            ['lualatex', '-interaction=nonstopmode', '-halt-on-error', edition+'.tex'],
            ['lualatex', '-interaction=nonstopmode', '-halt-on-error', edition+'.tex']]
passes = []
for i, command in enumerate(commands, 1):
    out = D/f'{edition}_attempt{attempt}_pass{i}.stdout'
    with out.open('w') as f:
        proc = subprocess.run(command, cwd=B, env=env, stdout=f, stderr=subprocess.STDOUT)
    passes.append(dict(command=command, exit_code=proc.returncode, stdout=str(out.relative_to(B))))
    if proc.returncode:
        break
logpath = B/(edition+'.log')
log = logpath.read_text(errors='replace') if logpath.exists() else ''
overfull = [dict(points=float(m.group(1)), line=log[:m.start()].count('\n')+1)
            for m in re.finditer(r'Overfull \\[hv]box \(([-.0-9]+)pt too (?:wide|high)\)', log)]
missing = [x for x in log.splitlines() if 'Missing character:' in x]
undefined = [x for x in log.splitlines() if 'undefined' in x.lower() and
             any(y in x.lower() for y in ['reference', 'citation', 'control sequence'])]
rerun = [x for x in log.splitlines() if 'Rerun to get' in x or 'Label(s) may have changed' in x]
pdf = B/(edition+'.pdf')
clean = (len(passes)==4 and all(x['exit_code']==0 for x in passes)
         and not missing and not undefined and not rerun and not any(x['points']>2 for x in overfull))
rec = dict(edition=edition, started_at=started,
           finished_at=datetime.datetime.now(datetime.timezone.utc).isoformat(), attempt=attempt,
           passes=passes, source_hashes=source_hashes,
           source_unchanged_during_build=all(sha(B/p)==v for p,v in source_hashes.items()),
           overfull=overfull, overfull_above_two=sum(x['points']>2 for x in overfull),
           missing_characters=missing, undefined=undefined, rerun_requests=rerun,
           pdf_sha256=sha(pdf) if pdf.exists() else None,
           pdf_bytes=pdf.stat().st_size if pdf.exists() else None,
           log_sha256=sha(logpath) if logpath.exists() else None, build_clean=clean,
           visual_review='pending: a clean log does not establish visual readiness')
if logpath.exists():
    shutil.copyfile(logpath, D/f'{edition}_attempt{attempt}_final.log')
if pdf.exists() and all(x['exit_code']==0 for x in passes):
    shutil.copyfile(pdf, D/f'{edition}_attempt{attempt}_final.pdf')
(D/f'{edition}_attempt{attempt}_BUILD.json').write_text(json.dumps(rec, indent=2)+'\n')
print(json.dumps({k:rec[k] for k in ['edition', 'attempt', 'started_at', 'finished_at',
    'build_clean', 'source_unchanged_during_build', 'overfull', 'missing_characters',
    'undefined', 'rerun_requests', 'pdf_bytes', 'pdf_sha256']}, indent=2))
sys.exit(0 if clean and rec['source_unchanged_during_build'] else 1)
