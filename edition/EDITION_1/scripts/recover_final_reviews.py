#!/usr/bin/env python3
"""Recover existing review attestations after temporary-storage loss.

This does not perform or invent visual inspection. It requires the surviving
publication gate's exact PDF bytes and selected-page list, prefers original
page-level findings and raster hashes, and records aggregate attestation use.
It never changes the original publication/global/typesetting gate reports.
"""
from pathlib import Path
import collections, csv, datetime, hashlib, json, os, re, shutil
import fitz

ROOT = Path(__file__).resolve().parents[2]
ED = ROOT / 'edition'
REP = ED / 'reports'
REC = REP / 'review_recovery'
REC.mkdir(parents=True, exist_ok=True)
inputs = {}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_json(path):
    p = ROOT / path if not Path(path).is_absolute() else Path(path)
    data = p.read_bytes(); inputs.setdefault(str(p.relative_to(ROOT)), sha(data))
    return json.loads(data)

def rows(path):
    p = Path(path)
    if not p.is_absolute(): p = ROOT / p
    if not p.exists(): return []
    inputs.setdefault(str(p.relative_to(ROOT)), sha(p.read_bytes()))
    with p.open(newline='') as f: return list(csv.DictReader(f, delimiter='\t'))

def accepted(row):
    status = row.get('review_status','').lower()
    finding = row.get('finding','').lstrip().upper()
    return row.get('viewed') == 'yes' and not status.startswith(('needs','block','defect')) and not finding.startswith(('BLOCKING','DEFECT'))

gate = read_json('edition/reports/PUBLICATION_GATE.json')
integration = read_json('edition/reports/FINAL_VISUAL_REVIEW_INTEGRATION.json')
assert gate['complete'] and not gate['problems'] and integration['pass']
integrated = {r['pdf']: r for r in integration['pdfs']}
pubs = {}
for p in gate['pdfs']:
    key = ('' if p['group']=='Complete books' else 'SAMPLE/') + Path(p['pdf']).stem
    assert p['viewed_pages'] == p['required_review_pages']
    assert set(p['independently_required_review_pages']) <= set(p['viewed_pages'])
    assert integrated[key]['pdf_sha256'] == p['sha256']
    assert integrated[key]['selected_pages'] == len(p['viewed_pages'])
    pdf = ED / ('books' if '/' not in key else 'SAMPLE') / p['pdf']
    assert sha(pdf.read_bytes()) == p['sha256'], str(pdf)
    pubs[key] = dict(p, key=key, pdf_path=pdf)
assert len(pubs)==32 and sum(len(p['viewed_pages']) for p in pubs.values())==1399

# Cache every restored plan before changing any canonical/source plan.
plans = {}; by_hash_page = collections.defaultdict(list)
seen = set()
for top in [REP, ED/'SAMPLE/review']:
    for current, dirs, files in os.walk(top, followlinks=True):
        real = str(Path(current).resolve())
        if real in seen: dirs[:] = []; continue
        seen.add(real)
        if 'review_recovery' in Path(current).parts: dirs[:] = []; continue
        for name in files:
            if not name.endswith('_review_plan.tsv'): continue
            p=Path(current)/name; rr=rows(p); plans[str(p.relative_to(ROOT))]=rr
            for row in rr:
                if accepted(row) and not row.get('recovery_method'): by_hash_page[(row['pdf_sha256'],int(row['physical_page']))].append((str(p.relative_to(ROOT)),row))

evidence = collections.defaultdict(list)
def add(key,page,priority,method,source,finding='',reviewer='',expected=None,reason='',original=None):
    if key not in pubs or int(page) not in pubs[key]['viewed_pages']: return
    evidence[(key,int(page))].append(dict(priority=priority,method=method,source=source,finding=finding,reviewer=reviewer,expected=expected,reason=reason,original=original))

for key,p in pubs.items():
    for page in p['viewed_pages']:
        for source,row in by_hash_page[(p['sha256'],page)]:
            expected=row.get('image_sha256') or None
            img=ROOT/row.get('image','')
            if not expected and img.is_file(): expected=sha(img.read_bytes())
            add(key,page,100,'restored_current_actual_review_row',source,row.get('finding',''),row.get('reviewer',''),expected,row.get('reason',''),row)

flat_carries = ['I_SHARED_REVIEW_CARRY.json','I_DISPLAY_TAIL_REVIEW_CARRY.json',
 'II_FULL_SHARED_REVIEW_CARRY.json','II_EN_LOCATOR28_REVIEW_CARRY.json','II_FR_LOCATOR28_REVIEW_CARRY.json',
 'III_VI_SHARED_REVIEW_CARRY.json','VI_104_CONTEXT_CARRY.json','V_VISUAL_CARRY_SHARED.json']
for name in flat_carries:
    path='edition/reports/'+name
    if not (ROOT/path).exists(): continue
    for e in read_json(path).get('evidence',[]):
        key=Path(e.get('pdf','')).stem
        if key not in pubs or e.get('current_pdf_sha256')!=pubs[key]['sha256']: continue
        page=int(e['physical_page']); prior=by_hash_page.get((e.get('previous_pdf_sha256'),page),[])
        rr=next((r for src,r in prior if src==e.get('previous_plan')), prior[0][1] if prior else {})
        finding=rr.get('finding','')
        if not finding: finding='Prior actual-view transfer is explicitly recorded for this page; original per-page finding wording was not recovered.'
        add(key,page,80,'recorded_exact_raster_carry',path,finding,e.get('reviewer') or rr.get('reviewer',''),e.get('rendered_image_sha256'),rr.get('reason',''),rr)

for name in ['III_FRONT_REVIEW_CARRY.json','IV_FRONT_REVIEW_CARRY.json','W_FRONT_REVIEW_CARRY.json']:
    path='edition/reports/'+name
    for doc in read_json(path)['pdfs']:
        key=doc['pdf']; assert doc['new_pdf_sha256']==pubs[key]['sha256']
        for e in doc['pages']:
            if not e.get('carried'): continue
            prior=by_hash_page.get((doc['old_pdf_sha256'],int(e['old_physical_page'])),[])
            rr=prior[0][1] if prior else {}
            add(key,e['new_physical_page'],90,'recorded_folio_only_or_full_raster_carry',path,e.get('prior_actual_finding',''),rr.get('reviewer',''),e['new_image_sha256'],rr.get('reason',''),rr)

standard_actual_bindings={Path(x['pdf']).stem:x for x in read_json('edition/reports/III_IV_FRONT_STANDARD_VISUAL_REVIEW.json')['pdfs']}
for name in ['III_FRONT_STANDARD_ACTUAL_VIEWS.json','IV_FRONT_STANDARD_ACTUAL_VIEWS.json']:
    path='edition/reports/'+name
    if not (ROOT/path).exists(): continue
    for e in read_json(path):
        key=e['stem']; binding=standard_actual_bindings[key]
        assert e.get('pdf_sha256',binding['pdf_sha256'])==pubs[key]['sha256'] and e['viewed']
        assert set(e['pages'])<=set(binding['fresh_actual_pages'])
        for page in e['pages']:add(key,page,95,'retained_grouped_actual_view',path,e['finding'],'standard')

path='edition/reports/W_FRONT_FINAL_VISUAL_REVIEW.json'
for e in read_json(path)['actual_views']:
    key=Path(e['pdf']).stem; assert e['pdf_sha256']==pubs[key]['sha256']
    add(key,e['page'],110,'retained_page_actual_view',path,e['finding'],e['reviewer'],e['image_sha256'])

path='edition/reports/V_SHARED_FINAL_VISUAL_REVIEW.json'; vd=read_json(path)
for e in vd['pdfs']:
    key=Path(e['pdf']).stem; assert e['pdf_sha256']==pubs[key]['sha256']
    for page in e['fresh_actual_pages']:
        add(key,page,70,'retained_listed_actual_view_with_group_findings',path,'Recorded group findings: '+' '.join(vd['findings']),'english')

path='edition/reports/II_EN_READING_LOCATOR28_VISUAL.json'; dd=read_json(path)
assert dd['pdf_sha256']==pubs['II_EN_reading']['sha256']
for page in dd['fresh_actual_full_page_views']:
    add('II_EN_reading',page,70,'retained_listed_actual_view',path,'The exact final page is listed among the four fresh actual full-page inspections after the locator-spacing repair; the recorded status is PASS.','map')

path='edition/reports/CANCELED_DISPLAY_34_150.json'; cd=read_json(path)
for e in cd['new_reading_book_visual_review']['visual_evidence']:
    key=Path(e['plan']).name.removesuffix('_review_plan.tsv')
    for page in e['physical_pages']:
        add(key,int(page),70,'retained_listed_actual_contact_view',path,'The exact final page is listed in the actual contact inspection following the34/150 canceled-display repair; the recorded review status is PASS.','map')

# Keep precise surviving low-fill findings, including the sample section.
tp=ED/'TYPESETTING.md'; inputs['edition/TYPESETTING.md']=sha(tp.read_bytes())
low={}; section=''; sample=False
for line in tp.read_text().splitlines():
    if line.startswith('## Sample'): sample=True
    m=re.match(r'\*\*([A-ZIVW]+_(?:EN|FR)_[a-z]+)\.\*\*',line)
    if m:section=('SAMPLE/' if sample else '')+m.group(1)
    m=re.match(r'- Physical page (\d+): (.*)',line)
    if m and section:low[(section,int(m.group(1)))]=m.group(2)

book_attestations={
 'I':'I_SHARED_VISUAL_REVIEW.json','II':'II_ROOT_FINAL_VISUAL_REVIEW.json',
 'III':'III_FR_FULL_ROOT_VISUAL_REVIEW.json','IV':'IV_FRONT_ROOT_VISUAL_REVIEW.json',
 'V':'V_SHARED_FINAL_VISUAL_REVIEW.json','VI':'VI_FINAL_VISUAL_REVIEW.json','W':'W_FRONT_FINAL_VISUAL_REVIEW.json'}
for name in set(book_attestations.values()):read_json('edition/reports/'+name)

preserved=[]
def preserve(p):
    if not p.is_file(): return
    data=p.read_bytes(); digest=sha(data)
    rel=p.relative_to(ROOT)
    dst=REC/'previous_versions'/rel.parent/(p.name+'.'+digest[:12])
    if not dst.exists():dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(data)
    preserved.append({'path':str(rel),'sha256':digest,'preserved':str(dst.relative_to(ROOT))})

report={'pass':False,'method':'Recovery of recorded actual inspections, not new visual inspection. Exact current PDF hashes and all selected-page identities are required. Page-level findings and hashes take precedence; otherwise surviving exact-PDF/page-list attestations and their original scope are stated explicitly.',
 'original_gates_modified':False,'new_actual_views_claimed':0,'pdfs':[],'pages':[],'problems':[],
 'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
counts=collections.Counter();checked=0
fields=['pdf','pdf_sha256','physical_page','reason','image','viewed','reviewer','review_status','finding','visual_evidence','image_sha256','low_fill_classification','recovery_method','recovery_evidence']

for key,p in pubs.items():
    integ=integrated[key]; stem=Path(key).name
    canonical=ROOT/integ['canonical_plan']; canonical.parent.mkdir(parents=True,exist_ok=True)
    exact_existing=canonical.exists() and sha(canonical.read_bytes())==integ['canonical_plan_sha256']
    output_rows=[]; doc=fitz.open(p['pdf_path']); assert len(doc)==p['pages']
    source_name=integ.get('source_plan',integ['canonical_plan'])
    source_rows=plans.get(source_name,[]); source_by_page={int(r['physical_page']):r for r in source_rows}
    for page in p['viewed_pages']:
        choices=sorted(evidence[(key,page)],key=lambda x:x['priority'],reverse=True)
        if choices: ev=choices[0]
        else:
            att='edition/reports/'+book_attestations.get(stem.split('_')[0],'FINAL_VISUAL_REVIEW_INTEGRATION.json')
            ev=dict(method='retained_exact_pdf_selected_page_attestation',source=att,finding='Prior actual-view acceptance for this exact PDF and physical page is preserved in PUBLICATION_GATE.json and FINAL_VISUAL_REVIEW_INTEGRATION.json. The original per-page finding wording was not recovered; no new visual inspection is claimed.',reviewer='record recovery from prior reviewers',expected=None,reason='',original=None)
        if (key,page) in low: ev=dict(ev,finding=low[(key,page)])
        img=(ROOT/source_by_page[page]['image']) if exact_existing and page in source_by_page else canonical.parent/f'{stem}_{page:04d}.png'
        img.parent.mkdir(parents=True,exist_ok=True)
        pix=doc[page-1].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False)
        data=pix.tobytes('png'); del pix
        digest=sha(data)
        expected=set(x['expected'] for x in choices if x.get('expected'))
        if expected and digest not in expected:
            report['problems'].append({'pdf':key,'page':page,'kind':'recorded_raster_hash_mismatch','actual':digest,'expected':sorted(expected)})
        if expected:checked+=1
        if not img.exists() or sha(img.read_bytes())!=digest:
            preserve(img);img.write_bytes(data)
        reason=ev.get('reason') or source_by_page.get(page,{}).get('reason') or 'Required selected page retained in the pre-loss publication gate'
        finding=ev['finding'] or 'The surviving record confirms prior actual inspection; original finding prose was not retained.'
        row=dict(pdf=stem,pdf_sha256=p['sha256'],physical_page=str(page),reason=reason,image=str(img.relative_to(ROOT)),viewed='yes',reviewer=ev.get('reviewer') or 'prior reviewer (see retained evidence)',review_status='reviewed',finding=finding,visual_evidence='Recovered prior inspection; exact PDF SHA and selected-page identity retained. '+ev['source'],image_sha256=digest,low_fill_classification=low.get((key,page),''),recovery_method=ev['method'],recovery_evidence=ev['source'])
        output_rows.append(row);counts[ev['method']]+=1
        report['pages'].append({'pdf':key,'pdf_sha256':p['sha256'],'physical_page':page,'image_sha256':digest,'recorded_image_hashes':sorted(expected),'recorded_image_hash_match':digest in expected if expected else None,'method':ev['method'],'evidence':ev['source'],'finding_recovered':finding})
    doc.close()
    # Preserve byte-exact restored canonical plans (the four sample forms).
    if not exact_existing:
        preserve(canonical)
        with canonical.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(output_rows)
    source=ROOT/source_name
    if source!=canonical:
        exact_source=source.exists() and sha(source.read_bytes())==integ.get('source_plan_sha256')
        source.parent.resolve().mkdir(parents=True,exist_ok=True)
        if not exact_source:preserve(source)
        source_out=[]
        for row in output_rows:
            rr=dict(row);srcimg=source.parent/Path(row['image']).name;canonimg=ROOT/row['image']
            if not srcimg.exists() or sha(srcimg.read_bytes())!=row['image_sha256']:
                preserve(srcimg)
                if srcimg.exists():srcimg.unlink()
                try:os.link(canonimg,srcimg)
                except OSError:shutil.copyfile(canonimg,srcimg)
            rr['image']=str(srcimg.relative_to(ROOT));source_out.append(rr)
        if not exact_source:
            with source.open('w',newline='') as f:
                w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(source_out)
    got=rows(canonical);assert {int(x['physical_page']) for x in got}==set(p['required_review_pages'])
    assert all(accepted(x) and x['pdf_sha256']==p['sha256'] for x in got)
    report['pdfs'].append({'pdf':key,'pdf_sha256':p['sha256'],'selected_pages':len(got),'accepted_pages':len(got),'original_lost_canonical_sha256':integ['canonical_plan_sha256'],'recovered_canonical_sha256':sha(canonical.read_bytes()),'canonical':str(canonical.relative_to(ROOT)),'original_plan_bytes_restored':exact_existing,'source_plan':str(source.relative_to(ROOT)),'current_required_target_set_exact':True})
    print(key,len(got),'recovered',flush=True)

report.update(pass_=not report['problems'],selected_pages=len(report['pages']),recorded_raster_hash_checks=checked,methods=dict(counts),preserved_versions=preserved,source_evidence_sha256=inputs)
report['pass']=report.pop('pass_')
report['errors']=list(report['problems'])
report['publication_pdfs']=len(report['pdfs'])
report['accepted_pages']=sum(x['accepted_pages'] for x in report['pdfs'])
report['all_preserved_version_files']=[{'path':str(x.relative_to(ROOT)),'sha256':sha(x.read_bytes())} for x in sorted((REC/'previous_versions').rglob('*')) if x.is_file()]
(REP/'RECOVERY_VISUAL_REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'pass':report['pass'],'pdfs':len(report['pdfs']),'pages':len(report['pages']),'recorded_raster_checks':checked,'methods':dict(counts),'problems':len(report['problems'])}),flush=True)
if report['problems']:raise SystemExit(1)
