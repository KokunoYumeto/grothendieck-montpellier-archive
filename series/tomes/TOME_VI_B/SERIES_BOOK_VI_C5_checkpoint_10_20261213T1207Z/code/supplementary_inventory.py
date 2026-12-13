from pathlib import Path, PurePosixPath
import zipfile, hashlib, csv, io, json, collections, re
base=Path('/workspace/scratch/09f3b1492ff9')
out=base/'source_supplementary'
archive_records=[]; extracted=[]
for src in sorted((base/'upload').glob('*.zip')):
    z=zipfile.ZipFile(src)
    record={'archive':src.name,'bytes':src.stat().st_size,'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'members':len(z.infolist()),'uncompressed_bytes':sum(x.file_size for x in z.infolist()),'der_members':0,'extracted_members':0}
    for info in z.infolist():
        n=info.filename
        member={'archive':src.name,'path':n,'bytes':info.file_size}
        want = n.startswith('notes/DER_') or n in {'sweeps/sweep2/REPORTS/f_shriek_157-1_scan3.md','sweeps/sweep2/REPORTS/K157-3-23_contre_exemples_totale_asphericite.md','sweeps/sweep2/REPORTS/XII_theoreme_2.md'}
        if n.startswith('notes/DER_'): record['der_members']+=1
        if want:
            pn=PurePosixPath(n)
            if pn.is_absolute() or '..' in pn.parts: raise ValueError(n)
            data=z.read(info)
            dest=out/src.stem/n
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(data)
            member['sha256']=hashlib.sha256(data).hexdigest();member['extracted_to']=str(dest)
            if n.endswith('.csv'):
                rows=list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'))))
                member['csv_rows']=len(rows);member['csv_columns']=list(rows[0]) if rows else []
            extracted.append(member);record['extracted_members']+=1
    archive_records.append(record)
result={'archives':archive_records,'extracted':extracted,'restrictions':'No Tome A source content processed except directory entries and first-line topic identification for SA24-SA27. No original manuscript has been found among DER members. Extracted DER files are explicitly AI commentary, claims, corrections, reports, and overviews.'}
(base/'work'/'supplementary_inventory.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(archive_records,ensure_ascii=False,indent=2))
print('DER extraction',sum(r['der_members'] for r in archive_records),'files')
for suffix in ['claims.csv','corrections.csv','report.md','blocks.tex','overview.tex']:
    rows=[r for r in extracted if r['path'].endswith(suffix)]
    print(suffix,'files',len(rows),'rows',sum(r.get('csv_rows',0) for r in rows))
for r in extracted:
    if r['path'].endswith('claims.csv'):
        print('CLAIM HEADER',r['csv_columns']);break
