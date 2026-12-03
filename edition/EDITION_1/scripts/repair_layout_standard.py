#!/usr/bin/env python3
"""Reviewed local layouts for the Part III/V/VI overflow batch.
First creates a trial tree; --commit records exact hunks and mirrors only changes.
"""
from pathlib import Path
import argparse,csv,difflib,json,sys
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT.parent
p=argparse.ArgumentParser();p.add_argument('--commit',action='store_true');a=p.parse_args()
trial=BASE/'work/layout_standard/pages';changes=[]
def change(page,fn,why):
 for lang in ('fr','en'):
  rel=Path(lang)/page.split('_')[0]/(page+'.tex');src=BASE/'work/pages'/rel
  before=src.read_text();after=fn(before,lang)
  if before==after:continue
  dest=trial/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(after)
  old=before.splitlines(True);new=after.splitlines(True)
  for tag,i,j,k,l in difflib.SequenceMatcher(a=old,b=new,autojunk=False).get_opcodes():
   if tag!='equal':changes.append(('pages/'+str(rel),i+1,''.join(old[i:j]),''.join(new[k:l]),why))
  if a.commit:
   src.write_text(after);out=ROOT/'pages_changed'/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(after)
def repls(s, pairs):
 for old,new in pairs:
  if old not in s:raise ValueError('Missing exact layout target: '+old[:100])
  s=s.replace(old,new)
 return s
change('142_scan120',lambda s,l:repls(s,[(r'text width=.95cm,font=\scriptsize',r'text width=1.2cm,font=\scriptsize')]),'Widen the small reference-label box from .95 cm to 1.2 cm, as in supplied AR2; words and diagram geometry otherwise retained.')
change('141_scan012',lambda s,l:repls(s,[(r'column sep=large,row sep=large',r'column sep=1.2em,row sep=large'),(r'{pos=.75}',r'{pos=.65}')]),'Use the supplied AR4 reader’s 1.2em column spacing for this four-column diagram; place the two long arrow labels at .65 instead of .75 to avoid the target label in reading form. All labels and arrow endpoints are retained.')
def p14116(s,l):
 s=repls(s,[(r'column sep=large,row sep=huge',r'column sep=1.2em,row sep=huge')])
 marker=r'\text{by }\operatorname{Int}(\pi)\end{gathered}"' if l=='en' else r'\text{par }\operatorname{Int}(\pi)\end{gathered}"'
 if marker in s:s=s.replace(marker,marker+"'{pos=.82}")
 return s
change('141_scan016',p14116,'Use the supplied AR4 reader’s 1.2em column spacing and move the long diagonal-arrow label toward its target at pos .82; mathematical contents and connections unchanged.')
change('151_scan007',lambda s,l:repls(s,[(r'x=0.8cm,y=0.8cm,every node',r'x=0.65cm,y=0.8cm,every node'),(r'anchor=north west,font=\tiny] at (14.0,-4.90)',r'anchor=north west,font=\footnotesize] at (10.1,-6.50)')]),'Carry the supplied AR4 layout repair: reduce horizontal coordinate units only, preserve node glyph sizes, and enlarge/reposition the existing qualifier rather than leave it tiny; all paths and readings retained.')
change('156-5_scan030',lambda s,l:repls(s,[(r'text width=1.35cm] (continuation)',r'text width=1.9cm] (continuation)')]),'Widen the source marginal-note continuation to 1.9 cm, exactly as supplied AR2; no words, signs, or pen path changed.')
change('161-1_scan008',lambda s,l:repls(s,[(r'\Longleftrightarrow\underset',r'\\ {}&\Longleftrightarrow\underset')]),'Break the long chain at its existing second equivalence sign; retain every term, qualifier, and index in order without scaling.')
change('71_scan013',lambda s,l:repls(s,[(r'\deleted{\mbox{\begin{minipage}{\linewidth}',r'\par\noindent\deleted{\mbox{\begin{minipage}{\linewidth}')]),'Start the original canceled boxed panel without paragraph indentation, as in supplied AR4; its contents and deletion scope remain unchanged.')
def p14833(s,l):
 start=s.index(r'\diagram{\[');end=s.index(r'\]}',start)+3
 return s[:start]+r'\begingroup\small\setlength{\arraycolsep}{3pt}'+'\n'+s[start:end]+'\n'+r'\endgroup'+s[end:]
change('148_scan033',p14833,'Carry the supplied AR2 local table layout: 10pt small type and 3pt array column padding for the opening table only; mathematical readings and source drawings unchanged.')
def p14843(s,l):
 start=s.index(r'\diagram{\begin{tikzcd}');end=s.index(r'\end{tikzcd}}',start)+len(r'\end{tikzcd}}')
 # Keep the final source page-number note on the same physical foldout.
 if s[end:].strip()==r'\margin{42}':end=len(s)
 chart=s[start:end]
 return s[:start]+r'\begin{ArchiveWidePage}{297mm}{420mm}'+'\n'+chart+'\n'+r'\end{ArchiveWidePage}'+s[end:]
change('148_scan043',p14843,'Carry the supplied AR2 local 297 × 420 mm portrait foldout for the complete linked classification diagram. The A4 landscape trial exceeded the available height; the foldout preserves original font size, gaps, labels, and arrows without reduction.')
def p14831(s,l):
 start=s.index(r'\diagram{\begin{tikzcd}');end=s.index(r'\end{tikzcd}}',start)+len(r'\end{tikzcd}}')
 chart=s[start:end].replace('column sep=9em,row sep=10em','column sep=14em,row sep=12em').replace(r'\arrow[ul,pos=.73',r'\arrow[ul,pos=.86')
 chart=chart.replace(r'\node at (5.0,1.8)',r'\node at (4.4,1.3)').replace(r'\node at (7.8,1.9)',r'\node[anchor=west] at (7.4,.4)').replace(r'\node at (4.4,8.9)',r'\node[anchor=east] at (3.7,10.2)').replace(r'\node at (7.4,7.9)',r'\node[anchor=west] at (7.4,9.0)')
 chart=chart.replace(r'''\arrow[ull,bend left=65,"{2\quad\gamma_r^2\quad2}"']''',r'''\arrow[ull,start anchor=south,end anchor=west,rounded corners=5mm,to path={(\tikztostart) -- ++(0,-8mm) -| ([xshift=-20mm]\tikztotarget) \tikztonodes -- (\tikztotarget)},"{2\quad\gamma_r^2\quad2}"'{yshift=-3mm}]''')
 return s[:start]+r'\begin{ArchiveWidePage}{594mm}{450mm}'+'\n'+chart+'\n'+r'\end{ArchiveWidePage}'+s[end:]
change('148_scan031',p14831,'Use the supplied AR2 local 594 × 450 mm foldout chart layout: 14em/12em gaps, four collision-free label positions, and the same long arrow routed outside the chart. All objects, labels, and connections retained at natural size; no reduction.')
def p1046(s,l):
 return repls(s,[(r'\margin{\resizebox{.99\marginparwidth}{!}{\begin{minipage}{17em}',r'\margin{\begin{minipage}{29em}'),(r'column sep=1.3em,row sep=.65em',r'column sep=4em,row sep=1.3em'),(r'\(u_\xi u_\eta=\)',r'\par\(u_\xi u_\eta=\)'),(r'\end{minipage}}}',r'\end{minipage}}')])
change('104_scan006',p1046,'Carry the supplied AR4 local margin repair: remove the fixed-margin resize that reduced the note to .387, retain the full-size 29em minipage, 4em/1.3em diagram gaps, and the following equality on its own line. The standard places this wide note inline; no labels or pen paths changed.')
if a.commit:
 with (ROOT/'FIXES.tsv').open('a',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(changes)
(BASE/'work/layout_standard').mkdir(parents=True,exist_ok=True)
(BASE/'work/layout_standard/changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
print('committed' if a.commit else 'trial',len(changes),'exact line hunks')
