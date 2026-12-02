#!/usr/bin/env python3
"""Independently compare PDF annotations, source marks, logs, and sheet bounds.

This program reads the PDF objects, not just the TeX link counter. A source mark
can have several physical rectangles and nested marks can share a rectangle.
The audit therefore reports both annotation count and unique source coverage.
"""
import argparse, csv, hashlib, json, re
from collections import Counter
from pathlib import Path
import fitz

OUT=Path(__file__).resolve().parents[1]

def rows(path):
    with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

def log_data(path):
    if not path.exists():return {'exists':False}
    text=path.read_text(errors='replace')
    boxes=[]
    for m in re.finditer(r'Overfull \\([hv])box \(([\d.]+)pt too (wide|high)\)([^\n]*)',text):
        nums=re.search(r'(?:at lines? (\d+)(?:--(\d+))?|detected at line (\d+))',m[4])
        line=(int(nums[2] or nums[1]) if nums[1] is not None else int(nums[3])) if nums else None
        boxes.append({'axis':m[1],'pt':float(m[2]),'line':line,'message':m[0]})
    return {'exists':True,'completed':'Output written on ' in text,'overfull':boxes,
            'over_2pt':[x for x in boxes if x['pt']>2],
            'missing_characters':re.findall(r'^.*Missing character:.*$',text,re.M),
            'audit':re.findall(r'AR-AUDIT[^\n]*',text),
            'rerun_warnings':re.findall(r'^.*(?:Rerun to get|Label\(s\) may have changed|undefined references).*$',text,re.M)}

def audit(name,pages):
    language='FR' if '_FR_' in name else 'EN'
    stem=name.rsplit('_',1)[0];reading=name.endswith(('_lecture','_reading'))
    expected=rows(OUT/'reports'/(stem+'_source_marks.tsv'))
    expected={x['source_id']:x for x in expected if not reading or x['visible_in_reading']=='1'}
    runtime=rows(OUT/(name+'.ar-links.tsv'))
    by_id={int(x['marker']):x for x in runtime}
    source_runtime={x['source_id']:x for x in runtime}
    book_pages=rows(OUT/'reports'/(stem+'_pages.tsv'))
    tex=(OUT/(name+'.tex')).read_text();source_order=re.findall(r'^% BEGIN SOURCE (\S+)',tex,re.M)
    pdfpath=OUT/(name+'.pdf');doc=fitz.open(pdfpath)
    annotations=0;direct_ids=set();covered_ids=set();wrong=[];nonpositive=[];ink=[];colors=0;gray_rounding=[]
    observed_scan_pages={};pdf_rectangles=Counter()
    def cover(marker,seen=None):
        seen=set() if seen is None else seen
        if marker in seen or marker not in by_id:return
        seen.add(marker);covered_ids.add(marker)
        parent=int(by_id[marker]['parent'])
        if parent:cover(parent,seen)
    for number,page in enumerate(doc,1):
        w,h=page.rect.width,page.rect.height
        for kind,bbox in page.get_bboxlog():
            if kind=='ignore-text':continue
            x0,y0,x1,y1=bbox
            # MuPDF's analytical bounding boxes may differ by a subpixel from
            # the rasterized boundary. A quarter point is the audit tolerance.
            if x0<-.25 or y0<-.25 or x1>w+.25 or y1>h+.25:
                ink.append({'physical_page':number,'kind':kind,'bbox':[round(v,3) for v in bbox],'sheet':[round(w,3),round(h,3)]})
        if reading:
            for block in page.get_text('dict')['blocks']:
                for line in block.get('lines',[]):
                    for span in line.get('spans',[]):
                        c=span.get('color',0);r=(c>>16)&255;g=(c>>8)&255;b=c&255
                        # DeviceGray can become (127,128,127) during MuPDF's
                        # float-to-sRGB conversion. Match the vector tolerance.
                        if max(r,g,b)-min(r,g,b)>1:colors+=1
                        elif r!=g or g!=b:
                            gray_rounding.append({'physical_page':number,'text':span['text'],'rgb':[r,g,b],'bbox':list(span['bbox'])})
            for drawing in page.get_drawings():
                for key in ['color','fill']:
                    color=drawing.get(key)
                    if color is not None and len(color)==3 and max(color)-min(color)>1/255:colors+=1
        for link in page.get_links():
            xref=link.get('xref',0)
            if not xref:continue
            typ,nm=doc.xref_get_key(xref,'NM')
            if typ!='string' or not nm.startswith('AR'):continue
            annotations+=1
            ids=[int(x) for x in nm[2:].split(',') if x]
            rect=link['from']
            if rect.width<=0 or rect.height<=0:nonpositive.append({'page':number,'nm':nm,'rect':list(rect)})
            uri=link.get('uri','')
            for marker in ids:
                direct_ids.add(marker);cover(marker);pdf_rectangles[marker]+=1
                if marker not in by_id:wrong.append({'page':number,'marker':marker,'reason':'marker absent from runtime log'});continue
                r=by_id[marker];source_page=f"{r['cote']}_scan{int(r['scan']):03d}"
                expected_url=pages[source_page]["archive's viewer"]
                observed_scan_pages.setdefault(source_page,set()).add(number)
                if uri!=expected_url:wrong.append({'page':number,'marker':marker,'actual':uri,'expected':expected_url})
    covered_sources={by_id[x]['source_id'] for x in covered_ids}
    runtime_sources=set(source_runtime)
    missing_runtime=sorted(set(expected)-runtime_sources)
    missing_pdf=sorted(set(expected)-covered_sources)
    zero_runtime=[x['source_id'] for x in runtime if int(x['linked_runs'])==0 and x['source_id'] in expected]
    audit_log=log_data(OUT/(name+'.log'));initial=log_data(OUT/'logs'/(name+'.initial.log'))
    source_sha_errors=[]
    for p in book_pages:
        if language=='EN':
            path=OUT/'english_new'/pages[p['page']]['cote']/(p['page']+'.tex')
            if hashlib.sha256(path.read_bytes()).hexdigest()!=p['sha256']:source_sha_errors.append(p['page'])
    result={'edition':name,'pdf_sha256':hashlib.sha256(pdfpath.read_bytes()).hexdigest(),
        'physical_pages':len(doc),'source_pages':len(book_pages),'source_order_matches':source_order==[x['page'] for x in book_pages],
        'source_sha_errors':source_sha_errors,'source_marks_expected':len(expected),'runtime_markers':len(runtime),
        'pdf_source_annotations':annotations,'directly_annotated_markers':len(direct_ids),'covered_source_marks':len(set(expected)&covered_sources),
        'missing_runtime_markers':missing_runtime,'missing_pdf_source_marks':missing_pdf,'zero_runtime_links':zero_runtime,
        'wrong_scan_urls':wrong,'nonpositive_link_rectangles':nonpositive,
        'scans_with_links':len(observed_scan_pages),'source_pages_without_links':sorted(set(source_order)-set(observed_scan_pages)),
        'ink_outside_sheet':ink,'colored_reading_text_spans':colors,
        'grayscale_rounding_text_spans':gray_rounding,'grayscale_channel_tolerance':1/255,
        'before':initial,'after':audit_log}
    result['passed']=bool(audit_log.get('completed')) and not any([audit_log.get('over_2pt'),audit_log.get('missing_characters'),missing_runtime,missing_pdf,zero_runtime,wrong,nonpositive,ink,colors,source_sha_errors,result['source_pages_without_links']]) and result['source_order_matches']
    return result

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('editions',nargs='*');ap.add_argument('--source',type=Path,default=OUT.parent/'archive_work');ap.add_argument('--report',default='BOOK_AUDIT.json');ap.add_argument('--allow-incomplete',action='store_true');a=ap.parse_args()
    pages={x['page']:x for x in rows(a.source/'records/PAGES.tsv')}
    names=a.editions or sorted(p.stem for p in OUT.glob('AR*.pdf'))
    results=[]
    for name in names:
        result=audit(name,pages);results.append(result)
        print(name,'PASS' if result['passed'] else 'REVIEW','pages',result['physical_pages'],'marks',result['covered_source_marks'],'/',result['source_marks_expected'],'overfull>2',len(result['after'].get('over_2pt',[])),'ink',len(result['ink_outside_sheet']),flush=True)
    (OUT/'reports'/a.report).write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    if not a.allow_incomplete and any(not x['passed'] for x in results):raise SystemExit(1)

if __name__=='__main__':main()
