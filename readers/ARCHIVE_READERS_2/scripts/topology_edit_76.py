from topology_edit import addlines
addlines(r'''
142_scan070:26	We shall describe the action of a $u\in\Gamma$ \inserted{on a full sub\unsure{groupoid|groupoid} of $\Pi_1(X)$} by means of the elements $f_{l}(u)$, or $g_{l}(u)$, for a suitable system of generators \unsure{of the|of the} \unsure{corresponding|corresponding|corresponding} \inserted{full \unsure{groupoid|groupoid}} of $\Pi_1(X)$. In the case of a
142_scan073:16	then for every $x\in T$ we have a canonical isomorphism
142_scan073:28	(NB this arrow depends on the choice of $x,y$ \unsure{over|over} $px,py$ --- but normally $p$ will be injective).
142_scan073:30	By means of the isomorphisms (15), we can consider $f_{l_{y,x}}(u)$ and $g_{l_{y,x}}(u)$ (\inserted{at \unsure{least}} if $x,y\in T_K$ i.e. $p(x),p(y)\in X_K$) as elements of the same group $\pi$ \unsure{(14)}, \deleted{\unsure{let|let}} and in fact these two elements reduce to one and the same element, namely
142_scan074:2	Formulas (10) (11) therefore reduce \unsure{to|:} the formula
142_scan074:7	formula (12) to the iterated formula of this one
142_scan074:13	Of course, the invariants $g_l(u)$ \inserted{or $f_l(u)$} \unsure{can|\deleted{can}} be considered as described by the preceding invariants of the type $g_{y,x}^T$, by taking \deleted{$\unsure{T}$} for example $T=[0,1]$, $p$ a map $[0,1]\unsure{\longrightarrow|\relbar\joinrel\relbar}X$ \unsure{giving} rise \deleted{\unsure{to the}} path $l$ (rath\unsure{e|e}r, \unsure{to|:} the class of paths\ldots) so that we shall have
142_scan074:21	\margin{Another ``\unsure{illuminating}'' example : if $x_0\in X_K$ is fixed, for the $y\in X_K$ ``close'' to $X$, let us choose ``direct'' paths $x_0\longrightarrow y$ (``close'' to $x_0$) we find invariants $g_{\unsure{yx_0|y,x_0}}(u)\in\Pi_1(X;x_0)$}
142_scan074:26	To compare the invariants $g_{x,y}^T$ associated with different $1$-connected spaces \unsure{over|over} $X$, it suffices to look at the case where we have a commutative diagram.
142_scan075:21	whence \deleted{\unsure{functions|functions}} \inserted{groups}
142_scan075:31	\pi_\alpha\overset{\text{definition}}{=}\pi_1(X,\unsure{T}_\alpha)
142_scan075:46	we \deleted{\unsure{consider the groups}}
142_scan075:47	\inserted{know that for} $T_{\deleted{i}\inserted{\alpha}}\subset T_{\deleted{j}\inserted{\beta}}$, we have
142_scan075:69	\deleted{$\pi_0(I)\unsure{\longrightarrow|\leftrightarrow}\pi_0(X)$ \unsure{is|is} bijective}
''')
import json
from topology_edit import D
p=D/'topology_patches.json'; d=json.loads(p.read_text()); d.pop('142_scan070:26',None);p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
