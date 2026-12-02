"""Validate and publish the final 373 parent-assigned existing English pages."""
import csv,json,hashlib,sys,collections
from pathlib import Path
ROOT=Path('/workspace/scratch/11746215f628');SRC=ROOT/'archive_work';OUT=ROOT/'final_work';R=OUT/'reports';D=R/'motives_drafts'
sys.path.insert(0,str(SRC/'tools'));import check_pages as ck
sys.path.insert(0,str(OUT/'scripts'));from motives_terms_apply import PROTECTED
pages=sorted(D.rglob('*.tex'));assert len(pages)==373
parent_new={f'10_scan{n:03}' for n in list(range(2,18))+list(range(19,24))}
parent_hash={pg:hashlib.sha256((OUT/'english_new/10'/(pg+'.tex')).read_bytes()).hexdigest() for pg in parent_new}
exceptions=(R/'motives_REPORT_EXCEPTIONS.md').read_text();rows=[];digests=[];nlines=0;nnewlines=0
for p in pages:
 assert p.stem not in parent_new
 rel=p.relative_to(D);fb=(SRC/'french'/rel).read_bytes();eb=p.read_bytes();fr=fb.decode();en=eb.decode()
 assert len(fb.split(b'\n'))==len(eb.split(b'\n')),rel
 assert len(fb.splitlines())==len(eb.splitlines()),rel
 assert fb.endswith(b'\n')==eb.endswith(b'\n'),rel
 if p.stem in PROTECTED:assert fb==eb,rel
 bad=ck.compare(fr,en)
 assert all(k in ('formulas','diagrams') for k,v in bad),(rel,bad)
 if bad:assert '## '+p.stem+',' in exceptions,rel
 rows.append([rel.as_posix(),'OK' if not bad else '; '.join(x[0] for x in bad),' | '.join(x[1] for x in bad),''])
 digests.append([p.stem,hashlib.sha256(eb).hexdigest()]);nlines+=len(fb.splitlines());nnewlines+=fb.count(b'\n')
assert sum(r[1]!='OK' for r in rows)==22
assert json.loads((R/'motives_pending.json').read_text())==[]
for p in pages:
 q=OUT/'english_new'/p.relative_to(D);q.write_bytes(p.read_bytes())
 assert q.read_bytes()==p.read_bytes()
assert parent_hash=={pg:hashlib.sha256((OUT/'english_new/10'/(pg+'.tex')).read_bytes()).hexdigest() for pg in parent_new}
with (R/'motives_REPORT.tsv').open('w',newline='') as f:w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['page','result','detail','note']);w.writerows(rows)
counts={}
for name in ['CHANGES_EN','TERMS_CHANGED','TERMS_ADDED','SUSPECT_READINGS','CHECK_EVENTS','EN_WRITTEN_HERE']:
 with (R/f'motives_{name}.tsv').open() as f:rr=list(csv.DictReader(f,delimiter='\t'))
 assert all(None not in x for x in rr),name;counts[name]=len(rr)
assert counts['CHANGES_EN']==1091 and counts['CHECK_EVENTS']==14
summary={'status':'frozen','owned_pages':373,'by_cote':dict(collections.Counter(p.parent.name for p in pages)),'physical_source_lines':nlines,'source_newline_bytes':nnewlines,'newline_counts_and_trailing_newline_match':True,'protected_original_English_pages_byte_identical':sorted(PROTECTED),'parent_new10_pages_untouched':21,'checker_ok':351,'checker_exception_pages':22,'unresolved_pending':0,'glossary_rows_searched':107,'report_rows':counts,'page_sha256':dict(digests)}
(R/'motives_FREEZE.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k not in ('page_sha256','protected_original_English_pages_byte_identical')},ensure_ascii=False))
