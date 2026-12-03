#!/usr/bin/env python3
"""Exact syntax repairs identified by v2 lint and supplied reader witnesses."""
from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[1];WORK=ROOT.parent/'work/pages'
fixes=[]
def fix(page,old,new,why,langs=('fr','en')):
 for lang in langs:
  path=WORK/lang/page.split('_')[0]/(page+'.tex');t=path.read_text();n=t.count(old)
  if not n:continue
  # Each occurrence gets its own replay row.
  while old in t:
   i=t.index(old);line=t.count('\n',0,i)+1
   fixes.append(('pages/'+str(path.relative_to(WORK)),line,old,new,why))
   t=t[:i]+new+t[i+len(old):]
  path.write_text(t);out=ROOT/'pages_changed'/path.relative_to(WORK);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(t)
for p in ['10_scan077','10_scan079']:
 fix(p,'\n\n\\]','\n%\n\\]','Suppress a TeX paragraph token before the existing display closer; no manuscript character or line changes.')
fix('43_scan178','\\[\n\n\\]','\\[\n%\n\\]','Suppress a TeX paragraph token in an already empty display; no manuscript content.')
fix('43_scan182',r'\[$\underset{m}{A}$\qquad\deleted{M}\]',r'\[\underset{m}{A}\qquad\deleted{M}\]','Remove redundant nested inline math delimiters inside an explicit display; symbols and deletion retained.')
fix('43_scan023',r'\deleted{J_{X/k}}',r'\deleted{$J_{X/k}$}','Provide math context for the already explicit subscript; no mathematical glyph changed.')
fix('12_scan108',r'\unsure{\ne|\ge|\le}',r'\unsure{\ensuremath{\ne}|\ensuremath{\ge}|\ensuremath{\le}}','Give each math-symbol alternative a math context in prose; preserve all three alternatives and their order.')
fix('70_scan076',r'\unsure{\tfrac yx|et}',r'\unsure{\ensuremath{\tfrac yx}|et}','Typeset the fractional alternative as math and retain the word alternative as prose; no choice changed.')
fix('156-5_scan046',r'\subsetX',r'\subset X','Separate the known relation command from its following variable; exact token-boundary repair of mandated translated markup.',('en',))

for page,old,new in [('13_scan048',r'\inG',r'\in G'),('156-4_scan002',r'\subsetneqX',r'\subsetneq X'),('156-5_scan003',r'\subsetA',r'\subset A'),('156-5_scan042',r'\subsetT',r'\subset T'),('156-5_scan044',r'\capU',r'\cap U'),('156-5_scan044',r'\inT',r'\in T')]:
 fix(page,old,new,'Exact control-word boundary repair confirmed in supplied full reader master; mathematical command and following variable preserved.')
fix('83_scan066',r'\left\left\{',r'\left\{','Remove duplicate left-delimiter command; visible brace unchanged; confirmed in supplied full reader master.')
fix('83_scan066','\n \\end{aligned}\n\\]','\n\\]','Remove duplicate unmatched aligned closer; all alignment content and the display remain; confirmed in supplied full reader master.')
fix('43_scan053',r"\begin{tikzcd}[ampersand replacement=\&] \&p'\arrow[ur",r"\begin{tikzcd}[ampersand replacement=\&] {}\&{}\&{}\&{}\\ \&p'\arrow[ur",'Add the empty top row used by the existing upward arrow; preserve every arrow and label; exact layout repair confirmed in supplied full reader master.')
fix('43_scan053',r"\begin{tikzcd}[ampersand replacement=\&] {}\&{}\&{}\&{}\\ \&p'\arrow[dr",r"\begin{tikzcd}[ampersand replacement=\&] \&p'\arrow[dr",'Remove an unnecessary empty top row from the separate lower-arrow diagram; only the diagram with an outward upward arrow needs it.')
fix('26_scan009','\\end{aligned}\\right.\n\\qquad\n','\\end{aligned}\\right.\n\\]\n\\[\n','Place the two side-by-side mathematical components in consecutive displays at their existing boundary; all symbols and their order preserved; sample visual overflow repair.')
fix('70_scan076',r'\unsure{\tfrac yx|and}',r'\unsure{\ensuremath{\tfrac yx}|and}','Typeset the fractional English alternative as math and retain the word alternative as prose; no choice changed.',('en',))
fix('156-5_scan049',r'label=left:{\(a\)}',r'label=left:{\ensuremath{a}}','Use the same mode-neutral node label as the supplied AR2 master; letter and node attachment unchanged.')
fix('156-5_scan049',r'label=right:{\(b\)}',r'label=right:{\ensuremath{b}}','Use the same mode-neutral node label as the supplied AR2 master; letter and node attachment unchanged.')
fix('10_scan078','\\\\\n[G]','\\\\\n{}[G]','Protect literal bracketed group label after a TikZ row break from being parsed as the row-spacing option; label unchanged.')
fix('10_scan078',r'\&[\hat{\underline{Z}}]',r'\&{}[\hat{\underline{Z}}]','Protect the bracketed mathematical label after a TikZ column break from being parsed as a spacing dimension; brackets and symbols unchanged.')
fix('12_scan105','\\\\\n[\\text','\\\\\n{}[\\text','Protect literal opening brackets in array cells from the optional row-spacing scanner; mathematical bracket and text unchanged.')
fix('148_scan018',r'ellipse (\a and \b)',r'ellipse ({\a} and {\b})','Brace numeric foreach radii so TeX control-word whitespace cannot merge the first radius with the TikZ and separator; radii and geometry unchanged.')
fix('71_scan013',r'|\sigma|\arrow',r'{|\sigma|}\arrow','Protect cell-leading absolute-value notation from TikZ cell-options syntax; every bar and symbol retained; confirmed in supplied AR4 full master.')
fix('71_scan013',r"|\sigma'|\arrow",r"{|\sigma'|}\arrow",'Protect cell-leading absolute-value notation from TikZ cell-options syntax; every bar and symbol retained; confirmed in supplied AR4 full master.')
fix('43_scan185',r'\left\left\{',r'\left\{','Remove the duplicate delimiter-sizing command, retaining the actual brace; exact supplied AR5 master repair.')
fix('53_scan032',r'execute at end to={\draw ([yshift=-5pt]\tikztostart) to[out=-135,in=160] ([yshift=-11pt]\tikztostart); \fill ([xshift=-2pt,yshift=-4pt]\tikztotarget) circle (.45pt);}',r'execute at end to={\coordinate (ArchiveCurveStart) at (\tikztostart);\coordinate (ArchiveCurveTarget) at (\tikztotarget);\begingroup\expandafter\let\csname tikz@atend@to\endcsname\empty\draw ([yshift=-5pt]ArchiveCurveStart) to[out=-135,in=160] ([yshift=-11pt]ArchiveCurveStart); \fill ([xshift=-2pt,yshift=-4pt]ArchiveCurveTarget) circle (.45pt);\endgroup}','Freeze the existing arrow endpoints and clear its end-hook while drawing the same local curve and dot, preventing recursive hook execution. Exact supplied AR4 repair with neutral coordinate names; offsets and drawing paths preserved.')
with (ROOT/'FIXES.tsv').open('a',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(fixes)
print('exact edits',len(fixes))
