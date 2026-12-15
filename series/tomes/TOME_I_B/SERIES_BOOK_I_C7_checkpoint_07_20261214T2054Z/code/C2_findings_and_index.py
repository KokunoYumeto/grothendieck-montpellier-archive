"""Write the guide to the exact integrated contributions and the index of results."""
from pathlib import Path
import json,re
B=Path(__file__).resolve().parents[1]
data=r'''thm-der-a|Sharp one-dimensional bounds|Under \((\mathrm H_h)\), the maximum of the affine and floor-sum exponents divides every coefficient of every invariant derivative. The affine constant and the power-order exponents are sharp under the stated unit and proper-ideal hypotheses.
thm-der-b|The height-two comparison|The all-function bound agrees with Katz's trace-conditioned exponent away from multiples of \(p^2-1\), and the possible one-unit loss at those orders is necessary.
ex-der-two|The first binary values|At \(p=h=2\), the first nine derivative bounds locate the exceptional orders and exhibit exact witnesses at orders three and four.
lem-der-log|Logarithmic flow over the coefficient algebra|The normalized logarithm conjugates the invariant derivative to ordinary differentiation; formal translation turns constant-term bounds into identities over the full coefficient algebra.
lem-der-katz|Katz's translation identity|The translation operators are the coefficients of the exponential of the logarithm times the invariant derivative. This result is cited to Katz, Corollary 1.8, p.~669.
lem-der-coeff|From the origin to every coefficient|A constant-term estimate valid after every allowed base extension gives the same coefficientwise estimate by applying it over \(R[[t]]\).
lem-der-intlog|The logarithm denominator recursion|The multiplication-by-\(p\) identity makes the logarithm integral below degree \(q\) and makes its degree-\(q\) coefficient integral after multiplication by \(p\).
prop-der-affine|The sharp affine loss|Katz's integral translation identity gives the derivative recurrence with slope \(c_h\) and loss \(h-1\).
lem-der-rescale|Integral contraction|Adjoining \(\pi^{q-1}=p\) and contracting the group makes its logarithm and exponential integral; the grading then descends the coefficient divisibilities to \(R\).
prop-der-floor|The floor-sum exponent|Composing the prime-power operator bounds across the base-\(p\) digits gives \(E_h(n)\). A second proof uses a complete ring of series with controlled denominators.
prop-der-power-residues|Normalized leading residues|An explicit factorial unit and a power of the leading multiplication coefficient give the derivative residue at every power order, with the exact sign and unit hypothesis.
prop-der-distribution-cycle|The distribution-algebra cycle|The normalized distribution powers pass through the height cycle with a unit top coefficient, giving another proof of the power-order exact valuations.
rem-der-endpoints|Height one and infinite height|The lower bound is empty at height one; integral logarithms at infinite height give the factorial exponent and explain why no height-independent affine constant survives.
rem-der-normalization|Changes of normalization|Rescaling the invariant direction and the function changes the exponent by the precise linear normalization term.
rem-der-divided-powers|The integral lattice and divided powers|The distribution algebra has the usual divided-power associated graded algebra, while the ordinary power-series lattice need not carry divided powers and invariant divided derivatives need not be integral.
prop-der-teich|A coordinate from finite character averaging|A faithful Teichm\"uller action can be linearized integrally; the surviving multiplication terms have degree congruent to one modulo \(q-1\), so \((\mathrm H_h)\) holds.
prop-der-ramified|The ramified height obstruction|There are groups of special-fibre height \(h\) for which the order-\(p\) derivative has valuation \(1/e\). Two integral constructions and the power-order valuation show why special-fibre height cannot replace \((\mathrm H_h)\).
thm-der-c|The Honda Cartier dual|The integral dual of the Honda group has explicit directional slopes and one total affine loss for all mixed derivatives, with sharp power-order values and a common witness.
thm-der-cyclic|Every cyclic display type|For full Witt-unit arrows, the display and its actual Cartier dual have explicit sharp coefficientwise directional bounds, a common terminal witness and the single mixed codimension loss.
thm-der-total|The total-slope inequality|The combined slope is at most the height times the height-two slope; equality occurs exactly for an even alternating cyclic type, by diagonalizing the symmetric circulant matrix.
prop-der-cyclic-group|The integral cyclic group and its logarithm|The full display quotient gives the integral coordinates, the logarithm with every Witt component retained, and the complementary display for actual Cartier duality.
lem-der-cyclic-contraction|Weighted logarithmic contraction|The contracted logarithm is integral, and its leading reduction follows the selected successor paths. Inversion gives the coefficient bounds and exact pure-power coefficients.
prop-der-cyclic-propagation|Propagation across selected gaps|Integral translation through the selected gaps gives both the floor bounds and the full-cycle operator identity, with an error commuting with the invariant derivatives.
ex-der-cyclic-six|A nonalternating six-cycle|The six-cycle calculation separates the sharp directional exponents from the total-slope bound and its alternating equality case.
lem-der-honda-dp|The Honda mixed affine estimate|A factorial and divided-power calculation proves the one-loss mixed estimate directly for the Honda dual, including integral operator and arbitrary-base-change conclusions.
lem-der-terminal-loss|The terminal rectangle|The weighted digit loss on the terminal rectangle is bounded by the codimension, with equality at the simultaneous terminal exponents.
lem-der-mixed-transfer|Mixed transfer at one selected gap|One operator transfer preserves the slope contribution while controlling the integral error, making a terminating reduction of arbitrary mixed multi-indices possible.
prop-der-mixed-codimension|One loss for all directions|The terminal-rectangle lemma and gap transfers prove the single affine loss \(h-m\). The residue argument supplies a distinct proof of the same simultaneous bound.
ex-der-mixed-terminal|A sharp mixed witness|The terminal monomial reaches the single codimension loss, showing that summing separate one-direction estimates can lose information.
cor-der-dual-cross|Exact off-diagonal derivatives|For the height-three Honda dual, the two cross-coordinate derivatives have exact valuations along their respective prime-power progressions, including at the prime two.
prop-der-dual-restricted|The restricted operation on the strict-module dual|The Lie algebra of the Cartier dual has one nilpotent restricted-power chain; in height greater than two an integral direction has an order-\(p\) derivative that is a unit.
cor-der-pullback|Integral maps and products|Integral homomorphisms pull the one-dimensional bounds to invariant directions, and product factors contribute additive exponents.
igusa:flat-picard|Flat torsion Picard schemes|Every marked smooth proper Artinian deformation of the classical Igusa surface has flat \(\Pic^\tau\), finite locally free of rank eight over the dual of its distinguished fixed elliptic subgroup.
igusa:hulls|Explicit unpointed hulls|The ordinary and supersingular cases have the stated quadratic and quartic miniversal equations, and smooth projective families over the complete bases induce the hulls.
igusa:infinitesimal-obstruction|An infinitesimal Albanese obstruction|An explicit ordinary deformation over the dual numbers has flat \(\Pic^\tau\), yet neither the specified reduced Picard inclusion from any abelian source nor the Albanese fibration lifts.
igusa:trait-obstruction|Failure to assemble reduced Picard varieties|A smooth projective family over \(W(k)\) has flat torsion Picard scheme but incompatible reduced neutral Picard varieties, detected by restriction degrees four and two.
igusa:cover|Lifting the affine involution|The marked étale double cover lifts uniquely; after choosing an origin its involution splits into a translation and a linear involution satisfying the affine relation.
igusa:canonical-multiples|Canonical multiples of the cover|A sufficiently large power of two kills the Artinian lifting kernel of an abelian scheme, making multiples of lifted points canonical and functorial for the chosen bases.
igusa:fixed-elliptic|The distinguished fixed elliptic subgroup|The affine relation forces a unique ordinary elliptic subgroup fixed by the involution. Splitting two-divisible groups and an alternative deformation argument establish the same conclusion.
igusa:dual-fixed|The entire dual fixed group|Over an arbitrary base, the fixed subgroup of the dual is an extension of the elliptic dual by the full two-torsion group, including its nonreduced structure.
igusa:picard-descent|Picard descent over an arbitrary base|Invariant line bundles descend through the affine quotient with kernel \(\mu_2\); the resulting fppf torsor is not assumed to split.
igusa:graph|Classification by a graph of two-torsion|The linear covering data are described by the quotient of a product of elliptic curves by the graph of a two-torsion map.
igusa:two-torsion|The formal two-torsion equations|Integral Weierstrass coordinates give the quadratic ordinary equation and the quartic supersingular equation with their stated signs.
igusa:affine-hull|The affine parameter and the unpointed problem|The translation parameter gives the stated complete local hull. A Kummer calculation and a norm calculation preserve the distinction between pointed representation and unpointed miniversality.
igusa:effectivity|Projective families over the full base|Explicit finite quotients produce smooth projective families on the complete parameter spectra, proving effectivity of the displayed hulls.
igusa:off-diagonal|An off-diagonal ordinary deformation|The homomorphism criterion in ordinary Serre--Tate coordinates supplies the explicit covering deformation used by the infinitesimal obstruction.
igusa:finite-group-rigidity|A finite-level failure of rigidity|A nonzero homomorphism from the constant group of order two to \(\mu_2\) over the dual numbers becomes zero on the special fibre.
igusa:flat-torsor|A flat torsor with a smaller tangent image|An explicit finite flat Kummer torsor has no section and a proper tangent-image hyperplane, yet does not factor through the corresponding proper closed subscheme.
igusa:elliptic-tangent|An ordinary torsion component without a section|An ordinary elliptic deformation gives a nonsplit two-torsion component and the associated tangent calculation.
thm:degree-two-minimum|The minimum degree is two|For the specified rank-eight Heisenberg action, twenty-one quadrics give the required free complete intersection and smooth projective quotient; linear equations cannot.'''
findings=[]
for line in data.splitlines():
    label,title,description=line.split('|',2);findings.append({'label':label,'title':title,'description_latex':description})
assert len(findings)==50
chapters=[B/'chapters/C2/01_formal_derivatives.tex',B/'chapters/C2/02_cyclic_displays.tex',B/'chapters/integration82/03_picard_igusa.tex',B/'chapters/C2/04_degree_two.tex']
alltext='\n'.join(p.read_text() for p in chapters if p.exists())
existing=set(re.findall(r'\\label\{([^}]+)\}',alltext))
envs={}
for p in chapters:
    if not p.exists():continue
    t=p.read_text()
    for m in re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|example|remark)\}(.*?)\\end\{\1\}',t,re.S):
        for lab in re.findall(r'\\label\{([^}]+)\}',m.group(2)):
            if lab in {r['label'] for r in findings}:envs[lab]=m.group(1).title()
    # Give the immediately following proofs their actual locator.
    matches=list(re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|example|remark)\}(.*?)\\end\{\1\}',t,re.S))
    for j,m in reversed(list(enumerate(matches))):
        labs=[x for x in re.findall(r'\\label\{([^}]+)\}',m.group(2)) if x in envs]
        if not labs:continue
        lab=labs[0]
        if lab+':proof' in existing or lab=='lem-der-katz':continue
        stop=matches[j+1].start() if j+1<len(matches) else len(t)
        segment=t[m.end():stop];pm=re.search(r'\\begin\{proof\}(?:\[[^\n]*?\])?',segment)
        if pm and not ('\\ref{' in pm.group() and ('\\ref{'+lab+'}') not in pm.group()):
            at=m.end()+pm.end();t=t[:at]+'\\label{'+lab+':proof}'+t[at:];existing.add(lab+':proof')
    p.write_text(t)

heading={0:('Invariant derivatives',r'Katz\textquotesingle s translation identity and divisibility question, the factorial estimates of Bannai and Kobayashi, and Lubin--Tate deformation theory are the human starting points \cite{Katz77,Katz81,BK16,LT66}.'),17:('Cyclic displays and Cartier duality',r'Zink\textquotesingle s integral displays and Lau\textquotesingle s duality theorems supply the groups and pairing; the explicit derivative calculations are proved here \cite{Zink,Lau,Lau2009}.'),32:('Picard schemes of classical Igusa surfaces',r'Serre--Tate theory in Katz\textquotesingle s formulation, Cartier duality and finite quotient descent give the structure used in these calculations \cite{picard:Katz,picard:SGA7,picard:Jensen}.'),49:('The quadratic universal family',r'The construction combines the free-quotient method with an explicit stable system of quadratic equations; the exact scope and human antecedents are stated in Chapter~\ref{degree:chapter}.')}
tex=[r'\chapter*{New findings}',r'\addcontentsline{toc}{chapter}{New findings}',r'\markboth{New findings}{New findings}',r'The contributions below are refinements and assembled formulations at their stated scopes, together with the auxiliary calculations their proofs require. Each is proved in the text. The locators lead to its proof or, when the argument is part of the statement, to that argument. They do not assert that the whole subject has been covered. The principal arguments begin on p.~\pageref{thm-der-a:proof} for invariant derivatives, p.~\pageref{igusa:flat-picard:proof} for torsion Picard schemes, and p.~\pageref{thm:degree-two-minimum:proof} for the quadratic construction.']
md=['# New findings and checked formulations','', 'The selected statements are printed with their complete checked arguments. Classification as an assembled formulation is separate from proof status. Tome B as a whole remains incomplete.','']
index=[r'\chapter*{Index of results}',r'\addcontentsline{toc}{chapter}{Index of results}']
for pos,row in enumerate(findings):
    lab=row['label']
    if lab not in existing:continue
    if pos in heading:
        title,intro=heading[pos];tex.extend(['\\section*{'+title+'}',intro]);md.extend(['## '+title,''])
    kind=envs[lab];proof=lab+':proof' if lab+':proof' in existing else lab
    status='known, cited' if lab=='lem-der-katz' else 'proved'
    index.append(r'\par\noindent '+kind+r'~\ref{'+lab+'}: '+row['title']+r'\dotfill\pageref{'+lab+'}'+r'\par')
    if status=='known, cited':continue
    tex.append(r'\par\noindent\textbf{'+kind+r'~\ref{'+lab+'}: '+row['title']+'.} '+row['description_latex']+r' \emph{Proved}; proof on p.~\pageref{'+proof+'}.\n')
    md.extend(['### '+lab+' — '+row['title'],'','Status: '+status+'. '+row['description_latex'],'','Proof locator: `'+proof+'`. Printed page is resolved by the compiled auxiliary file.',''])
(B/'NEW_FINDINGS.tex').write_text('\n\n'.join(tex)+'\n')
(B/'NEW_FINDINGS.md').write_text('\n'.join(md)+'\n')
(B/'RESULTS_INDEX.tex').write_text('\n'.join(index)+'\n')
(B/'records/C2_INTEGRATION/FINDINGS_DATA.json').write_text(json.dumps(findings,indent=2,ensure_ascii=False)+'\n')
print('Guide entries',len([r for r in findings if r['label'] in existing and r['label']!='lem-der-katz']))
