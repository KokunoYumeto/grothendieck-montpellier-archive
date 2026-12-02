"""Final scope, line, byte-preservation, locator, and report checks."""
from pathlib import Path
import csv,json,hashlib,collections,re,ast
from topology_merge import SRC,OUT,PAGES,HUNKS
D=OUT/'reports'
def table(name):return list(csv.DictReader((D/name).open(),delimiter='\t'))
records=[];already=[]
for p in PAGES:
 rel=Path(p['cote'])/(p['page']+'.tex')
 f=(SRC/'french'/rel).read_bytes();e=(OUT/'english_new'/rel).read_bytes()
 ft=f.decode();et=e.decode()
 assert len(ft.split('\n'))==len(et.split('\n')),p['page']
 assert ft.endswith('\n')==et.endswith('\n'),p['page']
 assert ft.splitlines()[0]==et.splitlines()[0],p['page']
 if p['state of the English']=='already English':
  assert f==e,p['page'];already.append(p['page'])
 records.append({'page':p['page'],'physical lines':len(et.splitlines()),'terminal newline':et.endswith('\n'),'French SHA256':hashlib.sha256(f).hexdigest(),'English SHA256':hashlib.sha256(e).hexdigest()})
assert len(records)==484
changes=table('topology_CHANGES_EN.tsv')
want={(h['page'],h['hunk']) for h in HUNKS}|{(p['page'],'0') for p in PAGES if 'not at hand' in p['state of the English']}
got={(r['page'],r['hunk']) for r in changes}
assert got==want and len(changes)==len(want)==1601
missing=[p for p in PAGES if p['state of the English'].startswith('English missing')]
written=table('topology_EN_WRITTEN_HERE.tsv')
assert len(missing)==len(written)==13
lengths={r['page']:r['physical lines'] for r in records}
assert {r['page'] for r in written}=={p['page'] for p in missing}
assert all(int(r['lines'])==lengths[r['page']] for r in written)
terms=table('topology_TERMS_CHANGED.tsv')
for r in terms:
 rel=Path(r['page'].split('_')[0])/(r['page']+'.tex');i=int(r['line'])-1
 assert r['English now']==(OUT/'english_new'/rel).read_text().splitlines()[i],('stale term English',r['page'],r['line'])
 assert r['French']==(SRC/'french'/rel).read_text().splitlines()[i],('term French locator',r['page'],r['line'])
suspects=table('topology_SUSPECT_READINGS.tsv')
for r in suspects:
 fp=SRC/'french'/r['page'].split('_')[0]/(r['page']+'.tex');ls=fp.read_text().splitlines();i=int(r['line'])-1
 assert 0<=i<len(ls) and ls[i].strip(),('suspect locator',r['page'],r['line'])
report=table('topology_REPORT.tsv');alerts=[r['page'] for r in report if r['result']!='OK']
exc=(D/'topology_REPORT_EXCEPTIONS.md').read_text()
assert len(report)==484 and len(alerts)==18
assert all(pg in exc for pg in alerts),set(alerts)-set(re.findall(r'(?:156-[345]|149|148|142)_scan\d+',exc))
checks=table('topology_CHECK_EVENTS.tsv')
assert len(checks)==13 and len({r['statement id'] for r in checks})==13
assert all(not r['outcome'].startswith('Local consistency') for r in checks)
assert len(table('topology_TERMS_ADDED.tsv'))==23 and len(suspects)==332
for p in (OUT/'scripts').glob('topology*.py'):ast.parse(p.read_text(),filename=str(p))
with (D/'topology_PAGE_FINAL_STATE.tsv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(records[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(records)
counts={
 'pages':len(records),'pages_by_cote':dict(collections.Counter(p['cote'] for p in PAGES)),
 'source_hunks':len(HUNKS),'whole_page_hunk_zero_rows':4,'change_rows':len(changes),
 'English_written_here':len(written),'already_English_byte_identical':len(already),'already_English_pages':already,
 'term_changes':len(terms),'terms_added':23,'suspect_readings':len(suspects),'actual_check_events':len(checks),
 'checker_clean':len(report)-len(alerts),'documented_checker_alerts':len(alerts),'checker_alert_pages':alerts,
 'line_count_mismatches':0,'trailing_newline_mismatches':0,'mark_ID_affected_pages':26,'mark_ID_nonidentity_correspondences':56,
 'math_mark_guard_IDs_adjudicated':44,'math_mode_changes_adjudicated':16,'notation_arguments_adjudicated':12,
 'glossary_entries_searched':107,'glossary_occurrence_lines':len(table('topology_GLOSSARY_SEARCH.tsv')),
 'state':'complete; English source files frozen'
}
(D/'topology_FINAL_COUNTS.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2))
print(json.dumps(counts,ensure_ascii=False,indent=2))
