"""Assemble a proposed Chapter 29 addition in this record only."""
from pathlib import Path
import re
out = Path(__file__).resolve().parent
src = out.parents[3] / 'd'
docs = {}
for number in ('06', '08'):
    files = list(src.glob(number+'_*'))
    assert len(files) == 1
    docs[number] = files[0].read_text(encoding='utf-8').splitlines()

def passage(number, start, end):
    lines = docs[number]
    assert not any(line.strip() for line in lines[start:end:2])
    return '\n'.join(line.replace('\xa0',' ').rstrip() for line in lines[start-1:end:2])

def part(start, end):
    return passage('08', start, end)

intro = r"""\section{Further restrictions on a possible witness}
Theorem~\ref{thm:pof-card} bounds the size of a possible witness.
We now obtain large images for composites of any prescribed length
and give an obstruction to describing those images by analytic sets.
Below \(DV=V^\vee\) denotes the dual of a finite spectrum.
In a discussion of ghosts for \(R\), the letter \(R\) denotes
a spectrum."""
tests = r"""For subsets of any abelian group \(M\) we use the same
definition of separation, taking \(a,x\in M\)."""
dual = r"""\begin{proof}
Put \(Y=W\wedge X\) and choose \(b\) such that \(DW\)
is \(b\)-connective. By Corollary~\ref{cor:f14-cross-rank},
Theorem~\ref{thm:f14-cross} applies to \(Y\) with the given
\(k,d\) and initial bound \(m-b\).
If \(T_r\) are its probes, then \(DW\wedge T_r\)
is \((m+rk)\)-connective. Smashing the maps with \(DW\)
preserves their vanishing after smashing with \(R\).
The natural identifications
\([T_r,Y]\cong[DW\wedge T_r,X]\) preserve the image groups
by finite duality. The rank assertion follows from the second
part of Corollary~\ref{cor:f14-cross-rank}.
\end{proof}"""
forces = r"""discrete probe groups. For every \(d\geq1\), some composite of
\(d\) finite ghosts acts nontrivially on \([-,Y]\).
Otherwise every corresponding image for \(Q\) would lie in
the countable image from \(P'\), contrary to
Theorem~\ref{thm:f14-cross} with \(k=0\)."""
items = [intro,passage('06',83,689),part(3,71),tests,part(73,493),part(529,565),
         dual,part(761,881)+'\n'+forces,part(891,907),part(911,1023)]
tex = '\n\n'.join(items)+'\n'
tex = re.sub(r'(?m)^(\\(?:begin\{(?:theorem|corollary|proposition|lemma|proof)\}|paragraph))',r'\n\1',tex)
tex = re.sub(r'(?m)^(\\end\{(?:theorem|corollary|proposition|lemma|proof)\})',r'\1\n',tex)
tex = re.sub('\n\n\n+', '\n\n', tex)
tex = re.sub(r'(?<=\S) {2,}', ' ', tex)
tex = tex.replace('In this model a cell means one of the cones on shifts of \\(H\\),\nrather than an individual sphere cell in a CW refinement.', 'For this argument we take a cone on a shift of \\(H\\) as a unit\\n'.replace('\\n','\n')+'of the construction. It contains countably many ordinary CW cells.')
bib = part(497,525)+'\n'+part(1027,1041)+'\n'
(out/'F14_insert.tex').write_text(tex, encoding='utf-8')
(out/'F14_additions.bib').write_text(bib, encoding='utf-8')
for name, start, end in [('PROVENANCE',1045,1057),('CHECK_EVENTS',1061,1073)]:
    data = '\n'.join(re.sub(r'\xa0{4,}', '\t', row) for row in docs['08'][start-1:end:2])+'\n'
    (out/('imported_'+name+'.tsv')).write_text(data, encoding='utf-8')
