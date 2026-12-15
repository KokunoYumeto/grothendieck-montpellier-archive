from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records/relations'
now=datetime.now(timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
p=B/'chapters/coherent_tests.tex'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
src=Path('/tmp/rigid_insp/CATHOTF.tex')
assert sha(src)=='49f90127f3675247f75ba77a371a52055e8bdfeb2e55791e913bf74102faf589'
t=p.read_text();before=sha(p)
def pre(key,u):
 global t
 assert t.count(key)==1,key
 t=t.replace(key,u.strip()+'\n'+key)
pre(r'Take the class of \(\sum_{j\ge2}2^{j!}\).',r"""
The distinction between a nonzero class and one of infinite
order is visible on cellular cochains. Collapse the ray of
vertices. Orient the cells of the mapping cylinders so that
the \(r\)-th boundary is \(e_r-2e_{r+1}\) on the circles.
A coboundary has coordinates \(a_r=b_r-2b_{r+1}\); hence
\[
      \sum_{r=0}^N2^r a_r=b_0-2^{N+1}b_{N+1}.
\]
Conversely, if the infinite sum is an integer \(b_0\), the
formula gives integers \(b_{N+1}\) by the congruences modulo
\(2^{N+1}\). Every \(2\)-adic integer is a sum of this form
by its digits. The cochain supported on the even indices with
value one represents \(-1/3\), a nonzero class of order three.
""")
pre(r'\subsection{What fundamental groupoids detect}',r"""
\paragraph{Restriction from the larger family.}
There is another description of the full faithfulness.
The density presentation of a space \(A\) is the colimit of
\(K\) over the category of finite CW types mapping to \(A\).
Indeed the corresponding presentation by representables of
\(R_\infty^{\rm fin}A\) gives this formula on evaluation at
a point. Mapping out gives
\[
 \operatorname{Map}(A,X)\simeq
 \lim_{(K\to A)\in(\mathcal A_{\rm fin}/A)^{\rm op}}
       \operatorname{Map}(K,X).
\]
Thus the larger presheaf is the right Kan extension of
the smaller one. Restriction back gives the original presheaf,
since the inclusion is full. The adjunction therefore computes
the same mapping spaces for both families.
""")
pre(r'\paragraph{The countable calculation by paths.}',r"""
\paragraph{A calculation by products.}
For a countable exhaustion use \eqref{eq:height-tower} and fix
a point of its right side. Before truncating the source the
fibre is the limit of a tower of \((n-1)\)-connected spaces
\(F_i\), the fibres of the truncation maps at the given points.
This follows by commuting limits. The tower limit is the
homotopy equalizer of the identity and the restriction shift
on \(\prod_i F_i\): its data are points and paths to the
restrictions of their successors, as verified below. The
projection to the product has nonempty fibres, products of
path spaces, each \((n-2)\)-connected. Thus the limit is
\((n-2)\)-connected, where \((-1)\)-connected means nonempty.
This proves the countable range directly.
""")
pre(r'For either family let',r"""
For comparison, the action on free homotopy classes gives
the same conclusion without taking that kernel. The point
test identifies components and fundamental groups. In a fixed
component the free sphere classes are the orbits of the latter
group on the based classes
\cite[Proposition~4A.2, p.~422]{Hatcher2002}. For \(r\geq2\) an
equivariant homomorphism inducing a bijection on orbits is
onto, since its image is stable and meets every orbit, and its
kernel is zero, since the orbit of zero is a singleton.
""")
t+=r"""
\paragraph{A reversal by translation alone.}
In the rational example for \(n\geq2\) one can take \(P=E\).
Translation \(U\) by \(s\) becomes the identity up to coherent
homotopy after testing. Its square sends zero to the section
of class \(2[s]\), still nonzero over the rationals. The orbit
argument in Theorem~\ref{thm:height-sharp} separates this section
from zero even as a free map. Thus \(U^2\ne 1\), and
\(U\operatorname{pr}_1\) again fails associativity by cancellation.
Taking components of the tested homotopy gives the same failure
of detection at height one. These examples concern the inference
from tests. For Moore paths concatenation is strictly associative
by addition of lengths and reversal squares to the identity by
reflection of the parameter. Transport to another path construction
requires a comparison respecting the operations.
"""
assert not (R/'HEIGHT_RETURN.json').exists()
p.write_text(t)
rep={'when':now,'author':who,'url':'https://raw.githubusercontent.com/KokunoYumeto/grothendieck-derivateurs/0a67baefdb41dc2778c50d6d171ed2c46dfc882b/raw/pro_returns/1_CATHOT/CATHOT/sections/F.tex','sha256':sha(src),'before':before,'after':sha(p),'scope':'Recovered AI predecessor after the manuscript was written, F.5–13. No use as human credit. No inventory movement.'}
(R/'HEIGHT_RETURN.json').write_text(json.dumps(rep,indent=2,ensure_ascii=False)+'\n')

data=[
('thm:height-freyd','F.5','The tagged evaluation on a small set of objects is faithful; simple connectivity is enough to remove the free-versus-based qualification in the nonconcreteness argument.'),
('prop:height-telescope','F.6','The earlier alternating digits only assert nonvanishing and are correct. Recovered cellular calculation, plus the infinite-order test by nonperiodicity. The two targets of the ind-epimorphism test are constant.'),
('prop:height-dense','F.7–8','Added the right Kan extension calculation using exactly the slice of finite types mapping into the chosen test. The point adjunction already proved density for both categories. Infinite nerve dimension alone is insufficient for noncompactness.'),
('thm:height-reflect','F.9','The alternative orbit argument uses equivariance of a homomorphism and the singleton orbit of zero, and needs the action group identified first. Verified Hatcher Proposition 4A.2 p.422.'),
('prop:height-top','F.10','Relative suspension with the disjoint basepoint agrees with looping the mapping space at zero. Discrete values force injectivity of evaluation into the product at the top degree.'),
('thm:height-cardinal','F.11','Added the product and shift calculation at countable height. For height one only nonemptiness of the inverse limit of connected spaces is asserted. A path model justifies the homotopy equalizer.'),
('thm:height-sharp','F.12','Checked F.12a–e: equivariant cochains, averaging, the finite-image criterion for factoring finitely many conjugations, the limit of fibres over a truncated base, and the detection of a section by its composite. Nonfullness below the top degree is not inferred from failure of injectivity.'),
('prop:height-composition','F.13','In the earlier rational construction translation twice remains nonzero. In the general two-coordinate construction the transposition prevents doubling a torsion class. Both distinguish failure of a testing inference from the geometry of a specified path space.')]
with (B/'CHECK_EVENTS.tsv').open('a',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 for label,id,remark in data:w.writerow([label,now,who,'targeted proof check','Recovered project comparison '+id+'. '+remark,''])
with (B/'records/height/COMPARISON.md').open('a') as f:
 f.write('\n## Source subsequently located — '+now+'\n\nThe earlier missing indexed path was resolved by the pinned mirror in records/relations/HEIGHT_RETURN.json. It is not a source of human provenance. The text of F.5–13 was read after the proofs in the first edition of this section. These comparisons are targeted checks. In particular, F.6 never asserts infinite order of its alternating class.\n\n')
 for l,id,d in data:f.write('* '+l+' — '+id+': '+d+'\n')
print(rep)
