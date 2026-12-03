#!/usr/bin/env python3
"""Stage reversible, local layout changes for verified off-sheet source ink."""
from pathlib import Path
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from archive_walker import occurrences

out=ROOT.parent/'work/bounds_source_candidates'
records=[]

def change(page,lang,operation):
    rel=Path(lang)/page.split('_scan')[0]/(page+'.tex')
    old=(ROOT.parent/'work/pages'/rel).read_text()
    edits=[]
    def replace(text,a,b,reason):
        assert text.count(a)==1,(rel,a[:100],text.count(a))
        edits.append({'before':a,'after':b,'why':reason})
        return text.replace(a,b,1)
    new=operation(old,replace)
    inverse=new
    for edit in reversed(edits):
        assert inverse.count(edit['after'])==1
        inverse=inverse.replace(edit['after'],edit['before'],1)
    assert inverse==old,rel
    target=out/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(new)
    records.append({'file':rel.as_posix(),'before_sha256':hashlib.sha256(old.encode()).hexdigest(),
                    'after_sha256':hashlib.sha256(new.encode()).hexdigest(),
                    'inverse_recovers_exact_source':True,'edits':edits})

def body_note(needle,top,bottom):
    def operation(text,replace):
        choices=[o for o in occurrences(text) if o['macro']=='margin' and needle in o['arg']]
        assert len(choices)==1,(needle,len(choices))
        o=choices[0];a=text[o['start']:o['end']]
        b='\\margin{\\parbox[t]{.84\\textwidth}{\\vspace*{'+top+'}'+o['arg']+'\\par\\vspace*{'+bottom+'}}}'
        return replace(text,a,b,'The visible frame/strokes exceed the side margin although their overlay box reports zero width. A body-width note wrapper triggers the standard body-note branch and reserves the drawn height. All original text and drawing commands remain literal; no scaling.')
    return operation

for lang in ('fr','en'):
    change('48_scan003',lang,lambda s,r:r(s,r'\noindent\llap{\rotatebox{25}',r'\noindent\hspace*{10pt}\llap{\rotatebox{25}','Translate the intact annotation and its source line10pt right so the rotated words are entirely on the sheet; no scaling.'))
    change('10_scan057',lang,body_note('(3.1,0) ellipse','18pt','18pt'))
    change('36_scan006',lang,body_note('(12cm,7pt)','45pt','14pt'))
    change('36_scan007',lang,body_note('(12cm,-1pt)','36pt','14pt'))
    change('13_scan046',lang,body_note('(2.05,.1) ellipse','14pt','14pt'))
    change('12_scan111',lang,body_note('(1.14,.48)','12pt','12pt'))
    def break_oval(s,r):
        needle=r'\rlap{\handwritten{\begin{tikzpicture}[baseline=0cm,x=1cm,y=1cm]\draw[gray,thin] (0,.06)'
        return r(s,needle,r'\par\noindent '+needle,'Begin a paragraph before the intact zero-width oval and its canceled phrase, so the preserved drawing cannot start at the right paper edge.')
    change('10_scan084',lang,break_oval)
    def keep_insertions(s,r):
        selected=[o for o in occurrences(s) if o['macro']=='inserted' and r'\begin{tikzpicture}[baseline=-.2ex,x=1cm,y=1cm]' in o['arg']]
        assert len(selected)==2,len(selected)
        for o in reversed(selected):
            a=s[o['start']:o['end']]
            s=r(s,a,r'\par\noindent '+a,'Begin a paragraph before the unchanged inserted phrase and its attached wide drawing. The graphic starts inside the body; words can still wrap normally, with no scaling or reading change.')
        return s
    change('10_scan104',lang,keep_insertions)
    change('75_scan033',lang,lambda s,r:r(s,'shift={(s033-detail)},x=0.26pt','shift={(s033-detail)},xshift=6pt,x=0.26pt','Translate the detached left-edge trace6pt right while preserving its local pixel geometry and scale, so no part is clipped by the paper edge.'))

(ROOT/'reports/BOUNDS_SOURCE_CANDIDATES.json').write_text(json.dumps({'files':len(records),'records':records,'status':'staged, not yet promoted'},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(records),'output':str(out)}))
