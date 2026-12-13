"""Restore task-relevant source text without adding source copies to deliverables."""
from pathlib import Path, PurePosixPath
import datetime
import hashlib
import json
import shutil
import zipfile

WORK = Path(__file__).resolve().parents[3]
UPLOAD = Path('/workspace/scratch/42a0f06d8fd2/upload')
SOURCE = WORK/'restore/source_tome'
RECORDS = WORK/'restore/TOME_IV/records/c2'
RECORDS.mkdir(parents=True, exist_ok=True)
measurement = {'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'step':'before source text extraction',
               'disk':list(shutil.disk_usage(WORK)),
               'meminfo':Path('/proc/meminfo').read_text()}
with (RECORDS/'RESOURCE_MEASUREMENTS.jsonl').open('a') as f:
    f.write(json.dumps(measurement)+'\n')

def extract_member(z, member, destination):
    info=z.getinfo(member)
    assert not info.is_dir()
    assert not (info.external_attr >> 16) & 0o170000 == 0o120000
    destination.parent.mkdir(parents=True,exist_ok=True)
    digest=hashlib.sha256();size=0
    with z.open(info) as src,destination.open('wb') as dst:
        while True:
            block=src.read(1024*1024)
            if not block:break
            dst.write(block);digest.update(block);size+=len(block)
    assert size==info.file_size
    return {'member':member,'bytes':size,'sha256':digest.hexdigest()}

allowed={'.tex','.txt','.md','.tsv','.csv','.json','.jsonl','.bib','.py','.sty','.lua','.lean','.html','.htm','.patch','.diff'}
records=[]
with zipfile.ZipFile(WORK/'inputs/TOME_IV.zip') as z:
    for info in z.infolist():
        name=info.filename
        rel=PurePosixPath(name)
        assert not rel.is_absolute() and '..' not in rel.parts
        if info.is_dir() or Path(name).suffix.lower() not in allowed:continue
        if name.startswith('latex_sources/EGA_FR/'):continue
        if name.startswith('RH_AND_AFTER/') and not name.startswith(('RH_AND_AFTER/ours/','RH_AND_AFTER/00_READ_FIRST','RH_AND_AFTER/SOURCES')):continue
        records.append({'archive':'TOME_IV.zip',**extract_member(z,name,SOURCE/name)})
with zipfile.ZipFile(UPLOAD/'REFERENCE_LATEX_FRENCH_CORPUS_20261211.zip') as z:
    for info in z.infolist():
        if info.is_dir() or not info.filename.startswith('latex_sources/EGA_FR/'):continue
        records.append({'archive':'corrected reference corpus',**extract_member(z,info.filename,SOURCE/info.filename)})

with zipfile.ZipFile(UPLOAD/'SERIES_BOOK_IV_MESSAGES_20261211.zip') as z:
    member=next(n for n in z.namelist() if n.endswith('SERIES_BOOK_IV_SOURCES_20261211.zip'))
    nested=WORK/'inputs/SERIES_BOOK_IV_SOURCES_20261211.zip'
    extract_member(z,member,nested)
with zipfile.ZipFile(nested) as z:
    for info in z.infolist():
        name=info.filename
        if info.is_dir():continue
        if name.endswith('archive_links.lua'):
            destination=WORK/'restore/source_telegrams/004/archive_style/archive_links.lua'
        elif '/cote67/' in '/'+name and name.endswith('.tex'):
            destination=WORK/'restore/source_telegrams/004/cote67'/Path(name).name
        else:continue
        records.append({'archive':'telegram004 supplement',**extract_member(z,name,destination)})

receipt={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
         'source_root':str(SOURCE),'files':records,
         'count':len(records),'bytes':sum(x['bytes'] for x in records),
         'sources_excluded_from_checkpoints':True,
         'corrected_EGA_FR_supersedes_original_directory':True}
(RECORDS/'SOURCE_TEXT_RESTORATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='files'}))
