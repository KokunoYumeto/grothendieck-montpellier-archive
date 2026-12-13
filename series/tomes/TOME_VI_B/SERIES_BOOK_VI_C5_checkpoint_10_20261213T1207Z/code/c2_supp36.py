from c2_ch36 import *
t=B/'chapters/36_lifting.tex';f=t.read_text()
def before(mark,ins):
 global f
 assert f.count(mark)==1,mark
 f=f.replace(mark,ins.strip()+'\n\n'+mark)
for file,mark in zip(['arithmetic','modules','supplement'],[r'\subsection{Suprema inside',r'\subsection{The ambient category',r'\subsection{Comparing the two']):
 before(mark,src('XIII_SUP',file+'.tex'))
before(r'\begin{proposition}[A change of rank]',r'''For sequences compare Marra and Spada
\cite[Definition~1.2, Theorem~2.1 and Lemma~2.3,
pp.~3--6]{CMSup}. Their two triangle identities compare
cofinal subsequences. Here at a limit stage we must impose
the identities for all earlier stages at once. Compare also
the discussion of smooth filtrations in
\cite[after Lemma~8.4, p.~24]{LRVSup}.''')
before(r'For the successor take the proper initial',r'''The cofinal family test is the sharply smaller relation
on the regular cardinals \(\pi^+,\kappa^+\).
For the method of enlarging a directed subposet compare
Makkai and Par\'e, \S2.3, and Ad\'amek and Rosick\'y,
Theorem~2.11, as reported in
\cite[p.~3]{BekeRosickyShift} and
\cite[0.2.32--34, p.~21]{LowSharp}. Compare reindexing
by bounded subdiagrams in
\cite[Proposition~4.1, p.~7]{BekeRosickyShift}.''')
t.write_text(f)
with (B/'TOME_references.bib').open('a')as out:print('\n'+src('XIII_SUP','extra.bib'),file=out)
