"""Stage selected later-work bytes without admitting or authenticating CP11.

GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.
Run once from the workspace. The original verified CP10 remains the base.
"""
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone
import hashlib
import json
import shutil
import zipfile

workspace = Path(__file__).resolve().parents[3]
session = workspace / 'SERIES_BOOK_VI_C3'
receipt_dir = session / 'TOME_VI_B/records/C3_RECOVERY'
receipt_dir.mkdir(parents=True, exist_ok=True)
stage = workspace / 'candidate_cp11'
archive = workspace / 'restore_downloads/SERIES_BOOK_VI_C2_checkpoint_11.zip'
packets = {'C2_NET', 'C2_NET_COORD', 'C2_XVI_SIMPLE', 'C2_XVI_OPEN',
           'C2_XVI_INTER', 'C2_XVI_INTERSECTION', 'C2_XVI_SIZE', 'C2_XVI_END'}
central = {'INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'PROVENANCE.tsv',
           'METHOD_CREDITS.tsv', 'READING_FLAGS.tsv', 'SOURCE_TIERS.tsv',
           'LITERATURE.tsv', 'LIBRARY_LINKS.tsv', 'STATEMENT_STATUS.tsv',
           'TOME.tex', 'TOME_references.bib'}
if stage.exists():
    raise SystemExit('Refusing to overwrite an existing recovery stage')
stage.mkdir()
measurement = {'at': datetime.now(timezone.utc).isoformat(),
               'step': 'stage bounded CP11 candidates',
               'disk': dict(zip(('total','used','free'),shutil.disk_usage(workspace)))}
measurement['memory'] = Path('/proc/meminfo').read_text()
with (receipt_dir/'RESOURCES.jsonl').open('a') as out:
    out.write(json.dumps(measurement)+'\n')
rows=[]
with zipfile.ZipFile(archive) as source:
    for member in source.infolist():
        parts=PurePosixPath(member.filename).parts
        if member.is_dir() or len(parts)<3 or parts[1]!='TOME_VI_B':
            continue
        rel=PurePosixPath(*parts[1:])
        selected = ((len(parts)==3 and parts[2] in central)
                    or (parts[2]=='chapters' and rel.suffix=='.tex')
                    or (len(parts)>3 and parts[2]=='records' and parts[3] in packets))
        if not selected or rel.suffix.lower() in {'.pdf','.png','.jpg','.jpeg'}:
            continue
        if '..' in rel.parts or rel.is_absolute():
            raise ValueError(member.filename)
        target=stage/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        h=hashlib.sha256()
        with source.open(member) as inp, target.open('wb') as out:
            while block:=inp.read(1024*1024):
                out.write(block);h.update(block)
        rows.append({'path':str(rel),'bytes':target.stat().st_size,'sha256':h.hexdigest()})
receipt={'at':datetime.now(timezone.utc).isoformat(),
         'source_archive':archive.name,'status':'candidate bytes only; not an authenticated restoration or admission',
         'files':rows}
(receipt_dir/'STAGED_FILES.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'stage':str(stage),'files':len(rows),'bytes':sum(x['bytes'] for x in rows)}))
