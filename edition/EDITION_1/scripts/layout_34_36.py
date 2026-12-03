#!/usr/bin/env python3
"""Reproducible source-local layout candidates, without changing readings."""
from pathlib import Path
import argparse,re

def fit_display(text, needle):
    blocks=list(re.finditer(r'\\\[([\s\S]*?)\\\]',text))
    choices=[m for m in blocks if needle in m[1]]
    assert len(choices)==1,(needle,len(choices))
    m=choices[0];body=m[1]
    tags=re.findall(r'\\tag\*?\{[^}]*\}',body)
    for tag in tags:body=body.replace(tag,'',1)
    return text[:m.start()]+r'\['+'\n'+''.join(tags)+r'\ArchiveFitMath{'+body.strip()+'}\n'+r'\]'+text[m.end():]

def transform(text,cote,n,lang):
    if cote=='36':
        if n==21:text=fit_display(text,r'\operatorname{Trace}')
        if n==31:
            text=text.replace(r'\begin{minipage}[t]{1.85cm}',r'\begin{minipage}[t]{.85\linewidth}')
        if n==34:text=text.replace(r'\noindent\makebox[\linewidth][l]',r'\par\noindent\makebox[\linewidth][l]')
        if n==42:text=text.replace(r'\noindent\usebox{\scanXLIIbox}',r'\par\noindent\usebox{\scanXLIIbox}')
        if n==48:
            text=fit_display(text,r'\inserted{(**)}')
            i=text.index(r'\setbox0=\hbox{i.e. ')
            start=text.rfind(r'\begingroup',0,i)
            text=text[:start]+r'\par\noindent'+'\n'+text[start:]
        if n==51:
            text=text.replace('\\begingroup\n\\setbox0=\\hbox{%','\\par\\noindent\n\\begingroup\n\\setbox0=\\hbox{%',1)
        if n==52:
            old=' \\begingroup\n\\setbox0=\\hbox{\\begingroup\\let\\sout\\relax\\shortstack[l]{\\hspace{2.6em}'
            new='\n\\par\\noindent\\begingroup\n\\setbox0=\\hbox{\\begingroup\\let\\sout\\relax\\shortstack[l]{\\hspace{2.6em}'
            assert text.count(old)==1
            text=text.replace(old,new,1)
        if n==83:text=text.replace(r'\begin{tabular}{|p{2cm}}',r'\begin{tabular}{|p{.85\linewidth}}')
    if cote=='34':
        if n==105:text=fit_display(text,r'\tag*{(4.3.1)}')
        if n in [157,205]:
            assert text.count(r'\begin{tikzcd}')==1
            text=text.replace(r'\begin{tikzcd}',r'\ArchiveFit{\begin{tikzcd}').replace(r'\end{tikzcd}',r'\end{tikzcd}}')
        if n==162:text=fit_display(text,r'\tag*{(6.6.2)}')
        if n==193:
            m=re.search(r'\$(\\varinjlim_\\lambda\([^$]+)\$',text);assert m
            text=text[:m.start()]+r'\[\ArchiveFitMath{'+m[1]+r'}\]'+text[m.end():]
    return '% EDITION_LAYOUT_34_36: source-local spacing and fitting only\n'+text

def main():
    p=argparse.ArgumentParser();p.add_argument('--pages',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    for cote,scans in [('36',[21,31,34,42,48,51,52,83]),('34',[105,157,162,193,205])]:
        for n in scans:
            for lang in ['fr','en']:
                rel=Path(lang)/cote/f'{cote}_scan{n:03}.tex';t=(a.pages/rel).read_text();out=a.output/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(transform(t,cote,n,lang))
if __name__=='__main__':main()
