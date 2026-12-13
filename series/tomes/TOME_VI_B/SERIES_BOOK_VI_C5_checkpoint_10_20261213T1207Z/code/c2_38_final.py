from c2_38_i import *
p=B/'chapters/38_cells.tex'
def sub(old,new):
 global c
 assert c.count(old)==1
 c=c.replace(old,new)
 for z in inv:
  if old in z['statement']:z['statement']=z['statement'].replace(old,new)
sub(r'''Yet the endpoint filtration at \(\pi\) fails even to generate
the arrow category by colimits, and \(F_\pi\) does not''',r'''Yet some arrows are not colimits of diagrams of arrows
between terms of \(F_\pi\), and \(F_\pi\) does not''')
sub('clause even for arrows.',r'''clause even for arrows.

The qualification about a single colimit matters.
The arrow just excluded is an iterated colimit.
First take the arrows \((\varnothing,1)\to(U,1)\)
over all subsets \(U\subseteq S\) of size at most \(\pi\).
Their colimit has target \((S,\{x,*\})\), with the
source point sent to \(x\). Into this arrow take two
maps from the bounded arrow
\((\varnothing,\varnothing)\to(\varnothing,1)\),
selecting respectively \(x\) and \(*\) at the target.
Their coequalizer identifies these two elements without
changing the source. It is precisely the excluded arrow.''')
sub('with additional closure operations for the individual squares.',r'''with additional closure operations for the individual squares.
Lemma~\ref{lem:po35-access} used this last idea for small
submaps of functors. Here the terms of the presentation
need not map monomorphically to its colimit.''')
sub('The theorem uses a presentation of each arrow as a single filtered\ncolimit. The proof does not silently replace this requirement\nby membership in an iterated closure. Nor does it extract',r'''The theorem uses a single filtered presentation of each
weak arrow. It leaves open how to extract''')
sub('In either construction any square','In either construction any square')
sub('on p.~26.', 'on p.~26.') if c.count('on p.~26.')==1 else None
p.write_text(c)
check(5,'C2_XV/GATES_CC.md','The bad arrow itself occurs after a second colimit. The direction of both squares into the union and the universal property of the pointwise coequalizer were checked. Wording explicitly limited to a single diagram.','coherent37')
ai(5,'SERIES_BOOK_VI_C2, coherent37, Chapter 38 gate review','The two choices of the target point yield the missing arrow by coequalizer after one bounded-source diagram colimit.')
ai(13,'SERIES_BOOK_VI, Chapter 15, Lemma 15.5, records/poles35/COMPARISON.md','The witness closure in the criterion generalizes the earlier construction by bounded submaps. Here bounded subdiagrams suffice, with no subobject restriction.')
for z in pr:
 if z['statement'].endswith('[thm:xv-selection]')and z['names']=='Grothendieck':z['new_and_whose']+=' The witness step extends the Chapter 15 argument of SERIES_BOOK_VI, Lemma 15.5, '+y+'.'
 if z['statement'].endswith('[ex:xv-support]')and z['names']=='Grothendieck':z['new_and_whose']+=' The two-step countercheck is due to the chapter reader coherent37, '+y+'.'
update(*zip(names,items))
