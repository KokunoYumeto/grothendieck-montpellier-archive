"""Build a single clean publication ZIP, checking the input embargo and prior checkpoint membership."""
import csv
import hashlib
import io
from pathlib import Path
import zipfile

root = Path(__file__).resolve().parents[1]
book = root / 'deliver'
work = root / 'working'
source = root / 'source'
target = root / 'HEXAGON_SERIES_III_LONG_MARCH_FINAL.zip'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


blocked = {r['sha256 (16)'] for r in read(source/'MANIFEST.tsv')}
blocked.update(digest(p.read_bytes())[:16] for p in (root/'upload').iterdir() if p.is_file())
blocked.update(r['sha256'][:16] for r in read(book/'EXTERNAL_SOURCES.tsv'))
blocked.update(r['sha256'][:16] for r in read(book/'planning/galois/recovered-arithmetic-sources.tsv'))
excluded = {'.aux','.toc','.out','.new','.tmp','.pyc','.zip'}
files = {}
for path in sorted(book.rglob('*')):
    name = path.relative_to(book)
    if not path.is_file() or path.is_symlink() or path.suffix.lower() in excluded:
        continue
    if 'his' in name.parts or '__pycache__' in name.parts or name.as_posix() == 'ZIP-MANIFEST.tsv':
        continue
    assert name.parts[0] not in {'source','library','his_french','his_english','upload'}
    files[name.as_posix()] = path
for path in sorted(work.glob('*.py')):
    files['workflow/'+path.name] = path
required = {'POST.tex','POST.bib','POST.pdf','POST.log','POST_WITH_HIS_TEXT.tex','POST_WITH_HIS_TEXT.pdf','POST_WITH_HIS_TEXT.log',
            'READING.tsv','IDEAS.tsv','RESULTS_CITED.tsv','LITERATURE.tsv','FIELD.tsv','OUTLINE.md','HIS_PASSAGES.tsv','READING_FLAGS.tsv',
            'SOURCES.tsv','TO_POST.tsv','NEW_FINDINGS.md','PLACEMENT.md','README.md','CHECK_EVENTS.tsv','OPEN_DECISIONS.md','AUDIT.md',
            'SEARCHES.tsv','EXTERNAL_SOURCES.tsv','hislayer.sty','archive_links.lua','audits/PDF_PAGES.tsv','audits/ideas-and-searches.tsv',
            'audits/primary-audit-index.tsv','audits/manuscript-coverage.tsv','audits/proof-destinations.tsv','audits/series-done.txt'}
prior = set()
for checkpoint in sorted((work/'checkpoints').glob('*.zip')):
    with zipfile.ZipFile(checkpoint) as old:
        prior.update(old.namelist())
assert prior <= set(files), sorted(prior-set(files))
assert required <= set(files), sorted(required-set(files))
assert sum(k.startswith('READING/') and k.endswith('.md') for k in files)==14
manifest = io.StringIO()
writer = csv.writer(manifest, delimiter='\t',lineterminator='\n')
writer.writerow(['file','bytes','sha256'])
tmp = target.with_suffix('.tmp')
with zipfile.ZipFile(tmp, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
    for name,path in sorted(files.items()):
        data = path.read_bytes()
        identity = digest(data)
        assert identity[:16] not in blocked, name
        archive.writestr(name,data)
        writer.writerow([name,len(data),identity])
    archive.writestr('ZIP-MANIFEST.tsv',manifest.getvalue())
with zipfile.ZipFile(tmp) as archive:
    assert archive.testzip() is None
    assert set(archive.namelist()) == set(files) | {'ZIP-MANIFEST.tsv'}
    assert len(archive.namelist()) == len(set(archive.namelist()))
    for row in csv.DictReader(io.StringIO(archive.read('ZIP-MANIFEST.tsv').decode()),delimiter='\t'):
        data = archive.read(row['file'])
        assert len(data)==int(row['bytes']) and digest(data)==row['sha256']
    assert archive.read('audits/series-done.txt').strip()==b'complete'
tmp.replace(target)
print(target.name, target.stat().st_size, digest(target.read_bytes()), len(files)+1, 'members, including all',len(prior),'checkpoint filenames.')
