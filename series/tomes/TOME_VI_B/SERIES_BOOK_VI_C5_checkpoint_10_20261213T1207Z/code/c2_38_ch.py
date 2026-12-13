from c2_ch36 import *
chapter=r'''\chapter{How many cells must one attach?}
\label{chap:xv-cells}

An arrow between one-dimensional vector spaces can have any
scalar as its coefficient. Up to changes of basis it has only
two possible forms. The distinction matters twice in XV.
Attaching cells requires a separate cell for each square.
Even when counting only the isomorphism classes of the
answers, one must keep track of the actual maps in a diagram.

\begin{enumerate}
\item Attach all the cells of one stage by taking the filtered
colimit of the finite partial attachments. This makes the
comparison of two choices of generators explicit.
\item In a graph a new vertex can pose a new lifting problem.
We use this observation to test the ordinal in the construction.
\item Present a diagram by partial lists of generators and
relations. At too small a rank a new distinguished point can
prevent the presentation of even one arrow.
\item Count arrows on a skeleton. We show why counting only
isomorphism classes fails, first for vector spaces and then
for systems on the countable ordinals.
\item Factorization tests for weak equivalences distinguish
the given classes from their closures under retracts.
\end{enumerate}

'''
o=src('XV_ORD','proposed.tex')
o=o.replace(r'\section{Counting the squares}',src('XV_SIZE','diagrams.tex')+'\n\n'+src('XV_SIZE','support.tex').replace('generate by strict epimorphic families','strictly generate in the sense of SGA~4')+'\n\n'+r'\section{Counting the squares}')
o=o.replace(r'\begin{proposition}[The estimates with actual arrows]',src('XV','orbit.tex')+r'''

\subsection{Counting on a skeleton}
\begin{proposition}[The estimates with actual arrows]''')
o=o.replace(r'\begin{proposition}[Comparison of presheaves]',r'''The following refinement is due to the commentary on
XV, \S2, by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
It uses the description of simultaneous attachment in
Grothendieck's (1.18), ms.~p.~8.

\begin{proposition}[Comparison of presheaves]''')
o=o.replace('The method is Quillen', 'The method is Quillen')
o=o.replace("One might still hope", "One might still hope")
o=o.replace("Take finite-to-one maps",r"""Take finite-to-one maps""").replace('the groups themselves.', 'the groups themselves.')
o=o.replace('and every other value as zero.',r'''and every other value as zero.''')
o+= '\n'
for fold,fil in [('XV_ORD','low.bib'),('XV_SIZE','diagrams.bib'),('XV','orbit.bib')]:
 bib=src(fold,fil)
 if bib.split('{',1)[1].split(',')[0] not in (B/'TOME_references.bib').read_text():add('TOME_references.bib',bib)
p=B/'TOME.tex';txt=p.read_text()
if '38_cells'not in txt:p.write_text(txt.replace(r'\input{chapters/37_squares}',r'''\input{chapters/37_squares}
\input{chapters/38_cells}'''))
p=B/'chapters/36_lifting.tex';p.write_text(p.read_text().replace('Proposition~7.2(i), pp.~29--30','Proposition~7.2(i), p.~47, proof pp.~49--50'))
p=B/'chapters/38_cells.tex'
assert not p.exists()
p.write_text(chapter+o)
print([z[3] for z in numbered(p.read_text())])
