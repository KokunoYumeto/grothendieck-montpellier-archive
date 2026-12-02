#!/usr/bin/env python3
"""Verify source order, bilingual IDs, source hashes and the single form switch."""
import argparse, csv, hashlib, json, re
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]

def rows(path):
    with path.open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source',type=Path,default=OUT.parent/'archive_work')
    a=ap.parse_args()
    pages=rows(a.source/'records/PAGES.tsv')
    books=rows(a.source/'records/BOOKS.tsv')
    overrides=json.loads((OUT/'scripts/source_id_overrides.json').read_text())
    errors=[];results=[];moved=0;groups={}
    for row in overrides:
        groups.setdefault((row['page'],row['macro']),[]).append(row)
        moved+=row['english_id']!=row['french_id']
    for (page,macro),mapping in groups.items():
        if {r['english_id'] for r in mapping}!={r['french_id'] for r in mapping} or len({r['english_id'] for r in mapping})!=len(mapping):
            errors.append(f'Nonbijective ID map: {page}/{macro}')
    for book in books:
        key=book['book'];cotes=book['cotes'].split()
        expected=[]
        for cote in cotes:
            expected+=sorted((p['page'] for p in pages if p['cote']==cote),key=lambda p:int(p.rsplit('scan',1)[1]))
        sets={};mark_sets={};langs=[]
        for lang in ['FR','EN']:
            stem=key+'_'+lang
            master=(OUT/(stem+'_master.tex')).read_text()
            forms=['lecture','complet'] if lang=='FR' else ['reading','full']
            read=(OUT/(stem+'_'+forms[0]+'.tex')).read_text()
            full=(OUT/(stem+'_'+forms[1]+'.tex')).read_text()
            single=(master==full and master.replace('\\ARreadingfalse','\\ARreadingtrue',1)==read)
            if not single:errors.append(stem+': edition differs beyond the form switch')
            order=re.findall(r'^% BEGIN SOURCE (\S+)',master,re.M)
            if order!=expected:errors.append(stem+': source order/coverage mismatch')
            meta=rows(OUT/'reports'/(stem+'_pages.tsv'))
            if [r['page'] for r in meta]!=expected:errors.append(stem+': page metadata mismatch')
            for row in meta:
                cote=row['page'].split('_scan')[0]
                file=(a.source/'french' if lang=='FR' else OUT/'english_new')/cote/(row['page']+'.tex')
                if sha(file)!=row['sha256']:errors.append(stem+': stale source '+row['page'])
            variants=rows(OUT/'reports'/(stem+'_variants.tsv'))
            ids=[r['id'] for r in variants]
            if len(ids)!=len(set(ids)):errors.append(stem+': duplicate variant ID')
            sets[lang]={(r['id'],r['kind'],r['macro']) for r in variants}
            marks=rows(OUT/'reports'/(stem+'_source_marks.tsv'))
            mark_sets[lang]={(r['source_id'],r['kind'],r['visible_in_reading'],r['nonprinting_layout_copy']) for r in marks}
            langs.append({'language':lang,'source_pages':len(order),'omission_notices':sum(r['book_status']=='omission notice' for r in meta),'variants':len(variants),'source_marks':len(marks),'single_switch':single,'master_sha256':sha(OUT/(stem+'_master.tex'))})
        if sets['FR']!=sets['EN']:errors.append(key+': bilingual variant IDs differ')
        if mark_sets['FR']!=mark_sets['EN']:errors.append(key+': bilingual visible-mark metadata differ')
        results.append({'book':key,'cotes':cotes,'languages':langs,'bilingual_variant_ids_match':sets['FR']==sets['EN'],'bilingual_source_mark_metadata_match':mark_sets['FR']==mark_sets['EN']})
    report={'books':results,'book_groups':len(books),'annotated_masters':len(books)*2,'edition_tex_files':len(books)*4,'unique_supplied_scan_entries':sum(b['languages'][0]['source_pages'] for b in results),'omission_notices':sum(b['languages'][0]['omission_notices'] for b in results),'semantic_id_override_pages':len({r['page'] for r in overrides}),'nonidentity_ordinal_correspondences':moved,'style_sha256':sha(OUT/'style.tex'),'errors':errors,'passed':not errors}
    (OUT/'reports/MASTER_INVARIANTS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='books'},indent=2))
    if errors:raise SystemExit(1)

if __name__=='__main__':main()
