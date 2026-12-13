from pathlib import Path
import zipfile,csv,io,json,hashlib,collections,re
base=Path('/workspace/scratch/09f3b1492ff9')
p=base/'source_supplementary/NOTES_ADDED2_BOOK_VI_20261209/notes'
claims=[]
for f in sorted(p.glob('*claims.csv')):
    if 'claims_fix' in f.name:continue
    for row in csv.DictReader(f.open(encoding='utf-8-sig',newline='')):
        row['_source_file']=str(f.relative_to(base));claims.append(row)
summary={'canonical_claim_rows':len(claims),'distinct_claim_ids':len({r['id'] for r in claims}),'inherited_source_status_counts':dict(collections.Counter(r['proof_status'] for r in claims)),'hash_checks':[],'scope_warning':'These are inherited AI source-reading statuses, not verification by SERIES_BOOK_VI; stated/open/conjectured may describe manuscript status rather than current truth.'}
for name in ['NOTES_ADDED_BOOK_VI_20261209.zip','NOTES_ADDED2_BOOK_VI_20261209.zip']:
    z=zipfile.ZipFile(base/'upload'/name)
    rows=[r for r in csv.DictReader(io.StringIO(z.read('NOTES_ADDED_BOOK_VI.tsv').decode()),delimiter='\t') if r['file'].startswith('notes/DER_')]
    summary['hash_checks'].append({'archive':name,'DER_files':len(rows),'manifest_word_count':sum(int(r['words']) for r in rows),'sha256_mismatches':[r['file'] for r in rows if hashlib.sha256(z.read(r['file'])).hexdigest()!=r['sha256']]})
a=(p/'DER_VI-a__DER_VI-a_claims.csv').read_bytes();b=(p/'DER_VI-a_claims_fix__DER_VI-a_claims.csv').read_bytes()
summary['DER_VI_a_duplicate']={'bytes_equal':a==b,'sha256':hashlib.sha256(a).hexdigest(),'bytes':len(a),'rows':287}
z=zipfile.ZipFile(base/'upload/SWEEPS_BOOK_VI_20261209.zip')
selected={}
for n in z.namelist():
    if n.startswith('sweeps/sweep2/GLOBAL/') and n.endswith('.tsv'):
        raw=z.read(n).decode('utf-8-sig')
        rows=list(csv.DictReader(io.StringIO(raw),delimiter='\t'))
        if not rows:continue
        matched=[r for r in rows if any(re.search(r'(?<![A-Z0-9])SA32(?:-|\b)',v or '') for v in r.values())]
        if matched:
            dest=base/'source_supplementary/SWEEPS_BOOK_VI_20261209/filtered_SA32'/Path(n).name
            dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('w',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(matched)
            selected[n]=len(matched)
summary['filtered_SA32_global_rows']=selected
(base/'work/supplementary_audit.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(json.dumps(summary,ensure_ascii=False,indent=2))
