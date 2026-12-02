"""Run the supplied checker without modifying it; certify corpus stability."""
from pathlib import Path
import collections,csv,datetime,hashlib,json,subprocess,sys
ROOT=Path('/workspace/scratch/11746215f628');SRC=ROOT/'archive_work';OUT=ROOT/'final_work';R=OUT/'reports'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def snapshot(base):return {p.relative_to(base).as_posix():sha(p) for p in sorted(base.rglob('*.tex'))}
checker=SRC/'tools/check_pages.py'
manifest=list(csv.DictReader((SRC/'MANIFEST.tsv').open(),delimiter='\t',quoting=csv.QUOTE_NONE))
m=next(r for r in manifest if r['file']=='tools/check_pages.py')
checker_hash=sha(checker)
assert checker_hash.startswith(m['sha256 (16)']) and checker.stat().st_size==int(m['bytes'])
pages=list(csv.DictReader((SRC/'records/PAGES.tsv').open(),delimiter='\t',quoting=csv.QUOTE_NONE))
expected={str(Path(p['cote'])/(p['page']+'.tex')) for p in pages}
fr_before=snapshot(SRC/'french');en_before=snapshot(OUT/'english_new')
assert len(expected)==1168 and set(fr_before)==expected and set(en_before)==expected
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
args=[sys.executable,str(checker),str(SRC/'french'),str(OUT/'english_new'),str(OUT/'REPORT.tsv')]
result=subprocess.run(args,text=True,capture_output=True,check=True)
(R/'CHECKER_FINAL_RUN.log').write_text(result.stdout)
assert not result.stderr,result.stderr
fr_after=snapshot(SRC/'french');en_after=snapshot(OUT/'english_new')
assert fr_before==fr_after and en_before==en_after
assert checker_hash==sha(checker)
rows=list(csv.DictReader((OUT/'REPORT.tsv').open(),delimiter='\t',quoting=csv.QUOTE_NONE))
assert {r['page'] for r in rows}==expected and len(rows)==1168
line_bad=[];newline_bad=[];already_bad=[];already=[];file_rows=[]
for p in pages:
 rel=str(Path(p['cote'])/(p['page']+'.tex'))
 f=(SRC/'french'/rel).read_bytes();e=(OUT/'english_new'/rel).read_bytes()
 fl,el=len(f.splitlines()),len(e.splitlines())
 if fl!=el:line_bad.append(p['page'])
 if f.endswith(b'\n')!=e.endswith(b'\n'):newline_bad.append(p['page'])
 if p['state of the English']=='already English':
  already.append(p['page'])
  if f!=e:already_bad.append(p['page'])
 file_rows.append({'page':p['page'],'relative file':rel,'French physical lines':fl,'English physical lines':el,'terminal newline':e.endswith(b'\n'),'already English':p['state of the English']=='already English','French SHA256':fr_after[rel],'English SHA256':en_after[rel]})
assert not line_bad and not newline_bad and not already_bad
def tree_hash(s):return hashlib.sha256(''.join(f'{k}\0{v}\n' for k,v in sorted(s.items())).encode()).hexdigest()
meta={
 'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'command':args,'checker_sha256':checker_hash,'checker_manifest_sha256_prefix':m['sha256 (16)'],'checker_unmodified_against_manifest':True,
 'report_sha256':sha(OUT/'REPORT.tsv'),'run_log_sha256':sha(R/'CHECKER_FINAL_RUN.log'),
 'French_tree_sha256':tree_hash(fr_after),'English_tree_sha256':tree_hash(en_after),
 'corpus_stable_during_run':True,'pages':len(rows),'cotes':len({p['cote'] for p in pages}),
 'clean_pages':sum(r['result']=='OK' for r in rows),'alert_pages':sum(r['result']!='OK' for r in rows),
 'alert_types':dict(collections.Counter(kind.strip() for r in rows if r['result']!='OK' for kind in r['result'].split(';'))),
 'checker_line_notes':[r['page'] for r in rows if r['note']],
 'raw_line_count_mismatches':line_bad,'terminal_newline_mismatches':newline_bad,
 'already_English_pages':already,'already_English_byte_differences':already_bad,
}
with (R/'CHECKER_FINAL_FILE_HASHES.tsv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(file_rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(file_rows)
(R/'CHECKER_RUN_METADATA.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
print(result.stdout.splitlines()[-1])
print('All source/English hashes stable across the run; raw line counts, trailing newlines and authorial-English byte identity verified.')
