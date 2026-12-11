# Independent statement-only derivation

Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V.

## Status and scope

This document records a derivation undertaken using only the target and the four permitted statements in `ASSIGNMENT.md`, elementary metric topology, and the definitions explicitly written here. Sections 8–10 close the simultaneous induction and establish the entire target. The detailed constructions preceding them are components of that completed induction. No external proof or reviewer report has been consulted.

## Exact target being considered

The ambient space is a metric space \(X\) with a finite closed filtration \(\varnothing=X^{-1}\subset X^0\subset\cdots\subset X^{n-1}=X\). Its original strata are \(S_i=X^i\setminus X^{i-1}\), omitting empty ones. For every \(i<j\), the pair \(S_i\subset S_i\cup S_j\) is forward tame, with the original stratum preserved before the last deformation time, and its ordinary compact-open homotopy-link evaluation is a Hurewicz fibration for arbitrary parameter spaces.

For every closed union \(Y\) of whole original strata, the target requires forward tameness of \(Y\) with preservation of each original stratum before the last time, and a stratified system of Hurewicz fibrations \(q:\operatorname{holink}(X,Y)\to Y\), including strong compatible neighborhood deformation data over each closed skeleton. The finite-poset target has closed lower unions and pair hypotheses for comparable labels.

All path spaces below carry the ordinary compact-open topology. For a metric target, a bounded compatible metric identifies that topology with the uniform metric topology on the compact interval \(I=[0,1]\). This follows by the finite-subcover proof of the compact-open/uniform equivalence. For every metric subspace \(M\subset X\), the inclusion \(M^I\to X^I\) is a topological embedding: its uniform metric is the restriction of the same uniform metric on \(X^I\). In particular these path spaces, and their subspaces, are metric; no compact generation modification is being silently made.

## Working derivation

### 1. Reordering a closed union into an initial block

Let \(K\subset\{0,\ldots,n-1\}\) and suppose \(Y=\bigcup_{i\in K}S_i\) is closed in \(X\). Order the labels in \(K\) increasingly, followed by the labels outside \(K\), also increasingly. Every prefix in the first block has the form \(Y\cap X^r\), and every prefix containing the first block has the form \(Y\cup X^r\). Consequently every prefix is closed. The strata of this reordered filtration are exactly the original subsets \(S_i\), with no division into components.

Every pair whose order is unchanged retains its supplied hypotheses. An inverted pair has labels \(i<j\), with \(i\notin K\) and \(j\in K\); its new lower stratum is \(S_j\). In the subspace \(D=S_i\cup S_j\), the subset \(S_i=D\cap X^i\) is closed and the subset \(S_j=D\cap Y\) is closed. Hence both are open as well. The open neighborhood \(S_j\) itself, with the stationary deformation, supplies forward tameness of \(S_j\) in \(D\). The corresponding homotopy link is empty: a path starting in \(S_j\) and lying in \(S_i\) at every positive time would have inverse image of the open set \(S_j\) equal to \(\{0\}\), which is not open in \(I\). The empty map \(\varnothing\to S_j\) is a Hurewicz fibration: every lifting problem with an initial lift into the empty space has empty parameter space. Thus the reordered filtration satisfies all the pair hypotheses, with their ordinary topologies.

This gives an exact reduction of the arbitrary closed-union conclusion to its initial-block case. No incidence assumption is used.

### 2. Finite-poset reduction

Let \(P\) be a finite poset indexing disjoint strata, and suppose every union indexed by a lower subset of \(P\) is closed. Choose a linear extension of \(P\). Each initial segment is a lower subset and therefore is closed, producing a finite closed filtration with exactly the original strata.

If \(p,q\) are incomparable, then in \(D=S_p\cup S_q\) one has
\[
D\cap\bigcup_{r\le p}S_r=S_p,
\qquad
D\cap\bigcup_{r\le q}S_r=S_q.
\]
Both subsets are closed in \(D\), and therefore both are open in \(D\). The stationary neighborhood deformation and empty-homotopy-link argument of Section 1 prove the required ordered-pair hypotheses for either order of this incomparable pair. Comparable labels occur in their prescribed order and retain the supplied pair hypotheses. Thus the linear-filtration target applies to the poset space through this explicit linear-extension filtration once its proof in Sections 8–10 is complete. For all lower unions in the induced poset on a closed union \(Y\), the additional closedness and strong-data verification is given at the end of Section 10.

### 3. Strong compatible homotopy-link deformation from ambient tameness

The following construction establishes the strong compatibility requirement once the corresponding ambient tameness has actually been obtained.

Let \(J\subset Y\subset X\) be closed unions of original strata. Suppose an open neighborhood \(W\subset X\) of \(J\) and a deformation \(G:W\times I\to X\) have already been constructed, such that \(G(x,0)=x\), \(G(j,s)=j\), \(G(W,1)\subset J\), and \(G(x,s)\) remains in the original stratum of \(x\) for \(s<1\). Define
\[
E=\operatorname{holink}(X,Y),\qquad q(\omega)=\omega(0),\qquad E_W=q^{-1}(W\cap Y).
\]
The subspace \(E_W\) is open in \(E\). The downstairs deformation is
\[
h:(W\cap Y)\times I\longrightarrow Y,
\qquad h(y,s)=G(y,s).
\]
The stated target follows because every stratum containing \(y\) belongs to \(Y\), and \(G(y,1)\in J\subset Y\).

Choose a bounded compatible metric \(d\) on \(X\). For each \(\omega\in E_W\), continuity and \(\omega(0)\in W\) give an open neighborhood \(O_\omega\) in \(E_W\) and a number \(a_\omega\in(0,1/2]\) such that
\[
\eta([0,2a_\omega])\subset W\quad\text{for all }\eta\in O_\omega.
\]
To justify the open neighborhood, choose \(b>0\) with \(\omega([0,b])\subset W\); compactness allows a smaller \(b\) for which that compact image has positive distance from \(X\setminus W\), and use a sufficiently small uniform-metric neighborhood. Take a locally finite partition of unity \((\phi_\lambda)\) subordinate to a refinement of these neighborhoods, assigning to each \(\lambda\) one valid number \(a_\lambda\). Put
\[
b(\omega)=\sum_\lambda\phi_\lambda(\omega)a_\lambda.
\]
At each \(\omega\), only finitely many summands are nonzero. Each associated \(a_\lambda\) is valid for this \(\omega\); their largest value is therefore valid, and \(b(\omega)\) is no larger. Hence \(b:E_W\to(0,1/2]\) is continuous and \(\omega([0,2b(\omega)])\subset W\).

When \(J\ne\varnothing\), set
\[
\varepsilon(\omega)=\min\{b(\omega),d(q(\omega),J)\}.
\]
It is continuous, vanishes precisely on \(q^{-1}(J)\), and is positive elsewhere. Define the adjoint of the upstairs deformation by
\[
\widetilde h(\omega,s)(t)=
\begin{cases}
\omega(t),&q(\omega)\in J,\\
G\!\left(\omega(t),s\left(1-\dfrac{t}{\varepsilon(\omega)}\right)\right),
&q(\omega)\notin J,\ 0\le t\le\varepsilon(\omega),\\
\omega(t),&q(\omega)\notin J,\ \varepsilon(\omega)\le t\le1.
\end{cases}
\]
At the overlap \(t=\varepsilon(\omega)\), the formulas agree because \(G(x,0)=x\). At \(t=0\), the formula has value \(G(q(\omega),s)=h(q(\omega),s)\). For every \(t>0\) in the deformed portion, the deformation time is strictly less than \(1\). Therefore the value remains in the original stratum of \(\omega(t)\), a stratum outside \(Y\). The remaining values are unchanged. Thus every output is an element of \(E\),
\[
q\widetilde h=h(q\times\mathrm{id}),
\qquad \widetilde h(\omega,0)=\omega,
\qquad \widetilde h(E_W,1)\subset q^{-1}(J),
\]
and \(\widetilde h\) fixes every element of \(q^{-1}(J)\).

Here is continuity at the only additional boundary, \(q(\omega_0)\in J\). Write \(j=q(\omega_0)\). For every neighborhood \(O\) of \(j\), continuity of \(G\) on \(W\times I\), the identities \(G(j,r)=j\), and compactness of \(I\) give a neighborhood \(N\subset W\) of \(j\) such that \(G(N\times I)\subset O\). Whenever \(\omega\to\omega_0\) uniformly, one has \(\varepsilon(\omega)\to0\). Consequently \(\omega(t)\in N\) for all \(0\le t\le\varepsilon(\omega)\), once \(\omega\) is sufficiently close to \(\omega_0\). Both the deformed and undeformed initial pieces are therefore arbitrarily close to \(j\); the remaining path is unchanged. This proves uniform convergence \(\widetilde h(\omega,s)\to\omega_0\), uniformly for \(s\in I\). Away from this boundary, the ordinary pasting lemma on the sets \(t\le\varepsilon(\omega)\) and \(t\ge\varepsilon(\omega)\), followed by compact-open adjunction, proves continuity. Thus the construction is continuous in the ordinary compact-open topology.

For \(J=\varnothing\), use the empty neighborhood and empty deformation; for \(J=Y\), the stationary deformation on \(Y\) and on \(E\) supplies the compatibility requirement directly. If a separate NDR function is part of the convention, metric normality gives a continuous \(u:Y\to I\) vanishing precisely on \(J\), with \(u^{-1}([0,1))\subset W\cap Y\), after shrinking to an open neighborhood of \(J\) with closure contained in \(W\cap Y\). Its pullback \(u\circ q\) is the corresponding upstairs function.

This section proves the full strong compatibility construction from already established ambient tameness of \(J\). It does not derive that tameness from the pair hypotheses.

### 4. Universal metric parameters for the ordinary Hurewicz property

For a continuous map \(p:E\to B\) of metric spaces, define
\[
\mathcal U_p=\{(e,\gamma)\in E\times B^I:p(e)=\gamma(0)\}.
\]
It is a metric subspace of a product of metric spaces. A continuous map
\[
\Lambda:\mathcal U_p\times I\to E,
\qquad
\Lambda(e,\gamma,0)=e,
\qquad
p\Lambda(e,\gamma,s)=\gamma(s),
\]
solves every Hurewicz lifting problem, including those with arbitrary parameter spaces. Indeed, for an arbitrary parameter space \(D\), an initial lift \(f:D\to E\), and a homotopy \(F:D\times I\to B\), compact-open adjunction makes
\[
D\longrightarrow\mathcal U_p,
\qquad d\longmapsto(f(d),F(d,-))
\]
continuous, and its composite with \(\Lambda\) is the required lift. Thus use of the permitted metric parameter inputs can establish the arbitrary-parameter Hurewicz property only after this universal metric lifting problem is actually solved. Merely solving a proper subclass of metric lifting problems would not suffice.

For an already known ordinary holink fibration, the supplied path-completion statement also makes its universal lift endpoint-preserving. Apply that statement on \(\mathcal U_q\), with its distinguished closed subset empty, the initial path \(f(\omega,\gamma)=\omega\), the starting-point homotopy \(h((\omega,\gamma),s)=\gamma(s)\), and the restriction to \(s<1\) of any Hurewicz lift. The resulting lift has endpoint \(\omega(1)\) at every deformation time. Its positive path values remain in the same common positive-time target subset. This observation uses an already established fibration; it cannot establish that initial fibration by itself.

### 5. Converting the supplied approximate lift into an exact holink lift

Here the approximate-lifting input is used only for a system that has already been constructed. Let its total space be an ordinary homotopy link
\[
q:E=\operatorname{holink}(R\cup T,R)\longrightarrow R,
\]
so every positive path value lies in \(T\). Let \(D\) be metric, let \(F:D\times I\to R\) be a stratum-preserving homotopy, and let \(f:D\to E\) be its initial lift. The supplied approximate-lifting theorem gives
\[
P:D\times I\times[0,1)\to E,
\qquad P(d,0,a)=f(d),
\]
with \(qP\) extending continuously to a map
\[
g:D\times I\times I\to R,
\qquad g(d,s,1)=F(d,s).
\]
In particular \(g(d,0,a)=F(d,0)\) for all \(a\in I\).

An exact lift with fixed endpoint can be constructed directly. Put
\[
\mathcal D=D\times I\times(0,1],
\qquad
v(s,t)=s(1-t),
\qquad
a(s,t)=\frac{s(1-t)}{s(1-t)+t},
\]
and define the continuous path-valued map
\[
R(d,s,t)=P(d,v(s,t),a(s,t)).
\]
The denominator is positive on \(\mathcal D\), and \(a(s,t)<1\). Write
\[
\epsilon(d,t)=t+\sup_{0\le u\le t}d_X(f(d)(u),f(d)(0)),
\]
where \(d_X\) is a bounded compatible metric on \(R\cup T\). This is continuous, positive for \(t>0\), and tends to zero locally uniformly in \(d\) as \(t\to0\). For \(w=(d,s,t)\in\mathcal D\) and \(c\in[0,1]\), set
\[
m(w,c)=\sup_{0\le u\le tc}d_X(R(w)(u),R(w)(0)).
\]
Uniform convergence of paths and uniform continuity on the compact interval prove continuity of \(m\), and \(m(w,c)\) is nondecreasing in \(c\). At every \(w\), sufficiently small positive \(c\) has \(m(w,c)<\epsilon(d,t)\).

A locally finite partition of unity subordinate to open neighborhoods on which chosen positive constants satisfy this last inequality gives a continuous \(c_0:\mathcal D\to(0,1]\) satisfying it. The weighted average is admissible because at each point it is bounded by the largest of the finitely many admissible constants, and the admissible constants form an initial interval.

The closed subset
\[
C=(D\times\{0\}\times(0,1])\cup(D\times I\times\{1\})
\]
lies in the open set
\[
N=\{w:m(w,1)<\epsilon(d,t)\}.
\]
Indeed, on \(C\) the path \(R(w)\) is \(f(d)\). Metric normality supplies a continuous \(\rho:\mathcal D\to[0,1]\) with \(\rho|_C=1\) and \(\rho=0\) outside \(N\). Set
\[
c(w)=\rho(w)+(1-\rho(w))c_0(w),
\qquad b(w)=t\,c(w).
\]
Where \(\rho(w)>0\), the value \(1\) is admissible; elsewhere \(c(w)=c_0(w)\). Thus \(m(w,c(w))<\epsilon(d,t)\), \(b(w)>0\), and \(b(d,0,t)=t\), \(b(d,s,1)=1\).

Define
\[
Q(d,s)(t)=
\begin{cases}
F(d,s),&t=0,\\
R(d,s,t)(b(d,s,t)),&t>0.
\end{cases}
\]
At positive path time the value lies in \(T\). At \(s=0\), it equals \(f(d)(t)\), and at \(t=1\), it equals \(f(d)(1)\). For continuity at \(t=0\), the defining inequality gives
\[
d_X\bigl(Q(d,s)(t),g(d,v(s,t),a(s,t))\bigr)<\epsilon(d,t).
\]
Near a point with \(s>0\), one has \(v(s,t)\to s\) and \(a(s,t)\to1\), and continuity of \(g\) gives convergence to \(F(d,s)\). Near a point with \(s=0\), compactness of the last parameter interval and the identities \(g(d,0,a)=F(d,0)\) give uniform convergence in \(a\) as \((d,v)\) approaches that point. The same conclusion follows. Thus the adjoint of \(Q\) is continuous everywhere, and compact-open adjunction gives a continuous exact lift
\[
Q:D\times I\to E,
\qquad qQ=F,
\qquad Q(d,0)=f(d),
\qquad Q(d,s)(1)=f(d)(1).
\]
This is a proved conversion of the available approximate lift. It does not construct the stratified system to which that imported theorem applies.

### 6. A local extension calculation for the tameness induction

This section records an explicit calculation whose inputs are conclusions available at a smaller number of strata, together with the original two-stratum hypotheses. Its blending formula is used in the completed simultaneous induction in Section 8.

Write \(X=A\sqcup B\sqcup T\), where \(A\) is the first original stratum, \(T\) is the last original stratum, and \(B\) is the union of the intervening original strata. Thus \(A\) and \(A\cup B\) are closed. The smaller-space inputs used in this calculation are an original-stratum-preserving forward deformation
\[
G:U\times I\to A\cup B
\]
of a neighborhood \(U\) of \(A\) into \(A\), and the complete theorem for \(B\subset B\cup T=X\setminus A\). The latter supplies a forward deformation
\[
D:N\times I\to B\cup T
\]
of an open neighborhood \(N\) of \(B\) into \(B\), and an already constructed stratified system
\[
q_B:\operatorname{holink}(B\cup T,B)\to B.
\]

Choose a bounded compatible metric on \(X\). The continuous function
\[
M(x)=\sup_{s\in I}d(D(x,s),x)
\]
vanishes on \(B\). Replace \(N\) by the open neighborhood \(\{x\in N:M(x)<d(x,A)\}\) of \(B\). Define \(r(x)=D(x,1)\), and restrict further to \(r^{-1}(U\cap B)\). Adjoin \(A\) to this domain, calling the resulting metric subspace \(Z\). On \(Z\), put \(r(a)=a\), and define
\[
f(x)(t)=D(x,1-t)\quad(x\notin A),
\qquad f(a)(t)=a.
\]
The bound \(M(x)<d(x,A)\) proves continuity of \(r\) and of \(f:Z\to X^I\) at \(A\): both all path values and the endpoint \(r(x)\) approach \(a\) whenever \(x\to a\). Let
\[
C=Z\cap(A\cup B),
\qquad h(x,s)=G(r(x),s).
\]
Then \(C\) is closed in \(Z\), \(f\) is constant on every parameter point of \(C\), and \(f(x)(0)=h(x,0)\).

For \(x\in Z\setminus C\), the path \(f(x)\) belongs to \(\operatorname{holink}(B\cup T,B)\). The base homotopy \(s\mapsto G(r(x),s)\) remains in the original stratum of \(r(x)\) for \(s<1\). To obtain a continuous partial lift on the entire half-open interval, use the parameter \(v\in[0,\infty)\), with \(s=v/(1+v)\). On each successive interval \([k,k+1]\), Section 5 applies to
\[
(x,u)\longmapsto G\!\left(r(x),\frac{k+u}{1+k+u}\right),
\qquad u\in I,
\]
starting with the endpoint of the preceding lift. The initial interval starts with \(f\). Consecutive lifts agree on their shared endpoints. The closed intervals are locally finite in \([0,\infty)\), so the pasting lemma gives a continuous lift there. Reparameterization gives
\[
P:(Z\setminus C)\times[0,1)\to X^I,
\qquad P(x,0)=f(x),
\qquad P(x,s)(0)=h(x,s),
\]
whose positive path values all lie in \(T\).

The supplied metric path-completion input now applies with the distinguished closed parameter subset \(C\). Denote its output by \(\widehat H\). Define
\[
K(x,s)=\widehat H(x,\sqrt{s})(1-\sqrt{s}).
\]
This is continuous, begins at \(x\), ends at \(G(r(x),1)\in A\), and fixes \(A\). On \(C\), the specified branch of the path-completion input gives the exact equality
\[
K(x,s)=G(x,s).
\]
Off \(C\), every value for \(s<1\) is a positive path value of \(\widehat H\), hence lies in \(T\). Thus \(K\) extends the lower-space deformation to a subspace containing \(A\) and a neighborhood of the portion of \(B\) near \(A\), with the original strata preserved before the last time.

The remaining direct-to-\(A\) portion of \(T\) can be included by an explicit blending calculation. Let
\[
G_0:U_0\times I\to A\cup T
\]
be the supplied pairwise forward deformation. Choose an ambient open set \(O\subset X\) with \(O\cap(A\cup T)=U_0\). Because \(K\) fixes \(A\), the set of \(x\in Z\) with \(K(x,I)\subset O\) is an open neighborhood of \(A\) in \(Z\); restrict \(Z\) to it. Its complement of \(A\) remains open in \(X\setminus A\). There is an ambient open neighborhood \(W\) of \(A\) such that
\[
W\cap(A\cup B)\subset Z,
\qquad W\cap T\subset U_0.
\]
To see this directly, \(Z\cap(A\cup B)\) is an open neighborhood of \(A\) in \(A\cup B\), so an ambient open set \(W_1\) has that intersection. Taking \(W=W_1\cap O\) gives both displayed inclusions.

On the metric space \(W\setminus A\), choose a continuous \(\beta:W\setminus A\to I\) that is identically \(1\) on a neighborhood of \(W\cap B\), and whose support is contained in \(Z\setminus A\). Metric normality and two nested open neighborhoods of the closed subset \(W\cap B\) give this function. At \(\beta=0\), expressions involving \(K(x,0)\) are interpreted as \(x\), including outside its domain. For \(x\notin A\), set
\[
L(x,s)=
\begin{cases}
K(x,s),&\beta(x)=1,\\
G_0\!\left(K(x,s\beta(x)),\dfrac{s(1-\beta(x))}{1-s\beta(x)}\right),&\beta(x)<1.
\end{cases}
\]
Set \(L(a,s)=a\). The second case occurs only on \(T\), because \(\beta=1\) near \(B\). Its inner value lies in \(U_0\): for \(\beta<1\), the time \(s\beta<1\), so the value is in \(T\), and the restricted \(K\)-track is in \(O\). At \(\beta=0\), this case is \(G_0(x,s)\).

The only nonordinary pasting corner is \(s\to1\), \(\beta\to1\). There, the inner value tends to \(K(x,1)\in A\), and the fact that \(G_0\) fixes \(A\), uniformly over its compact time interval, proves continuity. Near \(B\), the formula is simply \(K\). Near \(A\), both \(K\) and \(G_0\) fix \(A\) uniformly in time, so their composite is continuous even though \(\beta\) need not extend continuously to \(A\). Support containment proves continuity at the boundary of the domain of \(K\). At \(s=0\), the value is \(x\). At \(s=1\), either \(K\) has reached \(A\) or \(G_0\) has reached \(A\). For \(s<1\), both deformation times in the second case are less than \(1\), so the original stratum \(T\) is preserved. The first case preserves all original strata by construction of \(K\).

Consequently, the smaller-space inputs explicitly displayed in this section yield forward tameness of the first stratum in the ambient space. Sections 8–10 construct the auxiliary transport maps and the singleton-base fibration that close this simultaneous induction, so the smaller-space systems used here are supplied at every required stage.

### 7. A composition of the two supplied deformation data

This calculation will be used to pass from the first stratum to an initial union. Its objects are actual deformation data, supplied at the indicated induction stages below.

Let \(J\subset Y\subset X\) be closed unions of original strata with \(J\ne\varnothing\), write \(B=Y\setminus J\), and take an original-stratum-preserving forward deformation of a neighborhood of \(J\) in \(X\), together with one of a neighborhood of \(B\) in \(X\setminus J\). Write the latter as
\[
D:U_B\times I\to X\setminus J.
\]
Cut off the former deformation in its spatial variable, using nested neighborhoods of \(J\), to obtain a global continuous map
\[
G:X\times I\to X
\]
which begins at the identity, fixes \(J\), preserves every original stratum at times less than \(1\), and satisfies \(G(N_1,1)\subset J\) on some open neighborhood \(N_1\) of \(J\). Concretely, for the original deformation \(G_J:W_J\times I\to X\), take a continuous \(\chi:X\to I\) equal to \(1\) on an open neighborhood \(N_1\) of \(J\) and with support contained in \(W_J\), and put \(G(x,s)=G_J(x,s\chi(x))\) on \(W_J\), and \(G(x,s)=x\) elsewhere. Support containment and the identity at time zero prove continuity at the boundary.

Choose open neighborhoods \(N_0,N_{00}\) of \(J\) with
\[
\overline{N_{00}}\subset N_0,
\qquad \overline{N_0}\subset N_1.
\]
Restrict \(U_B\), still retaining a neighborhood of \(B\) in \(X\setminus J\), so that
\[
\sup_{s\in I}d(D(x,s),x)<d(x,J)
\]
and so that
\[
x\in U_B\cap\overline{N_0}\quad\Longrightarrow\quad D(x,I)\subset N_1.
\]
For the second restriction, intersect the original domain with the open set
\[
(X\setminus\overline{N_0})\ \cup\ \{x:D(x,I)\subset N_1\}.
\]
It contains every point of \(B\), since \(D\) fixes \(B\) and \(\overline{N_0}\subset N_1\). The first restriction is also open and contains \(B\).

On \(X\setminus J\), choose a continuous \(\theta\) with support in \(U_B\), equal to \(1\) on an open neighborhood \(O_1\) of \(B\). Choose a second continuous function \(\rho_B\) equal to \(1\) on a neighborhood of \(B\), with support in \(O_1\). The neighborhoods can be nested so that support containment holds literally in the metric space \(X\setminus J\). Define
\[
K(x,s)=
\begin{cases}
D(x,s\theta(x)),&x\in U_B,\\
x,&x\notin U_B,
\end{cases}
\qquad x\in X\setminus J,
\]
and put \(K(j,s)=j\). On \(X\setminus J\), support containment proves continuity. At \(J\), the displacement bound proves continuity uniformly in \(s\). Thus \(K\) is a global continuous homotopy. Choose \(\rho_J:X\to I\) equal to \(1\) on \(N_{00}\), with support in \(N_0\). For \(x\notin J\), put
\[
u(x)=\rho_J(x)(1-\rho_B(x)).
\]
The function \(u\) need not have a limit at \(J\); no such limit will be used. On the open neighborhood
\[
V=N_{00}\cup O_1
\]
of \(Y\), define
\[
H_Y(x,s)=G(K(x,s),s\,u(x))\quad(x\notin J),
\qquad H_Y(j,s)=j.
\]
This is continuous away from \(J\). At \(J\), the continuity of \(K\), the fact that \(G\) fixes \(J\), and compactness of the time interval give continuity independent of the value of \(u\).

The homotopy begins at the identity. It fixes \(B\), since \(K\) fixes \(B\) and \(\rho_B=1\) there, and it fixes \(J\) by definition. For \(s<1\), both deformation times used in the formula are less than \(1\), so every original stratum is preserved.

It remains to check the endpoint. If \(\theta(x)=1\), then \(K(x,1)=D(x,1)\in B\). For \(u(x)<1\), applying \(G\) retains that original stratum, hence lands in \(Y\). For \(u(x)=1\), the point \(x\) lies in \(N_0\), and the controlled-track restriction gives \(D(x,1)\in N_1\); hence the endpoint is in \(J\). If \(\theta(x)<1\), then \(x\in V\) forces \(x\in N_{00}\), because \(\theta=1\) on \(O_1\). Support containment of \(\rho_B\) gives \(\rho_B(x)=0\), so \(u(x)=1\). When \(x\in U_B\), the controlled-track restriction gives \(K(x,1)\in N_1\); when \(x\notin U_B\), one has \(K(x,1)=x\in N_{00}\subset N_1\). Again the endpoint lies in \(J\). This checks every case and proves that the displayed formula is a forward deformation into \(Y\), fixing \(Y\).

### 8. The auxiliary transport object that closes the induction

The following additional construction is included in the induction, and is proved below rather than assumed. For the first original stratum \(A\), it consists of an open neighborhood \(U\) of \(A\), a retraction \(r:U\to A\), and a continuous map
\[
\mathcal T:\mathcal M_r\to X^I,
\qquad
\mathcal M_r=\{(x,\gamma)\in U\times A^I:\gamma(0)=r(x)\},
\]
with the exact properties
\[
\mathcal T(x,\gamma)(0)=\gamma(1),
\qquad
\mathcal T(x,\gamma)(1)=x,
\]
\[
x\in S_j\subset X\setminus A, t>0
\quad\Longrightarrow\quad
\mathcal T(x,\gamma)(t)\in S_j,
\]
and
\[
x\in A
\quad\Longrightarrow\quad
\mathcal T(x,\gamma)(t)=\gamma(1-t).
\]
All objects carry their ordinary subspace or compact-open topologies; \(\mathcal M_r\) is metric. No compact-generation alteration is involved.

Let \(c_a\) denote the constant path at \(a\). The continuous family
\[
\lambda_x=\mathcal T(x,c_{r(x)})
\]
then gives a forward deformation \(x,s\mapsto\lambda_x(1-s)\) of \(U\) into \(A\), preserving every original stratum before the last time and fixing \(A\). For any \((x,\gamma)\), writing \(\gamma_s(t)=\gamma(st)\), the map
\[
(x,\gamma,s)\longmapsto\mathcal T(x,\gamma_s)
\]
is an endpoint-preserving lift of \(\gamma\), beginning at \(\lambda_x\), and preserving the original positive-time stratum of \(x\). The continuity of \((\gamma,s)\mapsto\gamma_s\) follows directly from compact-open adjunction.

#### 8.1. Initial cases

For one nonempty stratum, take \(A=X\), \(U=X\), \(r=\mathrm{id}\), and \(\mathcal T(x,\gamma)(t)=\gamma(1-t)\). All the stated properties follow directly.

For two nonempty strata \(A,T\), take the supplied pairwise forward deformation \(G_0\), put \(r(x)=G_0(x,1)\), and \(f(x)(t)=G_0(x,1-t)\). On \(\mathcal M_r\), the closed parameter subset \(C=\{(x,\gamma):x\in A\}\) has constant initial paths \(f(x)\). On its complement, the given Hurewicz fibration \(\operatorname{holink}(A\cup T,A)\to A\) lifts the homotopy \((x,\gamma,s)\mapsto\gamma(s)\), beginning at \(f(x)\). Apply the permitted path-completion statement to this lift restricted to \(s<1\). Its time-one output is the required \(\mathcal T\): the specified branch on \(C\) is \(\gamma(1-t)\), its endpoint is \(x\), and every positive path value off \(C\) lies in \(T\).

#### 8.2. Extension over a neighborhood of the intervening strata

Assume the entire target and this auxiliary construction have been established for all spaces with fewer than \(n\) nonempty original strata, and let \(n\ge3\). Write
\[
X=A\sqcup B\sqcup T
\]
as in Section 6. The space \(A\cup B\) and the open subspace \(B\cup T=X\setminus A\) both have \(n-1\) nonempty strata, with the inherited closed filtrations and the exact same pairwise hypotheses on the retained strata.

On \(A\cup B\), the induction supplies \(U_L,r_L,\mathcal T_L\) from Section 8. On \(B\cup T\), it supplies a forward deformation \(D:N\times I\to B\cup T\) of a neighborhood of \(B\) into \(B\), and the already established stratified system
\[
q_B:\operatorname{holink}(B\cup T,B)\to B.
\]
Shrink \(N\) using the displacement bound from Section 6, so its deformation paths move less than \(d(x,A)\), and restrict to points with \(r_B(x)=D(x,1)\in U_L\cap B\). Adjoin \(A\), writing the resulting metric subspace as \(Z\). The maps
\[
r_B(a)=a,
\qquad f(x)(t)=D(x,1-t)\ (x\notin A),
\qquad f(a)(t)=a
\]
are continuous at \(A\) by that bound, as well as elsewhere. Set
\[
r_E(x)=r_L(r_B(x)),
\qquad
\mathcal M_E=\{(x,\gamma)\in Z\times A^I:\gamma(0)=r_E(x)\}.
\]
The closed parameter subset is
\[
C_E=\{(x,\gamma)\in\mathcal M_E:x\in A\cup B\}.
\]
On it, the initial path \(f(x)\) is constant. Define the starting-point homotopy
\[
h((x,\gamma),s)=\mathcal T_L(r_B(x),\gamma)(1-s).
\]
It is continuous and begins at \(r_B(x)=f(x)(0)\). For \(x\in T\) and \(s<1\), the auxiliary positive-stratum property says that \(h((x,\gamma),s)\) remains in the single original stratum containing \(r_B(x)\). More explicitly, on the metric parameter space \(\mathcal M_E\setminus C_E\), apply Section 5 successively to the homotopies \(F_k(z,u)=h(z,(k+u)/(1+k+u))\), for \(k=0,1,2,\ldots\), starting each interval with the preceding lift endpoint and starting the first with \(f(x)\). Every such base homotopy takes values in \(B\) and preserves its starting original stratum. The locally finite pasting and reparameterization of Section 6 give a partial path lift on
\[
(\mathcal M_E\setminus C_E)\times[0,1).
\]
Every positive path value of this lift lies in \(T\), and its initial path is \(f(x)\).

Apply the permitted path-completion statement on \(\mathcal M_E\), with closed subset \(C_E\), to this partial lift and the displayed \(h\). Let \(\mathcal T_E(x,\gamma)\) be its time-one output. It has starting point \(\gamma(1)\), endpoint \(x\), and positive path values in \(T\) for \(x\in T\). On \(C_E\), the branch prescribed by that input gives the exact equality
\[
\mathcal T_E(x,\gamma)(t)
=h((x,\gamma),1-t)
=\mathcal T_L(x,\gamma)(t),
\]
because \(r_B(x)=x\) there. This includes \(x\in A\), where it is \(\gamma(1-t)\). Consequently \(\mathcal T_E\) already has every auxiliary property on its present domain \(Z\), which need not yet contain an ambient neighborhood of \(A\).

#### 8.3. Extending the neighborhood and the initial path family

Define
\[
\lambda_E(x)=\mathcal T_E(x,c_{r_E(x)}),
\qquad K(x,s)=\lambda_E(x)(1-s).
\]
These are continuous, \(K\) fixes \(A\), ends in \(A\), and preserves every original stratum before the last time. Use the original pairwise deformation \(G_0\) of \(A\) in \(A\cup T\), and apply exactly the blending construction in the last part of Section 6 to this \(K\). The proof there uses only these displayed properties of \(K\). It gives an ambient open neighborhood \(W\) of \(A\), a forward deformation \(L:W\times I\to X\), and a continuous cutoff \(\beta\) on \(W\setminus A\) that equals \(1\) on an open neighborhood \(O\) of \(W\cap B\). On that neighborhood, the formula is exactly \(L=K\).

For completeness, the ambient neighborhood step uses explicit relative-open sets: \(Z\cap(A\cup B)\), after the track restriction in Section 6, is open in \(A\cup B\) and contains \(A\). Choose an ambient open \(W_1\) whose intersection with \(A\cup B\) is that set; intersect \(W_1\) with the ambient open set defining the pairwise neighborhood \(U_0\). This gives the required \(W\). All subsequent cutoff supports are chosen in the metric open space \(W\setminus A\).

Put
\[
r(x)=L(x,1),
\qquad\lambda(x)(t)=L(x,1-t).
\]
On \(O\), one has \(r=r_E\) and \(\lambda=\lambda_E\). The path family \(\lambda\) is continuous on all of \(W\), constant on \(A\), and positive in the original stratum of \(x\notin A\).

#### 8.4. A relative interpolation of two endpoint-preserving lifts

This elementary relative-HLP construction will be used on the overlap in the next subsection. Let \(D\) be a parameter space, let \(a_d(s)\) be a base homotopy in \(A\), let \(x_d\in T\), and suppose two continuous holink lifts
\[
P_0,P_1:D\times I\to\operatorname{holink}(A\cup T,A)
\]
project to \(a_d(s)\), have the same initial path \(\lambda_d\), and have endpoint \(x_d\) for all \(s\).

Apply the supplied relative HLP for the actual Hurewicz fibration \(q_{AT}\) to the NDR parameter pair
\[
(D\times I_u,D\times\{0,1\}),
\]
with initial lift \(\lambda_d\), prescribed boundary lifts \(P_0,P_1\), and base homotopy \(a_d(s)\), independent of \(u\). One explicit NDR structure on \((I,\{0,1\})\) uses the function \(\min\{1,3u,3(1-u)\}\) and the straight homotopy from \(u\) to the continuous piecewise-linear function that is \(0\) on \([0,1/3]\), \(1\) on \([2/3,1]\), and linear between. Taking its product with \(D\) gives the claimed NDR pair. The relative HLP yields
\[
K:D\times I_u\times I_s\to\operatorname{holink}(A\cup T,A)
\]
with the prescribed boundary and initial values. Its endpoints may vary in the interior, so put
\[
b(d,u,s)=K(d,u,s)(1),
\qquad \epsilon(u,s)=u(1-u)s.
\]
For \(\epsilon>0\), define the corrected path
\[
Q(d,u,s)(t)=
\begin{cases}
K(d,u,s)\!\left(\dfrac{t}{1-\epsilon}\right),
&0\le t\le1-\epsilon,\\
b\!\left(d,u,s\left[1-\dfrac{t-(1-\epsilon)}{\epsilon}\right]\right),
&1-\epsilon\le t\le1.
\end{cases}
\]
For \(\epsilon=0\), put \(Q(d,u,s)=K(d,u,s)\). The two formulas match at their common endpoint. The starting point is \(a_d(s)\), all positive path values lie in \(T\), and the endpoint is \(b(d,u,0)=x_d\). On \(u=0,1\), the correction vanishes and the given lifts are unchanged. At \(s=0\), it also vanishes and the initial path is exactly \(\lambda_d\).

Continuity at \(\epsilon=0\) follows in the ordinary uniform path metric. As \(u\) approaches an endpoint, the entire added endpoint trace converges uniformly to \(x_d\), since the boundary lifts have constant endpoint \(x_d\); compactness of the trace parameter gives this uniformly on a neighborhood of a fixed parameter value. As \(s\to0\), the trace is restricted to times tending to zero and again converges to \(x_d\). Its allocated interval has length \(\epsilon\to0\), while the first part reparameterizes by a factor tending to \(1\). Uniform continuity of the limiting path completes the check. Therefore \(Q\) is the required endpoint-preserving interpolation, relative to both lift boundaries and the initial time.

#### 8.5. Gluing the partial lifts and completing at the first stratum

Form the metric space
\[
\mathcal M_r=\{(x,\gamma)\in W\times A^I:\gamma(0)=r(x)\}.
\]
On its portion with \(x\in O\), define
\[
P_E(x,\gamma,s)=\mathcal T_E(x,\gamma_s).
\]
It starts at \(\lambda(x)\), projects to \(\gamma(s)\), ends at \(x\), and preserves the original positive-time stratum of \(x\).

On the portion with \(x\in T\), apply the given pairwise Hurewicz fibration \(q_{AT}\) to obtain a lift \(J(x,\gamma,s)\) of \(\gamma(s)\), beginning at \(\lambda(x)\). Make its endpoint fixed by the exact diagonal formula
\[
P_T(x,\gamma,s)(t)=J(x,\gamma,s(1-t))(t).
\]
At path time zero this is \(\gamma(s)\); at path time one it is \(\lambda(x)(1)=x\); and at \(s=0\) it is \(\lambda(x)\). Every positive path value lies in \(T\). Joint continuity and compact-open adjunction prove continuity in the ordinary topology.

Choose a continuous \(\rho:W\setminus A\to I\), equal to \(1\) on an open neighborhood of \(W\cap B\), with support contained in \(O\). This uses nested neighborhoods of the closed subset \(W\cap B\) in \(W\setminus A\). On the metric parameter space
\[
D=\{(x,\gamma)\in\mathcal M_r:x\in O\cap T\},
\]
apply Section 8.4 to \(P_E\) and \(P_T\), obtaining \(Q\) with \(Q(-,0,-)=P_E\) and \(Q(-,1,-)=P_T\). Define on \(\mathcal M_r\setminus\{x\in A\}\)
\[
P(x,\gamma,s)=
\begin{cases}
P_E(x,\gamma,s),&\rho(x)=1,\\
Q(x,\gamma,1-\rho(x),s),&0<\rho(x)<1,\\
P_T(x,\gamma,s),&\rho(x)=0.
\end{cases}
\]
Every case is defined: the middle case lies in \(O\cap T\), and the last case lies in \(T\), because \(\rho=1\) near \(B\). Continuity at \(\rho=0,1\) follows from the interpolation boundary values. At the boundary of \(O\), support containment makes the formula locally \(P_T\). Near \(B\), it is locally \(P_E\). Thus \(P\) is continuous, starts at \(\lambda(x)\), has starting point \(\gamma(s)\), endpoint \(x\), and positive path values in the original stratum of \(x\).

Finally apply the supplied path-completion statement on \(\mathcal M_r\) with its closed subset
\[
C=\{(x,\gamma)\in\mathcal M_r:x\in A\},
\]
initial path \(f(x,\gamma)=\lambda(x)\), starting-point homotopy \(h((x,\gamma),s)=\gamma(s)\), and the restriction of \(P\) to \(s<1\). The initial paths are constant on \(C\). Its time-one output, denoted \(\mathcal T(x,\gamma)\), has endpoint \(x\), starting point \(\gamma(1)\), and the exact branch \(\gamma(1-t)\) on \(C\). Off \(C\), the permitted positive-stratum preservation clause applies because all the supplied partial paths have positive values in the single original stratum of \(x\). This establishes every auxiliary property in Section 8 at \(n\) strata.

The application to \(q_B\) in Section 8.2 is legitimate: that system belongs to the \((n-1)\)-stratum space \(X\setminus A\), and is supplied by the full induction hypothesis. The pairwise fibration used in Sections 8.4 and 8.5 is an original hypothesis. No system for the \(n\)-stratum ambient space has been assumed in this construction.

### 9. The ordinary holink fibration over the first stratum

The auxiliary transport object from Section 8 now solves the full ordinary homotopy-link lifting problem, including links whose positive parts move through several original strata. Let
\[
E=\operatorname{holink}(X,A),
\qquad
\mathcal U=\{(\omega,\gamma)\in E\times A^I:\gamma(0)=\omega(0)\}.
\]
Use a locally finite partition of unity as in Section 3 to choose a continuous
\[
\delta:E\to(0,1/2]
\]
such that \(\omega([0,2\delta(\omega)])\subset U\), where \(U\) is the domain of the auxiliary retraction \(r\).

For \((\omega,\gamma)\in\mathcal U\), \(s\in I\), and \(0\le t\le\delta(\omega)\), define an ordinary path \(\eta_{\omega,\gamma,s,t}\) in \(A\) by
\[
\eta_{\omega,\gamma,s,t}(v)=
\begin{cases}
r\bigl(\omega(t(1-2v))\bigr),&0\le v\le1/2,\\
\gamma(s(2v-1)),&1/2\le v\le1.
\end{cases}
\]
At the overlap, both formulas equal \(\omega(0)=\gamma(0)\). Its starting point is \(r(\omega(t))\), and its endpoint is \(\gamma(s)\). The formula also defines it continuously at \(t=0\); its first half is then constant. Joint continuity and compact-open adjunction show continuous dependence of this path on all its parameters.

For \(0<t\le\delta(\omega)\), put
\[
\alpha(\omega,s,t)=
\frac{t}{t+s(\delta(\omega)-t)}.
\]
The denominator is positive, \(0<\alpha\le1\), and \(\alpha=1\) whenever \(s=0\) or \(t=\delta(\omega)\). Define
\[
\mathcal L(\omega,\gamma,s)(t)=
\begin{cases}
\gamma(s),&t=0,\\
\mathcal T\bigl(\omega(t),\eta_{\omega,\gamma,s,t}\bigr)
\bigl(\alpha(\omega,s,t)\bigr),
&0<t\le\delta(\omega),\\
\omega(t),&\delta(\omega)\le t\le1.
\end{cases}
\]
The arguments of \(\mathcal T\) lie in \(\mathcal M_r\) by the displayed starting-point identity. At \(t=\delta(\omega)\), the middle value is its endpoint \(\omega(t)\), so the last two formulas agree. For every \(t>0\), the value lies outside \(A\): in the middle case, \(\omega(t)\) lies in one original stratum outside \(A\), and the auxiliary positive-stratum property applies since \(\alpha>0\). For \(s=0\), the middle case equals \(\omega(t)\), because \(\alpha=1\). Consequently
\[
q\mathcal L(\omega,\gamma,s)=\gamma(s),
\qquad
\mathcal L(\omega,\gamma,0)=\omega.
\]
The endpoint is also fixed, although the Hurewicz conclusion does not require that extra property.

Continuity away from \(t=0\) follows from the displayed formulas and the pasting lemma. At a parameter point with \(t=0\) and \(s=s_0>0\), one has \(\alpha\to0\), while
\[
\bigl(\omega(t),\eta_{\omega,\gamma,s,t}\bigr)
\longrightarrow
\bigl(\omega_0(0),\eta_{\omega_0,\gamma_0,s_0,0}\bigr).
\]
At this limiting point, the auxiliary branch is the reversed \(\eta\)-path, whose value at zero is \(\gamma_0(s_0)\). Continuity of \(\mathcal T\) and evaluation therefore proves continuity. At a point with \(t=0\) and \(s=0\), the entire \(\eta\)-path tends uniformly to the constant path at \(\omega_0(0)\), and \(\omega(t)\to\omega_0(0)\). Hence \(\mathcal T(\omega(t),\eta)\) tends in the uniform path metric to that constant path. Its evaluation is therefore continuous for every possible value of \(\alpha\), including along parameters where \(\alpha\) has no limit. This proves joint continuity everywhere.

Compact-open adjunction gives a continuous universal lift
\[
\mathcal L:\mathcal U\times I\to E.
\]
Section 4 now applies to arbitrary parameter spaces. Therefore ordinary compact-open evaluation
\[
\operatorname{holink}(X,A)\to A
\]
is a Hurewicz fibration. No restriction to links that remain in one positive-time stratum was made in this argument: the pointwise transport formula explicitly handles every ordinary holink path.

### 10. Closing the simultaneous induction

The induction consists of the target theorem for every initial union of strata, together with the auxiliary construction of Section 8. Empty strata are omitted throughout; this changes neither the original nonempty strata nor any of their subsets.

For zero nonempty strata, all spaces and required maps are empty. For one nonempty stratum, every closed union is either empty or the whole space. The empty neighborhood handles the former, the stationary deformation handles the latter, and the holink spaces are empty. Empty evaluation maps satisfy the Hurewicz lifting property, as explained in Section 1. The auxiliary construction was given in Section 8.1. At two strata, Section 8.1 constructs the auxiliary object from the original pair hypotheses; Section 9 gives the same already assumed pairwise fibration through a universal lifting construction, and the closed-union conclusion follows as in the general step below.

Suppose the full claim and the auxiliary construction have been proved for every space with fewer than \(n\) nonempty strata. Section 8 constructs the auxiliary object for the first stratum \(A\) using only the \((n-1)\)-stratum spaces \(A\cup B\) and \(X\setminus A\), plus the original pair hypotheses for \(A,T\). Its constant-path specialization gives forward tameness of \(A\) in \(X\), and Section 9 gives the ordinary Hurewicz fibration over \(A\).

Let \(Y\) be an initial union containing at least two original strata and not equal to \(X\). The subset \(Y\setminus A\) is a closed union of strata in \(X\setminus A\), so the induction hypothesis supplies its original-stratum-preserving forward deformation there. Applying the fully verified composition in Section 7 with \(J=A\) gives a forward deformation of an open neighborhood of \(Y\) in \(X\), fixing \(Y\), ending in \(Y\), and preserving every original stratum before the last time. The cases \(Y=\varnothing\), \(Y=A\), and \(Y=X\) have already been handled. Thus every initial union is now forward tame in the current ambient space.

To verify the fibration over each original stratum \(S_i\subset Y\) when \(Y\) contains at least two strata, use the metric subspace
\[
Z_i=S_i\cup(X\setminus Y).
\]
Its inherited closed filtration has at most \(n-1\) nonempty strata, and \(S_i\) is its first stratum. The ordered pair spaces and all their given deformations and holink fibrations are exactly the corresponding original ones. The induction hypothesis supplies the Hurewicz fibration
\[
\operatorname{holink}(Z_i,S_i)\to S_i.
\]
There is the following exact homeomorphism over \(S_i\):
\[
q^{-1}(S_i)\subset\operatorname{holink}(X,Y)
\longrightarrow
\operatorname{holink}(Z_i,S_i),
\qquad \omega\longmapsto\omega.
\]
Both sides consist of precisely the same functions: their value at zero lies in \(S_i\), and all positive values lie in \(X\setminus Y\). A bounded compatible metric on \(X\) restricts to \(Z_i\); the two uniform path metrics on these functions agree. Their ordinary compact-open topologies therefore agree, which proves the claimed homeomorphism. The restricted map \(q\) is thus a Hurewicz fibration for arbitrary parameter spaces. For \(Y=A\), Section 9 supplies this conclusion directly; for \(Y=X\), all fibres are empty.

Every closed skeleton \(J\) of an initial union \(Y\) is itself an initial union. Its ambient forward tameness has just been established at this same stage. Section 3 therefore supplies strong compatible neighborhood deformation data for
\[
q:\operatorname{holink}(X,Y)\to Y
\]
over that \(J\). In particular the upstairs deformation fixes every element of \(q^{-1}(J)\), and satisfies the exact projection identity throughout. Combining these data with the stratumwise Hurewicz fibrations proves the requested stratified-system statement. This completes the simultaneous induction: the system needed in the next-stage approximate-lifting application has now actually been constructed.

Finally, for an arbitrary closed union \(Y\) of original strata, Section 1 moves its original labels into an initial block, in their original relative order, and proves every pair hypothesis for the resulting closed filtration. Apply the just-established initial-block theorem for that filtration. The deformation preserves precisely the same original subsets \(S_i\). Within \(Y\), the induced order is unchanged, so its closed skeleta are exactly the original induced skeleta, with possible repetitions from omitted strata. Hence the strong system data are for the filtration required in the target. Section 2 gives the linear-extension filtration for the finite-poset space and verifies every incomparable-pair hypothesis. To check all lower unions of the induced poset, let \(K\) be a lower set in the induced label set of \(Y\), and let \(\downarrow_P K\) be its lower closure in the original poset. Its associated subset is exactly \(Y\cap\bigcup_{p\in\downarrow_P K}S_p\): a label of \(Y\) below a label of \(K\) belongs to \(K\) by its induced lower-set property. The displayed intersection is closed in \(X\), because \(Y\) is closed and the original lower union is closed. The linear-filtration conclusion already proves ambient tameness for every such closed union, regardless of whether it is a prefix of the chosen linear extension. Section 3 therefore supplies strong compatible \(q\)-NDR data over every induced lower union. The stratumwise fibrations use the unchanged original strata, so this proves the full finite-poset version.

### 11. Input and topology audit

The supplied path-completion statement is used in Sections 4, 6, 8.1, 8.2, and 8.5; its distinguished parameter subsets are stated explicitly, are closed, and have constant initial paths. Section 4 and the first extension calculation in Section 6 are auxiliary observations. The main simultaneous induction uses the path-completion applications in Sections 8.1, 8.2, and 8.5, and the blending formula from the last part of Section 6. In Section 8.2, each required approximate lift is taken only for the already completed stratified system in the smaller space \(X\setminus A\). Its base homotopy remains in one original stratum before the terminal time; the successive finite intervals avoid that terminal time. Section 5 supplies an explicit exact conversion, rather than silently treating approximate lifting as ordinary lifting.

The relative HLP in Section 8.4 is applied to an original two-stratum Hurewicz fibration, with the displayed NDR parameter pair and the displayed compatible initial and boundary maps. Its endpoint correction is written explicitly. Every other Hurewicz assertion is either an original hypothesis, an induction hypothesis in a strictly smaller number of strata, or the universal lifting function proved in Section 9.

No quotient construction, ex-space pushout, or change from ordinary compact-open topology to a compactly generated topology occurs. The permitted May–Sigurdsson statement is not needed. Thus its category restriction introduces no unverified comparison in this proof. All parameter spaces used in the approximate-lifting and path-completion applications are metric subspaces of finite products of metric spaces and ordinary compact-open path spaces. Every path-valued construction is justified by joint continuity and compact-open adjunction, and every universal fibration lift is then pulled back to arbitrary parameter spaces by Section 4.

No full-frontier incidence, local connectedness, local path connectedness, or division of an original stratum into components is used. Section 1 and Section 2 supply the exact maps and topology arguments for the only changes of indexing.

## Final status before freezing

The simultaneous induction in Sections 8–10 closes the earlier fibration issue. The authored derivation proves the complete stated target, including the ordinary holink topology, arbitrary-parameter Hurewicz lifting, strong compatible neighborhood data, arbitrary closed unions of whole original strata, and the finite-poset version. This is an independent statement-only derivation by the attributed model instance. It has not yet been compared with another proof, another agent's work, a reviewer report, or a formal verification system.
