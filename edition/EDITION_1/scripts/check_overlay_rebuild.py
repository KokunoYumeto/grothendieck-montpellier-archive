#!/usr/bin/env python3
"""Compare default-overlay and prepared-tree builds without compiling PDFs."""
from pathlib import Path
import argparse,csv,hashlib,json,re
from datetime import datetime, timezone

def sha(data):return hashlib.sha256(data).hexdigest()
def read_rows(path):
    with path.open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f,delimiter='\t'))
def snapshot(roots):
    return {str(root):{str(p.relative_to(root)):sha(p.read_bytes()) for p in sorted(root.rglob('*.tex'))} for root in roots}

def main():
    p=argparse.ArgumentParser();p.add_argument('--overlay-output',type=Path,required=True);p.add_argument('--prepared-output',type=Path,required=True);p.add_argument('--source-snapshot',type=Path);p.add_argument('--report',type=Path,required=True);p.add_argument('--page-hashes',type=Path,required=True)
    p.add_argument('--source-dir',type=Path,help='Original input root, for final configuration hashes')
    p.add_argument('--delivered-dir',type=Path,help='Also compare each reconstructed master with the delivered master')
    a=p.parse_args()
    original_avail=read_rows(a.overlay_output/'reports/PAGE_AVAILABILITY.tsv');prepared_avail=read_rows(a.prepared_output/'reports/PAGE_AVAILABILITY.tsv')
    assert [r['page'] for r in original_avail]==[r['page'] for r in prepared_avail]
    hashes=[]
    for left,right in zip(original_avail,prepared_avail):
        for key in ['page','cote','scan','status']:assert left[key]==right[key]
        for lang in ['fr','en']:
            l=Path(left[lang+'_file']);r=Path(right[lang+'_file']);h1,h2=sha(l.read_bytes()),sha(r.read_bytes())
            hashes.append({'page':left['page'],'language':lang,'overlay_route_file':str(l),'prepared_route_file':str(r),'overlay_route_sha256':h1,'prepared_route_sha256':h2,'equal':h1==h2})
    names=sorted(p.name for p in a.overlay_output.glob('*.tex'));assert names==sorted(p.name for p in a.prepared_output.glob('*.tex'));assert len(names)==28
    masters=[]
    for name in names:
        l=a.overlay_output/name;r=a.prepared_output/name;lb,rb=l.read_bytes(),r.read_bytes();stem=l.stem
        lm=json.loads((a.overlay_output/'reports'/f'{stem}.json').read_text());rm=json.loads((a.prepared_output/'reports'/f'{stem}.json').read_text())
        ls=re.findall(r'^% BEGIN_SOURCE (\S+) (\S+) ([0-9a-f]{64})$',lb.decode(),re.M);rs=re.findall(r'^% BEGIN_SOURCE (\S+) (\S+) ([0-9a-f]{64})$',rb.decode(),re.M)
        mark_l=(a.overlay_output/'reports'/f'{stem}_marks.tsv').read_bytes();mark_r=(a.prepared_output/'reports'/f'{stem}_marks.tsv').read_bytes()
        masters.append({'master':name,'date':lm['date'],'masters_byte_identical':lb==rb,'overlay_master_sha256':sha(lb),'prepared_master_sha256':sha(rb),'manifests_equal':lm==rm,'assigned_pages':len(lm['assigned_pages']),'included_pages':len(lm['included_pages']),'excluded_pages':len(lm['excluded_pages']),'source_blocks':len(ls),'ordered_source_page_hashes_equal':ls==rs,'source_page_hashes_sha256':sha(json.dumps(ls,separators=(',',':')).encode()),'mark_inventories_byte_identical':mark_l==mark_r})
    drift=[]
    if a.source_snapshot:
        before=json.loads(a.source_snapshot.read_text());after=snapshot([Path(k) for k in before])
        for root in before:
            for rel in sorted(set(before[root])|set(after[root])):
                if before[root].get(rel)!=after[root].get(rel):drift.append(root+'/'+rel)
    scope=(a.overlay_output/'reports/PAGE_COVERAGE.tsv').read_bytes()==(a.prepared_output/'reports/PAGE_COVERAGE.tsv').read_bytes()
    diagnostics=read_rows(a.overlay_output/'reports/SOURCE_DIAGNOSTICS.tsv')+read_rows(a.prepared_output/'reports/SOURCE_DIAGNOSTICS.tsv')
    passed=all(r['equal'] for r in hashes) and all(all(r[k] for k in ['masters_byte_identical','manifests_equal','ordered_source_page_hashes_equal','mark_inventories_byte_identical']) for r in masters) and scope and not drift and not diagnostics
    delivered=[]
    if a.delivered_dir:
        for row in masters:
            path=a.delivered_dir/row['master']
            digest=sha(path.read_bytes()) if path.exists() else None
            delivered.append({'master':row['master'],'delivered_sha256':digest,
                              'reconstructed_sha256':row['overlay_master_sha256'],
                              'byte_identical':digest==row['overlay_master_sha256']})
        passed=passed and all(r['byte_identical'] for r in delivered)
    edition=Path(__file__).resolve().parents[1]
    configuration={}
    for rel in ['build_edition.py','mark_projection.py','reading_layout.py','MAP.csv','NAMES.csv','BOOK_LAYOUT.tsv','FRONT_LAYOUT.tsv',
                'archive.sty','archive_links.lua','edition-book.sty',
                'reports/page_projections.json','reports/PAGE_DISPOSITIONS.tsv',
                'reports/MAP_TEXT_FLAGS.tsv','reports/READING_PAGE_LAYOUT.tsv']:
        path=edition/rel
        if path.exists():configuration['edition/'+rel]=sha(path.read_bytes())
    if a.source_dir:
        for rel in ['records/PAGES.tsv','records/COTES.tsv','records/CREDITS.tsv','records/HELD.tsv']:
            path=a.source_dir/rel
            configuration['input/'+rel]=sha(path.read_bytes())
    result={'status':'PASS' if passed else 'FAIL','date':'2026-12-02','scope':'Original input plus delivered pages_changed versus explicitly prepared work/pages; no PDF compilation in this check.','build_date_argument':masters[0]['date'],'masters_compared':len(masters),'source_language_files_compared':len(hashes),'equal_source_language_files':sum(r['equal'] for r in hashes),'page_coverage_byte_identical':scope,'all_manifests_equal':all(r['manifests_equal'] for r in masters),'all_masters_byte_identical':all(r['masters_byte_identical'] for r in masters),'source_tree_changed_during_check':drift,'source_diagnostics':diagnostics,'masters':masters,'page_hash_evidence':str(a.page_hashes),'style_snapshots_compared':False,'limits':'This verifies reconstruction of prepared source and generated masters. It does not certify a new PDF build, final typesetting, visual inspection or mathematical assertions.'}
    result.update(checked_at_utc=datetime.now(timezone.utc).isoformat(),
                  configuration_sha256=configuration,
                  configuration_manifest_sha256=sha(json.dumps(configuration,sort_keys=True,separators=(',',':')).encode()),
                  source_content_manifest_sha256=sha(json.dumps([(r['page'],r['language'],r['overlay_route_sha256']) for r in hashes],separators=(',',':')).encode()),
                  delivered_masters_compared=delivered)
    a.report.parent.mkdir(parents=True,exist_ok=True);a.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    with a.page_hashes.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(hashes[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(hashes)
    print(json.dumps({k:v for k,v in result.items() if k not in ['masters','limits','scope']}));raise SystemExit(0 if passed else 1)
if __name__=='__main__':main()
