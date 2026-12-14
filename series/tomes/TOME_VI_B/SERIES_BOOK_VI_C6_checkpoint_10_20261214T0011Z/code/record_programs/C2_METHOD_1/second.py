from pathlib import Path
import difflib, hashlib, csv
here=Path(__file__).resolve().parent
book=here.parents[1]
name='chapters/32_cocones.tex'
s=(book/name).read_text()
(here/'FOLLOWUP_BASE.txt').write_text(hashlib.sha256(s.encode()).hexdigest()+'  '+name+'\n')
changes=[]
def add(l,a,b,anchor,repl):
    old=''.join(s.splitlines(keepends=True)[a-1:b])
    assert anchor in old and ('\\label{'+l+'}') in s,(a,old)
    changes.append([l,a,b,old,old.replace(anchor,repl)])
add('thm:fb42-height',3025,3026,r"""Degreewise symmetric power preserves
this homotopy,""",r"""Degreewise symmetric power preserves
this homotopy by Dold's prolongation theorem
\cite[Theorem~5.6, p.~68]{Dold44},""")
add('prop:sa45-rank',4598,4600,r"""boundary formulas for the two- and one-simplices. For a free
group \(H\) this module is free on the generators of any free
basis, by expanding reduced words.""",r"""boundary formulas for the two- and one-simplices. For a free
group \(H\) this module is free on the generators of any free
basis, by expanding reduced words. In these coordinates we
recover Fox's free derivatives after changing coefficients
\cite[\((1.2)'\), p.~549, and (2.1)--(2.3), pp.~550--551]{Fox1953C2}.""")
add('thm:sa45-local',4742,4743,r"""Degreewise symmetric powers preserve it and the prism
operator returns a chain homotopy. See""",r"""Dold's prolongation theorem \cite[Theorem~5.6, p.~68]{Dold44}
applies to the degreewise symmetric powers. The prism operator
then returns a chain homotopy. For the chain comparisons see""")
add('thm:sa46-obstruction',5284,5285,r"""by Lazard's theorem \cite[Theorem~10.81.4]{Stacks45} and
the finite free bar calculation \cite[\S7.2, p.~2593]{TSA42}.""",r"""by Lazard's theorem \cite[Chapter~I, Theorem~1.2, p.~84]{Lazard45}
and the finite free bar calculation of Touz\'e
\cite[\S7.2, p.~2593]{TSA42}. See also
\cite[Theorem~10.81.4, Tag~058G]{Stacks45} for the flat module criterion.""")
add('thm:sa46-tower',6020,6020,r"""we shall vary the words at a later stage. A word in a free basis has a nontrivial expansion""",r"""we shall vary the words at a later stage.
We use Magnus's expansion \cite[\S1, Hilfssatz~1,
(5) and (11)--(12), pp.~261--263]{Magnus1935C2}
with the coefficient argument of Kassel and Turaev
\cite[Proposition~7.10, p.~279]{KasselTuraev2008C2}.
A nonidentity element of a free group has expansion different from one""")
add('thm:sa46-tower',6021,6021,r"""For a field character \(\chi\) the twisted chain of a word satisfies""",r"""We now apply Fox's product rule, as in his commutator
calculation \cite[\((1.2)'\) and (1.6), p.~549, example
before (2.6), p.~552]{Fox1953C2}. For a field character
\(\chi\) the twisted chain of a word satisfies""")
add('thm:sa46-anti',6194,6195,r"""The rational linear parts are invertible, so the same
power series argument proves injectivity.""",r"""The rational linear parts are invertible, so the
Magnus expansion again gives injectivity
\cite[\S1, Hilfssatz~1, pp.~261--263]{Magnus1935C2}.""")
add('prop:sa47-extension',6801,6802,r"""This uses the chain telescope, with injective difference
map on the direct sum and cokernel the indicated colimit.""",r"""For this presentation of the direct limit compare Bass
\cite[Lemmas~1.1--1.2, pp.~468--469]{Bass44}.
In the chain telescope the difference map on the direct sum
is injective with cokernel the indicated colimit.""")
p=s.splitlines(keepends=True)
for l,a,b,old,new in reversed(changes):
    p[a-1:b]=[new]
(here/'follow-up.patch').write_text(''.join(difflib.unified_diff(s.splitlines(keepends=True),''.join(p).splitlines(keepends=True),'a/'+name,'b/'+name)))
with (here/'FOLLOWUP.tsv').open('w',newline='') as out:
    w=csv.writer(out,delimiter='\t',lineterminator='\n')
    w.writerow(['label','first','last','before','after'])
    for l,a,b,old,new in changes:w.writerow((l,a,b,old.strip().replace('\n',r'\n'),new.strip().replace('\n',r'\n')))
