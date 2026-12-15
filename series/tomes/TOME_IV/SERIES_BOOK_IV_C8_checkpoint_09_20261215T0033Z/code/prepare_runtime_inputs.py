"""Restore the previously authorized message004 source overlay outside the tome.

No uploaded archive or extracted original input is changed. The unchanged
checker and passage generator can use the returned combined input directory.
"""
from pathlib import Path
import hashlib,json,zipfile

T=Path(__file__).resolve().parents[1]
B=T.parent.parent
raw=B/'inputs/TOME_IV'
dest=B/'runtime_inputs_c7/TOME_IV'
source=B/'runtime_sources_c7/source_telegrams/004/cote67/67_scan054.tex'
source.parent.mkdir(parents=True,exist_ok=True)
archive=B/'inputs/SERIES_BOOK_IV_MESSAGES_20261211/SERIES_BOOK_IV_SOURCES_20261211.zip'
with zipfile.ZipFile(archive) as z:
    data=z.read('cote67/67_scan054.tex')
assert hashlib.sha256(data).hexdigest()=='e2b2e80c4e665b3c90a2588fa588a2a84a1eda09c8408d51154fcd0cfa1d55b9'
source.write_bytes(data)

def link(p,q):
    if p.is_symlink():
        assert p.resolve()==q.resolve(),(p,q)
    elif not p.exists():
        p.symlink_to(q.resolve(),target_is_directory=q.is_dir())
    else:
        raise RuntimeError(f'Unexpected non-link at {p}')

dest.mkdir(parents=True,exist_ok=True)
for p in raw.iterdir():
    if p.name not in ('his_french','his_english'):
        link(dest/p.name,p)
for language in ('his_french','his_english'):
    target=dest/language;target.mkdir(exist_ok=True)
    for p in (raw/language).iterdir():
        if p.name!='67':link(target/p.name,p)
    cote=target/'67';cote.mkdir(exist_ok=True)
    original_cote=raw/language/'67'
    if original_cote.exists():
        for p in original_cote.iterdir():link(cote/p.name,p)
    extra=source if language=='his_french' else T/'reader_sources/his_english/67/67_scan054.tex'
    link(cote/'67_scan054.tex',extra)

expected='\n'.join(source.read_text().split('\n')[3:22]).strip()
generated=(T/'his/conformal-boundary-sheaves.tex').read_text()
actual=generated.split('\\begin{hisfrench}\n',1)[1].split('\\end{hisfrench}',1)[0].strip()
assert actual==expected,'The source passage must be compared before any regeneration.'
print(json.dumps({'combined_input':str(dest),'source_archive':str(archive),
                  'source_member':'cote67/67_scan054.tex','bytes':len(data),
                  'sha256':hashlib.sha256(data).hexdigest(),
                  'generated_french_passage_equal':True},indent=2))
