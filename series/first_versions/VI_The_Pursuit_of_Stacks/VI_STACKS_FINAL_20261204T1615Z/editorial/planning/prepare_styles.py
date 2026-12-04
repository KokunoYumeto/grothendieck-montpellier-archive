"""Keep the supplied bilingual module compatible with the book on ordinary and minimal LuaLaTeX installations."""
from pathlib import Path
source=Path('source/tools')
out=Path('work')
s=(source/'archive.sty').read_text()
mark=r'\RequirePackage[no-math]{fontspec}'
s=s.replace(mark,r'''% Book VI provides a text-preserving reading projection on smaller TeX systems.
\IfFileExists{lua-ul.sty}{}{\RequirePackage{archive-portable}\endinput}
'''+mark,1)
(out/'archive.sty').write_text(s)
s=(source/'hislayer.sty').read_text().replace(r'\RequirePackage{archive}',r'\RequirePackage[reading]{archive}')
a=s.index(r'\newenvironment{hisblock}')
s=s[:a]+r'''\newenvironment{hisblock}[1]
 {\par\addvspace{1.2em}\begingroup\small\raggedright
  \noindent\rule{2.5em}{.55pt}\par\nobreak
  \noindent{\footnotesize\sffamily #1}\par\nobreak\smallskip}
 {\par\endgroup\addvspace{1em}}
\newenvironment{hisfrench}{\par\ArchiveFrenchtrue\noindent\textit{Manuscript transcription}\par\nobreak\noindent\ignorespaces}{\par}
\newenvironment{hisenglish}{\par\smallskip\ArchiveFrenchfalse\noindent\textit{English witness}\par\nobreak\noindent\ignorespaces}{\par}
\endinput
'''
(out/'hislayer.sty').write_text(s)
