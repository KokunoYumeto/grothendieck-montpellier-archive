#!/usr/bin/env python3
"""Independent package inventory, bilingual-mark and compiled-PDF audits.

This verifies structure and generated artifacts; it is not a proof checker or a
fresh reading of the unavailable scans. Run from any directory with --source.
"""
from __future__ import annotations
import argparse, csv, hashlib, importlib.util, json, pathlib, re, collections
import fitz
from pypdf import PdfReader
ROOT=pathlib.Path(__file__).resolve().parents[1]
def rows(p):
    with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def table(p,header,data):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(header);w.writerows(data)
def count_lines(t):return len(t.replace('\r\n','\n').split('\n'))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source',required=True,type=pathlib.Path);args=ap.parse_args();src=args.source.resolve()
    pages=rows(src/'records/PAGES.tsv');books=rows(src/'records/BOOKS.tsv')
    errors=[];notes=[];pagecheck=[]
    for r in pages:
        rel=pathlib.Path(r['cote'])/(r['page']+'.tex');fr=src/'french'/rel;en=ROOT/'english_new'/rel
        if not en.exists():errors.append('Missing English '+r['page']);continue
        a,b=fr.read_text(),en.read_text();la,lb=count_lines(a),count_lines(b)
        same_original=(src/'english'/rel).exists() and en.read_bytes()==(src/'english'/rel).read_bytes()
        own=r['state of the English']=='already English'
        if la!=lb:errors.append(f'Line count {r["page"]}: {la}/{lb}')
        if own and en.read_bytes()!=fr.read_bytes():errors.append('Already-English source changed '+r['page'])
        pagecheck.append([r['page'],la,lb,'OK' if la==lb else 'FAIL',own,same_original,hashlib.sha256(en.read_bytes()).hexdigest()])
    expected={f"{r['cote']}/{r['page']}.tex" for r in pages};actual={str(p.relative_to(ROOT/'english_new')) for p in (ROOT/'english_new').rglob('*.tex')}
    if expected!=actual:errors.append('English filename set mismatch')
    table(ROOT/'qa/PAGE_INVENTORY.tsv',['page','French lines','English lines','line check','already English','unchanged from supplied English','English SHA256'],pagecheck)
    manifest=[]
    for r in rows(src/'MANIFEST.tsv'):
        p=src/r['file'];good=p.exists() and p.stat().st_size==int(r['bytes']) and hashlib.sha256(p.read_bytes()).hexdigest().startswith(r['sha256 (16)'])
        manifest.append([r['file'],good]);
        if not good:errors.append('Source manifest mismatch '+r['file'])
    table(ROOT/'qa/SOURCE_MANIFEST_CHECK.tsv',['file','verified'],manifest)
    coverage=[];pdfs=[];linkrows=[];bounds=[];marks=[]
    for book in books:
        key=book['book'];cs=book['cotes'].split();order={c:i for i,c in enumerate(cs)}
        pp=sorted([r for r in pages if r['cote'] in cs],key=lambda r:(order[r['cote']],int(r['scan'])));want=[r['page'] for r in pp]
        langsets={}
        invp=ROOT/'records'/f'{key}_marks.tsv'
        if invp.exists():
            inv=rows(invp)
            for lang in ['FR','EN']:
                ii=[r for r in inv if r['language']==lang];langsets[lang]={r['source_id'] for r in ii}
                cnt=collections.Counter(r['kind'] for r in ii)
                for kind,n in cnt.items():marks.append([key,lang,kind,n])
            if langsets['FR']!=langsets['EN']:errors.append('Bilingual source ID set mismatch '+key)
        for lang in ['FR','EN']:
            master=ROOT/f'{key}_{lang}_master.tex'
            if not master.exists():errors.append('Missing master '+master.name);continue
            t=master.read_text();found=re.findall(r'\\ARscanbegin\{([^}]+)\}',t)
            good=found==want;coverage.append([key,lang,len(want),len(found),good])
            if not good:errors.append('Master page order/coverage '+master.name)
            for form in (['lecture','complet'] if lang=='FR' else ['reading','full']):
                name=f'{key}_{lang}_{form}';p=ROOT/(name+'.pdf');logp=ROOT/'logs'/(name+'.log')
                if not p.exists() or not logp.exists():errors.append('Missing PDF/log '+name);continue
                log=logp.read_text(errors='replace');ov=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([-.\d]+)pt too (?:wide|high)\)',log)]
                missing=re.findall(r'Missing character:[^\n]*',log);ok='Output written on '+name+'.pdf' in log
                if not ok:errors.append('Incomplete PDF build '+name)
                if any(x>2 for x in ov):errors.append('Overfull >2pt '+name)
                if missing:errors.append('Missing characters '+name)
                try:d=fitz.open(p)
                except Exception as e:errors.append('Unreadable PDF '+name+': '+str(e));continue
                reader=PdfReader(p);physical=len(d);nlinks=0;named=0;uri_bad=0
                known_urls={r["archive's viewer"] for r in pp};named_ids=set()
                for n,pg in enumerate(reader.pages,1):
                    for ref in pg.get('/Annots',[]):
                        ann=ref.get_object()
                        if ann.get('/Subtype')!='/Link':continue
                        a=ann.get('/A',{});uri=a.get('/URI')
                        if uri:
                            nlinks+=1
                            if str(uri) not in known_urls:uri_bad+=1
                        nm=str(ann.get('/NM',''))
                        if nm.startswith('AR'):
                            named+=1;named_ids.update(int(z) for z in nm[2:].split(',') if z.isdigit())
                trace=ROOT/(name+'.links.tsv');tr=rows(trace) if trace.exists() else []
                linked=[r for r in tr if int(r['linked_runs'])>0];unlinked=[r for r in tr if int(r['linked_runs'])==0]
                if not trace.exists():errors.append('Missing source-link trace '+name)
                if unlinked:errors.append('Instantiated source markers without PDF links '+name)
                scans={r['source_page'] for r in linked if r['kind']=='scan'}
                if scans!=set(want):errors.append('PDF scan-link coverage '+name)
                if uri_bad:errors.append('Wrong scan URI '+name)
                for r in tr:
                    linkrows.append([name,r['source_id'],r['kind'],r['source_page'],r['linked_runs'],r['physical_pages'],int(r['marker']) in named_ids])
                audit=re.search(r'AR-AUDIT markers=(\d+) links=(\d+) unlinked=(\d+) pages=(\d+)',log)
                if audit and int(audit[2])!=named:errors.append('PDF annotation/engine link count mismatch '+name)
                # Bound checks inspect actual PDF vector/text coordinates, not only TeX boxes.
                text_bad=[];draw_bad=[]
                for i,pg in enumerate(d,1):
                    # Text/vector extraction uses unrotated PDF coordinates even
                    # when pdflscape presents the physical page with /Rotate=90.
                    w,h=pg.cropbox.width,pg.cropbox.height
                    for b in pg.get_text('dict')['blocks']:
                        if b['type']!=0:continue
                        for line in b['lines']:
                            for s in line['spans']:
                                x0,y0,x1,y1=s['bbox']
                                if x0<-.5 or y0<-.5 or x1>w+.5 or y1>h+.5:text_bad.append((i,s['text'],s['bbox']))
                    for path in pg.get_drawings():
                        r=path['rect']
                        if r.x0<-.5 or r.y0<-.5 or r.x1>w+.5 or r.y1>h+.5:draw_bad.append((i,tuple(r)))
                for z in text_bad:bounds.append([name,z[0],'text',z[1],str(z[2])])
                for z in draw_bad:bounds.append([name,z[0],'drawing','',str(z[1])])
                if text_bad or draw_bad:notes.append('Boundary review required '+name)
                pdfs.append([name,physical,len(want),len(scans),len(ov),sum(x>2 for x in ov),max(ov,default=0),len(missing),nlinks,named,len(tr),len(linked),len(unlinked),uri_bad,len(text_bad),len(draw_bad),ok])
    table(ROOT/'qa/MASTER_COVERAGE.tsv',['book','language','expected scans','master scans','exact order'],coverage)
    table(ROOT/'qa/SOURCE_MARK_COUNTS.tsv',['book','language','kind','count'],marks)
    table(ROOT/'qa/PDF_AUDIT.tsv',['book','PDF pages','expected scans','linked scans','all overfull boxes','overfull >2pt','max overfull pt','missing characters','URI links','named source link rectangles','instantiated source markers','linked markers','unlinked markers','wrong URI','out-of-sheet text','out-of-sheet vectors','complete log'],pdfs)
    table(ROOT/'qa/LINK_AUDIT.tsv',['book','source ID','kind','source page','linked runs','PDF pages','named in annotation'],linkrows)
    table(ROOT/'qa/BOUNDARY_REVIEW.tsv',['book','PDF page','type','text','bounds'],bounds)
    result={'english_pages':len(pagecheck),'masters':len(coverage),'pdfs':len(pdfs),'errors':errors,'review_notes':notes}
    (ROOT/'qa/package_audit.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=='__main__':main()
