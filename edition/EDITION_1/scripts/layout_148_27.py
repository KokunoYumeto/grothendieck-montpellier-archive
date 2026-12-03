#!/usr/bin/env python3
"""Check/promote the bounded picture-label repair on cote148 scan27.

Only the picture's declared extent, label positions/alignment, and the position
of one unchanged connector drawing change. Every drawing path, word, mark and
mathematical token is preserved by an exact inverse-transformation check.
"""
from pathlib import Path
import argparse,csv,difflib,hashlib,io,json,os,re,sys
import fitz
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from mark_projection import annotate

EDITS=[('(0,319)','(0,340)'),('(40,282)','(40,280)'),('(16,238)','(16,220)'),
       ('(16,153)','(16,130)'),('(375,319)','(625,340)'),('(397,282)','(647,280)'),
       ('(386,238)','(636,220)'),('(385,153)','(635,130)'),
       (r'\put(310,35){\makebox(0,0)[l]',r'\put(610,-368){\makebox(0,0)[r]')]

def transform(old):
    a,b=r'\begin{picture}(1767,1253)',r'\begin{picture}(2100,1403)(0,-150)'
    assert old.count(a)==1
    new=old.replace(a,b,1)
    start=new.index(r'\put(1135,258){\begin{picture}(615,370)')
    end=new.index(r'\put(265,5){',start)
    block=new[start:end]
    for before,after in EDITS:
        assert block.count(before)==1
        block=block.replace(before,after)
    new=new[:start]+block+new[end:]
    assert new.count(r'\put(265,5){')==1
    new=new.replace(r'\put(265,5){',r'\put(505,5){',1)
    inverse=new.replace(b,a,1).replace(r'\put(505,5){',r'\put(265,5){',1)
    for before,after in EDITS:inverse=inverse.replace(after,before,1)
    assert inverse==old
    return new

def main():
    p=argparse.ArgumentParser();p.add_argument('--before',type=Path,required=True)
    p.add_argument('--candidates',type=Path,required=True);p.add_argument('--pages',type=Path,required=True)
    p.add_argument('--proof',type=Path,required=True);p.add_argument('--apply',action='store_true')
    p.add_argument('--visual-review-note',default='');a=p.parse_args();rows=[];edits=[]
    for lang in ['fr','en']:
        rel=Path(lang)/'148/148_scan027.tex';old=(a.before/rel).read_text();new=(a.candidates/rel).read_text()
        assert transform(old)==new
        draw=lambda t:[x for x in t.splitlines() if re.match(r'\\(?:draw|fill|path)(?![A-Za-z])',x)]
        assert draw(old)==draw(new)
        row={'file':'pages/'+rel.as_posix(),'before_sha256':hashlib.sha256(old.encode()).hexdigest(),
             'after_sha256':hashlib.sha256(new.encode()).hexdigest(),'inverse_layout_transform_exact':True,
             'drawing_command_lines_unchanged':len(draw(old)),'proofs':[]}
        for form in ['reading','full']:
            proof=a.proof/(lang+'_148_scan027_'+form);result=json.loads((proof/'result.json').read_text())
            projected,_=annotate(new,'148_scan027',form);assert projected in (proof/'test.tex').read_text()
            log=(proof/'test.log').read_text();over=[float(v)for v in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt',log)]
            assert result['status']=='pass' and max(over,default=0)<=2 and 'Missing character'not in log
            doc=fitz.open(proof/'test.pdf');outside=[]
            for page in doc:
                for span in page.get_texttrace():
                    for char in span['chars']:
                        r=fitz.Rect(char[3])*page.rotation_matrix
                        excess=max(-r.x0,-r.y0,r.x1-page.rect.width,r.y1-page.rect.height)
                        if excess>2:outside.append((page.number+1,char[0],excess))
            assert not outside
            scales=list(csv.DictReader((proof/'test.archive-scales.tsv').open(),delimiter='\t'))
            assert not scales,'This repair uses no scaling.'
            row['proofs'].append({'form':form,'pdf_sha256':hashlib.sha256((proof/'test.pdf').read_bytes()).hexdigest(),
                                  'proof_folder':str(proof),'max_overfull_pt':max(over,default=0),
                                  'missing_characters':0,'glyphs_outside_page_over_2pt':0,'scaling_events':0})
        for tag,i,j,k,l in difflib.SequenceMatcher(a=old.splitlines(True),b=new.splitlines(True),autojunk=False).get_opcodes():
            if tag!='equal':edits.append([row['file'],i+1,''.join(old.splitlines(True)[i:j]),''.join(new.splitlines(True)[k:l]),
                'Picture layout only: expand the declared extent, separate the two label columns, translate the unchanged connector into their gap, and right-align the intact long alternative below the drawing. Exact inverse transformation restores all prior source bytes; drawing paths, words, marks and mathematics are unchanged. Four projected proofs have no overrun above2pt, missing characters, scaling or glyphs outside the physical page.' + (' Manual review: '+a.visual_review_note if a.visual_review_note else '')])
        rows.append(row)
    if a.apply:
        for row in rows:
            rel=Path(row['file']).relative_to('pages');assert (a.pages/rel).read_bytes()==(a.before/rel).read_bytes()
        stream=io.StringIO();csv.writer(stream,delimiter='\t',lineterminator='\n').writerows(edits)
        fd=os.open(ROOT/'FIXES.tsv',os.O_WRONLY|os.O_APPEND)
        try:os.write(fd,stream.getvalue().encode())
        finally:os.close(fd)
        for row in rows:
            rel=Path(row['file']).relative_to('pages');text=(a.candidates/rel).read_text()
            (a.pages/rel).write_text(text);out=ROOT/'pages_changed'/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(text)
    report={'scope':'Bounded source picture-layout repair, not a scan rereading or mathematical proof.',
            'applied':a.apply,'files':2,'exact_edit_spans':len(edits),'visual_review_note':a.visual_review_note,'pages':rows}
    (ROOT/'reports/LAYOUT_148_27.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items()if k!='pages'}))

if __name__=='__main__':main()
