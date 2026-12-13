#!/usr/bin/env python3
"""Proposed full-page A geometry/navigation audit and render, with no view credit.

Five navigation parsing functions are copied verbatim from the reviewed C5
Chapter3 navigation driver. The pinned geometry helper is imported read-only.
"""
from pathlib import Path
import argparse, importlib.util, json, re, sys, unicodedata
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import fitz
import c5_a_build as build
A=build.A
OUT=build.OUT
HELPER=A.parent/'TOME_III_B/code/c4_chapter5_pdf_tools.py'
HELPER_SHA='1df16cd96148f44b4eb225aaf86c1a0de70db94e6e43977f2ab747749d019356'

def braced(text, index):
    """Return one balanced TeX group, respecting escaped literal braces."""
    assert text[index] == '{', (index, text[index:index + 40])
    start = index + 1
    depth = 1
    index += 1
    while index < len(text):
        char = text[index]
        if char == '\\':
            index += 2
            continue
        if char == '{': depth += 1
        if char == '}': depth -= 1
        if depth == 0: return text[start:index], index + 1
        index += 1
    raise AssertionError('Unterminated TeX group')

def aux_labels(text):
    labels = {}
    duplicates = []
    for match in re.finditer(r'\\newlabel\{', text):
        label, end = braced(text, match.end() - 1)
        if end >= len(text) or text[end] != '{':
            continue
        body, end = braced(text, end)
        groups = []
        index = 0
        while index < len(body):
            if body[index].isspace():
                index += 1
                continue
            if body[index] != '{':
                break
            value, index = braced(body, index)
            groups.append(value)
        if len(groups) < 4:
            continue
        if label in labels:
            duplicates.append(label)
        labels[label] = {'number': groups[0], 'printed_page': groups[1],
                         'title': groups[2], 'destination': groups[3]}
    return labels, duplicates

def normalized(text):
    return ' '.join(unicodedata.normalize('NFKC', text).split())

def check_markers(document, aux, markers):
    names = document.resolve_names()
    page_labels = {}
    for index, page in enumerate(document):
        page_labels.setdefault(page.get_label(), []).append(index + 1)
    rows = []
    failures = []
    for source in markers:
        row = dict(source)
        label = source['label']
        if label not in aux:
            failures.append({'label': label, 'reason': 'Missing aux label'})
            rows.append(row | {'valid': False})
            continue
        item = aux[label]
        row.update(item)
        printed_candidates = page_labels.get(item['printed_page'], [])
        row['physical_pages_with_printed_label'] = printed_candidates
        target = names.get(item['destination'])
        row['resolved_destination'] = target
        valid = target is not None and isinstance(target.get('page'), int) and 0 <= target['page'] < len(document)
        physical = target['page'] + 1 if valid else None
        row['destination_physical_page'] = physical
        row['physical_page'] = printed_candidates[0] if len(printed_candidates) == 1 else None
        if not valid:
            failures.append({'label': label, 'reason': 'Missing or invalid PDF named destination', 'destination': item['destination']})
        elif physical not in printed_candidates:
            failures.append({'label': label, 'reason': 'PDF link lands on a different page from the aux label',
                             'aux_printed_page': item['printed_page'], 'aux_physical_pages': printed_candidates,
                             'destination_physical_page': physical, 'destination': item['destination']})
            valid = False
        elif len(printed_candidates) != 1:
            failures.append({'label': label, 'reason': 'Ambiguous printed-page label', 'candidates': printed_candidates})
            valid = False
        if source['heading_check_required'] and physical:
            pattern = r'\b' + re.escape(source['kind'].capitalize()) + r'\s*' + re.escape(item['number']) + r'\b'
            seen = bool(re.search(pattern, normalized(document[physical - 1].get_text())))
            row['printed_heading_text_found'] = seen
            if not seen:
                failures.append({'label': label, 'reason': 'Expected numbered heading not found in destination-page text',
                                 'expected': source['kind'].capitalize() + ' ' + item['number'], 'physical_page': physical})
                valid = False
        row['valid'] = valid
        rows.append(row)
    return rows, failures

def plain_link(link):
    """Keep any failing link serializable without losing its geometry."""
    return {key: list(value) if isinstance(value, (fitz.Point, fitz.Rect)) else value
            for key, value in link.items()}


def helper():
    assert build.sha(HELPER)==HELPER_SHA
    spec=importlib.util.spec_from_file_location('c5_a_pinned_geometry_helper',HELPER)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def build_input(edition,attempt,freeze_hash):
    path=OUT/f'{edition}_attempt{attempt}_BUILD.json';r=json.loads(path.read_text())
    assert r['build_clean'] and r['source_freeze_sha256']==freeze_hash and r['source_unchanged_during_build']
    pdf=Path(r['pdf_path']);assert build.sha(pdf)==r['pdf_sha256']
    for row in r['support_files']:assert build.sha(Path(row['path']))==row['sha256']
    return path,r,pdf

def audit(args):
    frozen=build.checked_freeze(args.freeze,args.freeze_sha256);geom=helper()
    folder=OUT/f'REVIEW_attempt{args.attempt}_review{args.review}';assert not folder.exists()
    folder.mkdir();failures=[];results={};source_maps=[];number_maps=[]
    chapter_markers=[]
    for name,item in frozen['chapter_structure'].items():
        labelled={x['label']:x for x in item['numbered']}
        for label in item['labels']:
            data=labelled.get(label)
            chapter_markers.append(dict(label=label,kind=data['kind'] if data else 'source anchor',heading_check_required=bool(data),source_file=name))
    for edition in build.EDITIONS:
        receipt,r,pdf=build_input(edition,args.attempt,args.freeze_sha256);assert r['source_hashes']==frozen['source_hashes'];source_maps.append(r['source_hashes'])
        doc,pages,lines,graphics,edges=geom.collect(pdf,edition+' initial Tome A')
        edge_flags=[];physical_flags=[];modal=edges.most_common(1)[0] if edges else None
        if not modal:failures.append(dict(edition=edition,reason='No measured body right-edge mode is available.'))
        for index,page in enumerate(doc):
            right=page.rect.width-27*72/25.4;left=27*72/25.4
            if modal and abs(modal[0]-right)>.25 and index==0:
                failures.append(dict(edition=edition,reason='Measured body edge does not match frozen 27mm geometry.',measured=modal[0],expected=right))
            for line in lines[index]:
                x0,y0,x1,y1=line['bbox']
                if line['text'].strip() and 65<=y0<page.rect.height-65 and (x1>right+4 or x0<left-4):
                    edge_flags.append(dict(physical_page=index+1,expected_left=left,expected_right=right,**line))
            for obj in [dict(kind='text',**x) for x in lines[index] if x['text'].strip()]+graphics[index]:
                x0,y0,x1,y1=obj['bbox']
                if x0<-.5 or y0<-.5 or x1>page.rect.width+.5 or y1>page.rect.height+.5:
                    physical_flags.append(dict(physical_page=index+1,**obj))
        aux=next(Path(x['path']) for x in r['support_files'] if Path(x['path']).name==edition+'.aux')
        labels,duplicates=aux_labels(aux.read_text());markers=chapter_markers+[dict(label=x,kind='additional aux anchor',heading_check_required=False) for x in labels if x not in {q['label'] for q in chapter_markers}]
        navigation,nav_errors=check_markers(doc,labels,markers);names=doc.resolve_names();links_checked=0;bad_links=[]
        for index,page in enumerate(doc):
            for link in page.get_links():
                kind=link.get('kind')
                if kind not in (fitz.LINK_GOTO,fitz.LINK_NAMED):continue
                links_checked+=1;target=link.get('page');name=link.get('nameddest')
                if not isinstance(target,int) or not 0<=target<len(doc):
                    bad_links.append(dict(physical_page=index+1,reason='Unresolved or invalid internal destination',link=plain_link(link)))
                elif name is not None and (name not in names or names[name].get('page')!=target):
                    bad_links.append(dict(physical_page=index+1,reason='Named destination disagrees with link page',link=plain_link(link)))
        errors=nav_errors+[dict(label=x,reason='Duplicate aux label') for x in duplicates]
        errors += [dict(reason='Invalid internal PDF link',data=x) for x in bad_links]
        errors += [dict(reason='Text exceeds frozen body edge allowance',data=x) for x in edge_flags]
        errors += [dict(reason='Object extends outside physical page',data=x) for x in physical_flags]
        failures.extend(dict(edition=edition,**x) for x in errors)
        number_maps.append({x['label']:labels[x['label']]['number'] for x in chapter_markers if x['label'] in labels})
        results[edition]=dict(pdf=str(pdf),pdf_sha256=build.sha(pdf),build_receipt=str(receipt),build_receipt_sha256=build.sha(receipt),aux_path=str(aux),aux_sha256=build.sha(aux),physical_page_count=len(doc),
            measured_body_edge_mode=modal,all_page_geometry=pages,body_edge_flags=edge_flags,physical_page_edge_flags=physical_flags,navigation=navigation,internal_links_checked=links_checked,
            required_actual_view_pages=list(range(1,len(doc)+1)),actual_viewed_pages=[],actual_images_opened=0,prior_view_transfer_count=0,errors=errors)
        doc.close()
    if source_maps[0]!=source_maps[1] or number_maps[0]!=number_maps[1]:failures.append(dict(reason='Two-edition shared source or source-label numbering mismatch'))
    build.checked_freeze(args.freeze,args.freeze_sha256)
    report=dict(at_utc=build.now(),execution_identity=args.identity,driver_author=build.AUTHOR,source_freeze=str(args.freeze),source_freeze_sha256=args.freeze_sha256,
        geometry_helper=str(HELPER),geometry_helper_sha256=HELPER_SHA,review_driver_sha256=build.sha(Path(__file__)),editions=results,blocking_findings=failures,
        automated_geometry_navigation_pass=not failures,actual_visual_acceptance=False,all_pages_require_actual_views=True,mathematical_credit=0,source_reading_credit=0,admission=False,canonical_mutations=False,
        scope='Every physical page is measured; every source chapter label and every remaining aux label is checked against its printed page and named destination, and every internal link is validated. These are geometric/navigation checks, not a proof review or image viewing.')
    build.write(folder/'AUDIT.json',geom.stable(report));print(json.dumps(dict(receipt=str(folder/'AUDIT.json'),sha256=build.sha(folder/'AUDIT.json'),blocking_findings=len(failures),actual_images_opened=0),indent=2));return 0 if not failures else 1

def render(args):
    build.checked_freeze(args.freeze,args.freeze_sha256)
    folder=OUT/f'REVIEW_attempt{args.attempt}_review{args.review}';record=folder/'AUDIT.json'
    assert build.sha(record)==args.audit_sha256
    audit_record=json.loads(record.read_text());assert audit_record['automated_geometry_navigation_pass'] and audit_record['source_freeze_sha256']==args.freeze_sha256
    item=audit_record['editions'][args.edition];pdf=Path(item['pdf']);assert build.sha(pdf)==item['pdf_sha256']
    out=folder/args.edition;assert not out.exists();out.mkdir();images=[]
    with fitz.open(pdf) as doc:
        assert item['required_actual_view_pages']==list(range(1,len(doc)+1))
        for index,page in enumerate(doc):
            p=out/f'physical_page_{index+1:04d}.png';pix=page.get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False);pix.save(p)
            images.append(dict(physical_page=index+1,printed_label=page.get_label(),image=str(p),sha256=build.sha(p),dimensions_px=[pix.width,pix.height],actually_viewed=False))
    build.checked_freeze(args.freeze,args.freeze_sha256);assert build.sha(pdf)==item['pdf_sha256']
    result=dict(created_at_utc=build.now(),execution_identity=args.identity,driver_author=build.AUTHOR,edition=args.edition,attempt=args.attempt,source_freeze_sha256=args.freeze_sha256,pdf=str(pdf),pdf_sha256=item['pdf_sha256'],audit=str(record),audit_sha256=args.audit_sha256,
        dpi=108,images=images,image_count=len(images),actual_images_opened=0,actual_visual_acceptance=False,mathematical_credit=0,canonical_mutations=False)
    build.write(out/'RENDER_MANIFEST.json',result);print(json.dumps(dict(manifest=str(out/'RENDER_MANIFEST.json'),sha256=build.sha(out/'RENDER_MANIFEST.json'),rendered_pages=len(images),actual_images_opened=0),indent=2))

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='operation',required=True)
    for name in ('audit','render'):
        q=sub.add_parser(name);q.add_argument('--execute',action='store_true');q.add_argument('--root-authorized',action='store_true');q.add_argument('--identity',required=True);q.add_argument('--attempt',type=int,required=True);q.add_argument('--review',type=int,default=1);q.add_argument('--freeze',type=Path,required=True);q.add_argument('--freeze-sha256',required=True)
        if name=='render':q.add_argument('--edition',choices=build.EDITIONS,required=True);q.add_argument('--audit-sha256',required=True)
    args=p.parse_args();assert args.execute and args.root_authorized and args.attempt>0 and args.review>0
    return audit(args) if args.operation=='audit' else render(args)
if __name__=='__main__':sys.exit(main())

