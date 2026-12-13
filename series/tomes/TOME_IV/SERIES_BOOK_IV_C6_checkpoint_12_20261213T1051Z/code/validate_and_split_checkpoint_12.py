"""Verify every captured byte, then prepare bounded Drive upload parts."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import zipfile

ROOT=Path(__file__).resolve().parents[2]
NAME='SERIES_BOOK_IV_checkpoint_12'
archive_path=ROOT/(NAME+'.zip')
receipt_path=ROOT/'TOME_IV/records'/(NAME+'_receipt.json')
capture=json.loads(receipt_path.read_text())
def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        while block:=f.read(1024*1024):h.update(block)
    return h.hexdigest()
assert archive_path.stat().st_size==capture['bytes']
assert digest(archive_path)==capture['sha256']
manifest_name='TOME_IV/records/'+NAME+'_manifest.json'
with zipfile.ZipFile(archive_path) as archive:
    names=archive.namelist()
    assert len(names)==len(set(names))==capture['file_count']
    manifest=json.loads(archive.read(manifest_name))
    expected={x['path']:x for x in manifest['files']}
    assert set(names)==set(expected)|{manifest_name}
    for name in names:
        p=Path(name)
        assert not p.is_absolute() and '..' not in p.parts
        assert p.parts[0] in {'TOME_IV','work_analysis'}
        assert p.suffix not in {'.zip','.pyc'}
        assert not any(part in p.parts for part in ['source_tome','source_sweeps','source_incoming','human_sources','human_source_cache','upload','__pycache__'])
        assert 'source_views' not in p.parts
        assert not ('conformal_quote_followup' in p.parts and any(part.startswith('checker_') for part in p.parts) and any(part in p.parts for part in ['book_view','source_overlay']))
        assert p.name!='RECONSTRUCTED_PRE_LAYOUT_733.tex'
        if 'assembly_versions' in p.parts:
            assert p.suffix=='.json'
        if name in expected:
            row=expected[name]
            h=hashlib.sha256()
            count=0
            with archive.open(name) as f:
                while block:=f.read(1024*1024):
                    h.update(block)
                    count+=len(block)
            assert count==row['bytes'] and h.hexdigest()==row['sha256'],name

target=ROOT/'work_analysis/checkpoint_uploads/checkpoint_12'
target.mkdir(parents=True,exist_ok=False)
parts=[]
with archive_path.open('rb') as f:
    number=0
    while block:=f.read(80_000_000):
        number+=1
        p=target/(archive_path.name+f'.part{number:03d}')
        p.write_bytes(block)
        parts.append({'part':number,'file_name':p.name,'path':str(p),'bytes':len(block),'sha256':hashlib.sha256(block).hexdigest()})
h=hashlib.sha256()
for part in parts:
    with Path(part['path']).open('rb') as f:
        while block:=f.read(1024*1024):h.update(block)
assert h.hexdigest()==capture['sha256']
record={
 'checkpoint':NAME,'validated_at_utc':datetime.now(timezone.utc).isoformat(),
 'archive':capture,'verified_entries':len(names),'verified_payloads':len(expected),
 'crc_and_manifest':'Every ZIP payload was read to EOF, verifying its CRC, byte length and manifest SHA256.',
 'exclusions':'No original source trees, downloaded source views, nested ZIPs, linked checker inputs or explicitly superseded arithmetic presentation copies.',
 'part_size_bytes':80_000_000,'parts':parts,
 'reassembly':'Concatenate parts in ascending numerical order; verify the resulting ZIP against archive.sha256.',
 'concatenated_parts_sha256':h.hexdigest()
}
manifest_path=ROOT/'TOME_IV/records'/(NAME+'_parts_manifest.json')
assert not manifest_path.exists()
manifest_path.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'archive':capture,'verified_entries':len(names),'parts_manifest':str(manifest_path),'parts':[{'file_name':p['file_name'],'path':p['path'],'bytes':p['bytes']} for p in parts]},indent=2))
