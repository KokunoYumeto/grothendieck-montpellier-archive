#!/usr/bin/env python3
"""Local layout repair for the 36/36 cohomology table, without textual emendation."""
from pathlib import Path
import argparse,csv,difflib,io,os,re

MARKER='% EDITION_LAYOUT_36_SCAN036: landscape, compact columns; content unchanged'

def transform(text):
    if MARKER in text:return text
    assert text.count('{30em}')==3 and text.count('{40em}')==3 and text.count('{27em}')==3
    text=text.replace('{30em}','{25em}').replace('{40em}','{30em}').replace('{27em}','{17em}')
    # Typesetting indents have no verbal/mathematical content.
    for old,new in [('15em','3em'),('16em','3em'),('23em','3em'),('6em','2em'),('7em','4em'),('8em','4em'),('3.5em','2em')]:
        text=text.replace(r'\hspace*{'+old+'}',r'\hspace*{'+new+'}')
    text=text.replace(r'\resizebox{\linewidth}{!}{\hspace*{3em}',r'\resizebox{\linewidth}{!}{\hspace*{5em}')
    text=text.replace(r'\hspace{12.7em}',r'\hspace{2.9em}')
    text=text.replace(r'\noindent\resizebox',r'\par\noindent\resizebox')
    text=text.replace(r'\parbox[t][21em][t]{17em}{%',r'\parbox[t][21em][t]{17em}{%'+ '\n'+r'\leftskip=.8em')
    text=text.replace(r'\parbox[t][12.8em][t]{17em}{%',r'\parbox[t][12.8em][t]{17em}{%'+ '\n'+r'\leftskip=.8em')
    text=text.replace(r'\parbox[t][5.4em][t]{17em}{',r'\parbox[t][5.4em][t]{17em}{\leftskip=.8em ')
    for degree in ['2','1']:
        left=rf'H^{degree}(X,\mathbb Z/\ell)&=H^{degree}(X,\zeta_\ell)\otimes_'
        right=rf'H^{degree}(X,\mathbb Z/\ell)&=H^{degree}(X,\zeta_\ell)\\[-.2em]'+'\n'+r'{}&\quad\otimes_'
        assert left in text
        text=text.replace(left,right,1)
    # Preserve every drawn stroke. Re-anchor the outer table rules and brace to
    # the three new column boundaries by a monotone piecewise affine x map.
    start=text.rfind(r'\begin{tikzpicture}[x=\ARxunit,y=\ARyunit,baseline=0pt]')
    end=text.index(r'\end{tikzpicture}',start)
    fragment=text[start:end]
    def move_x(value):
        x=float(value)
        if x<0:return x*.30
        old=[0,30,31,71,72,99];new=[0,25,26,56,57,74];em=x*99
        for i in range(len(old)-1):
            if em<=old[i+1]:return (new[i]+(em-old[i])*(new[i+1]-new[i])/(old[i+1]-old[i]))/74
        return (74+(em-99)*17/27)/74
    def coordinate(m):
        v=f'{move_x(m[1]):.6f}'.rstrip('0').rstrip('.')
        return '('+v+','+m[2]+')'
    fragment=re.sub(r'\((-?(?:\d+(?:\.\d*)?|\.\d+)),(-?(?:\d+(?:\.\d*)?|\.\d+))\)',coordinate,fragment)
    text=text[:start]+fragment+text[end:]
    return MARKER+'\n'+r'\begin{landscape}'+'\n'+text.rstrip()+'\n'+r'\end{landscape}'+'\n'


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--page-root',type=Path,required=True)
    ap.add_argument('--output-root',type=Path,required=True)
    ap.add_argument('--fixes',type=Path)
    args=ap.parse_args(); log=[]
    for lang in ['fr','en']:
        relative=Path(lang)/'36/36_scan036.tex';src=args.page_root/relative;old=src.read_text();new=transform(old)
        target=args.output_root/relative;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(new)
        for tag,i,j,k,l in difflib.SequenceMatcher(a=old.splitlines(keepends=True),b=new.splitlines(keepends=True),autojunk=False).get_opcodes():
            if tag!='equal':log.append({'file':'pages/'+str(relative),'line':i+1,'before':''.join(old.splitlines(keepends=True)[i:j]),'after':''.join(new.splitlines(keepends=True)[k:l]),'why':'36/36 layout only: landscape; compact blank columns and indents; split two equations at tensor products; re-anchor existing drawn table rules to the new column boundaries. All words, mathematical tokens, doubtful/deleted readings and drawing commands retained.'})
    if args.fixes and log:
        buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=['file','line','before','after','why'],delimiter='\t',lineterminator='\n');w.writerows(log)
        fd=os.open(args.fixes,os.O_WRONLY|os.O_APPEND|os.O_CREAT,0o644)
        try:os.write(fd,buf.getvalue().encode())
        finally:os.close(fd)
    print(f'Changed {len(log)} local markup spans.')

if __name__=='__main__':main()
