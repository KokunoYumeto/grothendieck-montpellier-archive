"""Generate the shared style from the supplied LM reference implementation.
The reference remains an external source; the generated style is the edited deliverable.
"""
from pathlib import Path
import re
source=Path(__file__).resolve().parents[2]/'source'
out=Path(__file__).resolve().parents[1]
s=(source/'example_LM/LM_EN_master_preamble.tex').read_text()
s=s.replace('LM','AR').replace('lm.','ar.').replace('.lm-','.ar-')
s=s[s.index('\\usepackage'):s.index('\\hypersetup{pdftitle')]
a=s.index('\\newfontfamily\\cyrfont')
b=s.index('\\newattribute\\ARattr')
s=s[:a]+s[b:]
s=s.replace('\\usepackage[a4paper,margin=25mm,marginparwidth=20mm,marginparsep=10pt]{geometry}',
r'\usepackage[a4paper,left=32mm,right=32mm,top=22mm,bottom=23mm,marginparwidth=24mm,marginparsep=6pt]{geometry}')
s=s.replace('\\usepackage{amsmath,amssymb,mathtools}', '\\usepackage{amsmath,amssymb}')
s=s.replace('\\usepackage{unicode-math}', r'''\let\ARblacktriangle\blacktriangle
\let\ARdiagup\diagup
\let\ARdiagdown\diagdown
\usepackage{unicode-math}
\let\blacktriangle\ARblacktriangle
\let\diagup\ARdiagup
\let\diagdown\ARdiagdown
\usepackage{mathrsfs}''')
s=s.replace('\\usepackage[normalem]{ulem}', '\\usepackage[normalem]{ulem}\n\\usepackage{lua-ul,longtable,array,booktabs,enumitem}')
s=s.replace('\\usepackage{graphicx,xcolor,tikz,tikz-cd,pdflscape,needspace}', '\\usepackage{graphicx,xcolor,tikz,tikz-cd,pdflscape,needspace}\n\\usepackage{luacolor}')
s=s.replace('\\setmathfont{STIX Two Math}[range={"27CB,"27CD}]','')
s=s.replace('\\ARform=1','\\ARform=\\EditionForm')
s=s.replace(r'\newcommand\ARlanguage{en}',r'\newcommand\ARlanguage{\EditionLanguage}')
s=s.replace(r'\newcommand\var[4]{\ifcase\ARform #1\or #2\ifnum\ARinApp=0\ARvarref{#4}\fi\or #2\fi}',
r'''\newcommand\var[4]{\ARsourceMark{#4}{\ifnum\ARform=2 #2\else\hypertarget{var-#4}{#1}\fi}}''')
s=s.replace(r'\newcommand\deleted[1]{{\color{gray}#1}}',r'''\makeatletter
\newcommand\deleted{\ifmmode\expandafter\ARdeletedmath\else\expandafter\ARdeletedtext\fi}
\def\ARdeletedtext{\bgroup\@strikeThrough\let\ARnext=}
\newcommand\ARdeletedmath[1]{{\text{\@strikeThrough$#1$}}}
\renewcommand\uline{\bgroup\@basicUnderLine\let\ARnext=}
\newunderlinetype\ARlowerline{\leaders\vrule height -1.05ex depth 1.15ex}
\renewcommand\uuline{\bgroup\@basicUnderLine\ARlowerline\let\ARnext=}
\newunderlinetype\ARauthordots{\cleaders\hbox{\vrule height -.8ex depth .9ex width .45pt\kern1.4pt}}
\renewcommand\dotuline{\bgroup\ARauthordots\let\ARnext=}
\newunderlinetype\ARdottedtype{\cleaders\hbox{\color{black!35}\vrule height -.8ex depth .9ex width .45pt\kern1.4pt}}
\def\ARdottedtext{\bgroup\ARdottedtype\let\ARnext=}
\makeatother''')
s=s.replace(r'\newcommand\inserted[1]{{\color{teal}#1}}',
r'\newcommand\inserted[1]{\ifmmode\langle#1\rangle\else\(\langle\)#1\(\rangle\)\fi}')
s=s.replace(r'\newcommand\unsure[1]{{\color{blue}\ARmark{unsure}#1}}',
r'''\newcommand\ARdotmath[2]{\setbox0=\hbox{$#1#2$}\vbox{\offinterlineskip\copy0\kern.5pt\hbox to\wd0{\color{black!35}\cleaders\hbox{\rule{.45pt}{.35pt}\kern1.4pt}\hfill}}}
\newcommand\unsure[1]{{\ARmark{unsure}\ifnum\ARform=2\ifmmode\mathord{\mathpalette\ARdotmath{#1}}\else\ARdottedtext{#1}\fi\else\ifmmode{#1}\else#1\fi\fi}}''')
s=s.replace(r'\newcommand\illegible[1]{{\ARmark{illegible}\textcolor{red}{[illeg.~#1]}}}',
r'''\newcommand\illegible[1]{{\ARmark{illegible}\ifmmode\text{\ifnum\ARform=2{\small[...]} \else[illeg.~#1]\fi}\else\ifnum\ARform=2{\small[...]} \else[illeg.~#1]\fi\fi}}''')
a=s.index('\\newcommand\\scanpage')
b=s.index('\\newcommand\\diagram',a)
s=s[:a]+r'''\newcommand\ARfirstnotice{}
\newcommand\ARscanurl{}
\newcommand\ARpage[4]{\ARflushnotes\ARflushpages\clearpage\ARcote{#1}\edef\ARscanurl{\detokenize{#3}}\gdef\ARfirstnotice{#4}\directlua{AR.urls=AR.urls or {}; AR.urls["#1:#2"]="\luaescapestring{#3}"}\typeout{AR-SOURCE #1-scan#2}}
\newcommand\scanpage[1]{\par\noindent\strut\marginpar{\footnotesize\raggedright\ARmark{scan}\textcolor{black!60}{[scan #1]}\ifx\ARfirstnotice\empty\else\\[-1pt]{\scriptsize\itshape\ARfirstnotice}\fi}\directlua{AR.at("\luaescapestring{\ARcotename}","\luaescapestring{\detokenize{#1}}")}}
\newcommand\mspage[1]{\ifinner\ARqueuepage{#1}\else\marginpar{\footnotesize\raggedright\ARmark{manuscript-page}\textcolor{black!60}{[p.~#1]}}\fi}
''' + s[b:]
s=s.replace("return 'https://grothendieck.umontpellier.fr/web/viewer.html?file=../'..m.cote..'.pdf#page='..m.scan",
"""return (F.urls and F.urls[m.cote..':'..m.scan]) or ('https://grothendieck.umontpellier.fr/web/viewer.html?file=../'..m.cote..'.pdf#page='..m.scan)""")
# Set current scan before constructing the margin marker.
s=s.replace(r'\par\noindent\strut\marginpar', r'\directlua{AR.at("\luaescapestring{\ARcotename}","\luaescapestring{\detokenize{#1}}")}\par\noindent\strut\marginpar',1)
# Freeze source identifiers when manuscript page labels are deferred out of inner boxes.
s=s.replace(r'\newcommand\ARqueuepage[1]{\ifARtrial\else\directlua{AR.pagequeue("\luaescapestring{\ARsourceid}")}\ifnum\ARnotefresh=1\g@addto@macro\ARpendingpages{\marginpar{\footnotesize\raggedright\textcolor{gray}{[p.~#1]}}}\fi\fi}',r'\newcommand\ARqueuedpage[2]{\ARsourceMark{#1}{\marginpar{\footnotesize\raggedright\ARmark{manuscript-page}\textcolor{black!60}{[p.~#2]}}}}'+"\n"+r'\newcommand\ARqueuepage[1]{\ifARtrial\else\directlua{AR.pagequeue("\luaescapestring{\ARsourceid}")}\ifnum\ARnotefresh=1\begingroup\edef\ARnext{\endgroup\noexpand\g@addto@macro\noexpand\ARpendingpages{\noexpand\ARqueuedpage{\ARsourceid}{\unexpanded{#1}}}}\ARnext\fi\fi}')
# Retain a short glyph preview with every printed overflow to locate its source box.
s=s.replace("-- hpack_quality replaces",r'''function F.preview(head)
 local out={};local count=0
 local function visit(h)
  if not h or count>160 then return end
  for n in node.traverse(h) do
   if count>160 then break end
   if n.id==GLYPH then local ok,ch=pcall(utf8.char,n.char);if ok then out[#out+1]=ch;count=count+1 end
   elseif n.id==GLUE then out[#out+1]=' '
   elseif (n.id==HLIST or n.id==VLIST) and n.head then visit(n.head) end
  end
 end
 visit(head);return table.concat(out)
end
-- hpack_quality replaces''')
s=s.replace("detail/65536,first,last)) end", "detail/65536,first,last));texio.write_nl('term and log','AR-OVERFLOW-CONTENT '..F.preview(head)) end")
s=s.replace(r'cote\tscan\tphysical_pages\tsource_id\texpansions\n',r'cote\tscan\tphysical_pages\n')
# Lua-ul may cache decoration boxes carrying an earlier source attribute. A
# visible run belongs to one scan; ignore stale decoration IDs from other scans.
s=s.replace('local function collect(n,ids)', 'local function collect(n,ids,anchor)')
s=s.replace('if v and v>0 then ids[v]=true end', 'if v and v>0 and F.markers[v] and F.markers[v].cote==anchor.cote and F.markers[v].scan==anchor.scan then ids[v]=true end')
s=s.replace('collect(q,ids) end end', 'collect(q,ids,anchor) end end')
s=s.replace('while q do collect(q,ids);', 'while q do collect(q,ids,F.markers[v]);')
s=s.replace('if m.parent>0 then cover(m.parent) end', 'if m.parent>0 and F.markers[m.parent].cote==m.cote and F.markers[m.parent].scan==m.scan then cover(m.parent) end')
# Preserve author marks in monochrome; reference implementation uses colors.
s=s.replace('\\color{blue}', '\\color{black}').replace('\\textcolor{blue}', '\\textcolor{black}').replace('\\color{teal}', '\\color{black}').replace('\\textcolor{red}', '\\textcolor{black}')
# Do not install the reference quality callback: preserve the engine's full diagnostics.
a=s.index("-- hpack_quality replaces")
b=s.index("function F.summary()",a)
# Preserve the reference quality callback: it separates discarded margin trials from printed boxes.
# File open permissions are confined to the build output directory.
s+=r'''
\AtBeginDocument{\let\blacktriangle\ARblacktriangle\let\diagup\ARdiagup\let\diagdown\ARdiagdown}
\newsavebox\ARresizecontent
\let\ARoriginalresizebox\resizebox
\RenewDocumentCommand\resizebox{s m m +m}{\begingroup\sbox\ARresizecontent{#4}\ifdim\wd\ARresizecontent=0pt\usebox\ARresizecontent\else\IfBooleanTF{#1}{\ARoriginalresizebox*{#2}{#3}{\usebox\ARresizecontent}}{\ARoriginalresizebox{#2}{#3}{\usebox\ARresizecontent}}\fi\endgroup}
\makeatletter
\let\ARoriginalGscaleStart\Gscale@start
\def\Gscale@start{\typeout{AR-SCALE \ARcotename\space x=\Gscale@x\space y=\Gscale@y\space line=\the\inputlineno}\ARoriginalGscaleStart}
\makeatother
\newcommand\handwritten[1]{#1}
\newcommand\cotefile[1]{}
\newcommand\ARomission[1]{\par\smallskip\noindent{\small\itshape #1}\par}
\newcommand\ARheading[1]{\par\smallskip\noindent{\small\itshape #1}\par\smallskip}
\newcommand\ARapparatusheading{Editorial register for this scan}
\newcommand\ARmanuscriptcol{Manuscript reading}
\newcommand\ARtextcol{Reading text}
\newcommand\ARkindcol{Kind}
\renewcommand\ARentry[4]{\par\noindent\hyperlink{var-#1}{\texttt{#1}}\quad\textit{#2}.\enspace#3\quad#4\par}
\newenvironment{ARregister}{\ifnum\ARform=2\else\par\medskip\begingroup\footnotesize\parindent=0pt\raggedright\noindent\rule{.3\linewidth}{.35pt}\par\nobreak\textbf{\ARapparatusheading}\par\smallskip\fi}{\ifnum\ARform=2\else\par\endgroup\fi}
\newcommand\ARemptydoubt{\hbox{\phantom{x}}}
\newcommand\ARregistermark[2]{\ARsourceMark{#1}{\ARmark{#2}\textit{scan}}}
\newcommand\ARcode[1]{{\ttfamily\small #1}}
\newcommand\ARregisterintro{The linked identifier locates the manuscript passage above; the entry records how the reading edition treats it. Exact full and reading forms, including nested marks, are retained in the annotated master and VARIANTS.tsv.}
\makeatletter
\renewcommand\tiny{\@setfontsize\tiny{8}{9.5}}
\renewcommand\scriptsize{\@setfontsize\scriptsize{8}{9.5}}
\makeatother
\tikzcdset{ampersand replacement=\&,every matrix/.append style={/tikz/nodes in empty cells}}
\setlength\parskip{3pt plus 1pt}
\setlength\parindent{1em}
\setlength\emergencystretch{4em}
\setcounter{tocdepth}{0}
\pagestyle{plain}
\newunicodechar{②}{\textcircled{2}}
\newunicodechar{½}{\ensuremath{\frac12}}
\newfontfamily\ARunicodefont{Noto Serif}
\newunicodechar{̉}{{\ARunicodefont\char"0309}}
\newunicodechar{̆}{{\ARunicodefont\char"0306}}
\newunicodechar{̃}{{\ARunicodefont\char"0303}}
\newunicodechar{·}{\ensuremath{\cdot}}
\ifnum\EditionFrench=1
 \renewcommand\chaptername{Chapitre}
 \renewcommand\contentsname{Table des matières}
 \renewcommand\ARnotelabel{Note marginale}
 \renewcommand\ARapparatusheading{Registre éditorial de ce scan}
 \renewcommand\ARregisterintro{L'identifiant lié renvoie au passage du manuscrit ci-dessus ; l'entrée indique le traitement adopté dans l'édition de lecture. Les formes exactes, avec les marques imbriquées, sont conservées dans le fichier maître et dans VARIANTS.tsv.}
\fi
'''
(out/'style.tex').write_text('% Shared editorial and typesetting style; generated for ARCHIVE_READERS_3.\n'+s)
print('style.tex',len(s),'characters')
