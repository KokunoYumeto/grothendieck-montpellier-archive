"""Package reading and editorial work at the scheduled 45-minute intervals only.

Run once for each deadline from the task coordinator. Package relative to the
work directory. The user supplies the input packet again on restoration.
"""
import argparse, csv, hashlib, os, tempfile, zipfile
from pathlib import Path
from register import assemble
ap=argparse.ArgumentParser()
ap.add_argument("number",type=int)
arg=ap.parse_args()
work=Path("work")
source=Path("source")
stats=assemble(work,source)
out=Path('archives')/f'HEXAGON_SERIES_VI_STACKS_checkpoint_{arg.number:02}.zip'
out.parent.mkdir(exist_ok=True)
prior=sorted(out.parent.glob('HEXAGON_SERIES_VI_STACKS_checkpoint_*.zip'))
if out.exists(): raise FileExistsError(out)
with (source/'MANIFEST.tsv').open() as f:
    excluded={r['sha256 (16)'] for r in csv.DictReader(f,delimiter='\t')}
records=(work/'READING.tsv').read_text().splitlines()
chapters = len(list((work/'editorial'/'chapters').glob('*.tex')))
notes = len(list((work/'READING').glob('*.md')))
(work/'CHECKPOINT.md').write_text(
    '# Work at this deadline\n\n'
    + f'{len(records)-1} distinct page records, {notes} cote reports and {chapters} authored chapter fragments are on disk. '
    + 'The accompanied source notes, proof checks, section assignments and audit reports record the actual stage of each unit.\n\n'
    + 'Previous checkpoint names: ' + (', '.join(x.name for x in prior) or 'first checkpoint') + '\n')
# Stage beside the destination and publish the verified bytes without replacing a prior snapshot.
with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
    staged=Path(tmp)/out.name
    with zipfile.ZipFile(staged,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(work.rglob('*')):
            rel=p.relative_to(work)
            if not p.is_file() or '__pycache__' in rel.parts or rel.parts[0] in {'his','source','upload'} or 'descent-literature' in rel.parts or p.suffix in {'.tmp','.pending','.zip','.pyc','.out','.toc','.aux','.bbl','.blg','.fls','.synctex','.gz'}: continue
            data=p.read_bytes()
            if hashlib.sha256(data).hexdigest()[:16] in excluded: continue
            z.writestr(str(rel),data)
    with zipfile.ZipFile(staged) as z:
        if z.testzip() is not None: raise RuntimeError('Damaged checkpoint archive')
    os.link(staged,out)
print(out,stats)
