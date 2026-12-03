#!/usr/bin/env python3
"""Find actual text/vector ink beyond each physical PDF sheet, including rotations."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import fitz

def outside(rect, page, tolerance=2.0):
    return max(page.x0-rect.x0, page.y0-rect.y0, rect.x1-page.x1, rect.y1-page.y1, 0.0) > tolerance

def visible(drawing):
    for color_key, opacity_key in [('color','stroke_opacity'),('fill','fill_opacity')]:
        color = drawing.get(color_key)
        if color is not None and drawing.get(opacity_key, 1) > 0 and min(color) < .999:
            return True
    return False

def painted_bounds(drawing):
    """Tight path bounds: a cubic's control points are not painted extrema."""
    points=[]
    for item in drawing.get('items',[]):
        if item[0]=='l':
            points.extend([item[1],item[2]])
        elif item[0]=='c':
            p=item[1:5];ts={0.0,1.0}
            for axis in (0,1):
                a=-p[0][axis]+3*p[1][axis]-3*p[2][axis]+p[3][axis]
                b=3*p[0][axis]-6*p[1][axis]+3*p[2][axis]
                c=-3*p[0][axis]+3*p[1][axis]
                aa,bb,cc=3*a,2*b,c
                if abs(aa)<1e-12:
                    roots=[-cc/bb] if abs(bb)>1e-12 else []
                else:
                    disc=bb*bb-4*aa*cc
                    roots=[(-bb+math.sqrt(max(disc,0)))/(2*aa),(-bb-math.sqrt(max(disc,0)))/(2*aa)] if disc>=0 else []
                ts.update(t for t in roots if 0<t<1)
            for t in ts:
                points.append(tuple((1-t)**3*p[0][axis]+3*(1-t)**2*t*p[1][axis]+3*(1-t)*t*t*p[2][axis]+t**3*p[3][axis] for axis in (0,1)))
        elif item[0]=='re':
            r=item[1];points.extend([r.tl,r.tr,r.bl,r.br])
        elif item[0]=='qu':
            q=item[1];points.extend([q.ul,q.ur,q.ll,q.lr])
        else:
            return fitz.Rect(drawing['rect'])
    if not points:
        return fitz.Rect(drawing['rect'])
    return fitz.Rect(min(p[0] for p in points),min(p[1] for p in points),max(p[0] for p in points),max(p[1] for p in points))

def audit(path):
    doc = fitz.open(path)
    failures = []
    for number, page in enumerate(doc, 1):
        # The default extraction clip is the physical sheet and would hide
        # exactly the off-sheet glyphs that this audit must detect.
        for block in page.get_text('dict', clip=fitz.INFINITE_RECT())['blocks']:
            for line in block.get('lines', []):
                for span in line.get('spans', []):
                    if not span.get('text','').strip():
                        continue
                    rect = fitz.Rect(span['bbox']) * page.rotation_matrix
                    if outside(rect, page.rect):
                        failures.append({'page':number,'kind':'text','text':span['text'],
                                         'physical_bbox':list(rect),'physical_page_rect':list(page.rect)})
        for drawing in page.get_drawings():
            if not visible(drawing):
                continue
            rect = painted_bounds(drawing) * page.rotation_matrix
            if outside(rect, page.rect):
                failures.append({'page':number,'kind':'vector','physical_bbox':list(rect),
                                 'physical_page_rect':list(page.rect),'path_commands':len(drawing.get('items',[]))})
    return {'pdf':path.name,'pdf_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'pages':len(doc),'tolerance_pt':2,'outside_ink':failures,'pass':not failures}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf-dir', type=Path, action='append', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--fail-on-review', action='store_true')
    args = parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    results = []
    for directory in args.pdf_dir:
        for path in sorted(directory.glob('*.pdf')):
            result = audit(path)
            result['group']=directory.name
            name = directory.name + '__' + path.stem + '.json'
            (args.output/name).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
            results.append(result)
            print(json.dumps({'group':directory.name,'pdf':path.name,'outside_ink':len(result['outside_ink'])}),flush=True)
    (args.output/'SUMMARY.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    if args.fail_on_review and any(not result['pass'] for result in results):
        raise SystemExit(1)

if __name__=='__main__':
    main()
