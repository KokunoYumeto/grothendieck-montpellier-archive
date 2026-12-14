from pathlib import Path
B=Path(__file__).resolve().parents[1]
p=B/'chapters/strata.tex';t=p.read_text()
if 'The inverse image to the center is the sheafification' in t:
 a=t.index('The inverse image to the center is the sheafification');b=t.index('By radial independence this colimit',a)
 t=t[:a]+r'''For noncompact $V$ allow a continuous positive width $r\leq1$
on $V$ as in Lemma~\ref{lem:strata32-star}. The same punctured
comparison holds. Exhaust each open strip of width $1$ or $r$ by
closed strips between fractions $1/n$ and $1-1/n$ of its width,
$n\geq3$. Take the closed interval hull of the two strips on
each vertical line. The endpoints are continuous. The hull and
both strips are products after affine rescaling along each line.
Restriction from the hull to either strip gives an equivalence by
the compact-interval calculation, since on each fibre it restricts
a locally constant sheaf between nonempty intervals. Pass to the
limits, interleaving with interiors as above, and glue back the
central slice. These tubes are cofinal among open neighborhoods of
$V$ in the star by compactness of the link and the variable-width
construction of Lemma~\ref{lem:strata32-star}. Thus the inverse
image to the center is computed by the colimit over them followed
by sheafification.
'''+t[b:]
 t=t.replace('The formula gives a sheaf by open-cover descent for homotopy types and\nagrees with the constant presheaf on a basis of contractible opens.',r'''This follows from the tensor and adjunction argument in
Lemma~\ref{lem:strata32-star}, using the singular homotopy type as in
Lemma~\ref{lem:strata32-attach}.''')
 p.write_text(t)
p=B/'chapters/link.tex';t=p.read_text()
t=t.replace('The next two examples separate this test from the behavior',r'''Corollary~\ref{cor:weight21-cofibration} gives the implication
to homotopical cofibration for classifying spaces.
The next two examples separate this test from the behavior''') if 'Corollary~\\ref{cor:weight21-cofibration}' not in t else t
p.write_text(t)
