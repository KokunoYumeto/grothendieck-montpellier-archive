from c2_ch36 import *
D=A/'C2_R35'
p=B/'chapters/slices.tex';m=B/'TOME.tex';bib=B/'TOME_references.bib'
c=p.read_text()
pre=src('R35','pre.tex').replace('We use the polarity theorem in the form stated by McNulty',r'''For closure and the correspondence on closed subsets see
Ore \cite[Theorem~2, p.~496, and Theorem~8, p.~503]{OreDual45}.
Ore credits the relation construction to Garrett Birkhoff.
We use the unrestricted formulation in McNulty''')
pl=src('R35','principal.tex').replace('each set as the union of its singletons.',r'''each set as the union of its singletons. This is the
reconstruction by Ore
\cite[Theorem~10, pp.~503--504]{OreDual45}.''')
ex=src('R35','examples.tex').replace('Over the real or complex numbers use Schaefer and Wolff',r'''For real or complex dual pairs use the separation argument
of Grothendieck \cite[Chapter~II, \S9, Theorem~5 and
Corollary~1, pp.~62--63]{GrothDual45} and the treatment
of Schaefer and Wolff''')
tr=src('R35','transport.tex')
for key,extra in [('For a relation between sets',pre),(r'\begin{proposition}[The join in the principal case]',pl),(r'In the following calculation \(W\) need only contain',ex),(r'\subsection{The two directions in categories}',tr)]:
 assert c.count(key)==1,key
 c=c.replace(key,extra+'\n\n'+key)
assert 'par:biloc33-examples'not in p.read_text()
assert not any('{'+k+',' in bib.read_text() for k in re.findall('@\\w+\\{(.*?),',src('R35','extras.bib')))
if '--apply'in sys.argv:
 p.write_text(c)
 bib.write_text(bib.read_text().rstrip()+'\n\n'+src('R35','extras.bib')+'\n')
 add('NOTATION.md','## The polarities in II and Chapter 12\n\nThe two maps in II (5.15)–(5.18) are beta from P to Q and alpha from Q to P. In (5.20) c is the composite on P and the closed subset is the lower set of the closed join. The corrected right hand class in (6.7) is T_W(A), with target fixed. Stab(A) requires retention of A itself.')
