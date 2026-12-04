from pathlib import Path
import csv, hashlib, re, json
ROOT=Path('/workspace/scratch/6f46b60d7c39')
OUT=ROOT/'deliverable/records/surgery'
OUT.mkdir(parents=True,exist_ok=True)
DATE='2026-12-03'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro; surgery run; reasoning setting not exposed'
VOL='hexagon/volumes/VOL_IV_B_COMBINATORIAL/papers/conformal_surgery/VOL_IV_B_COMBINATORIAL_papers_conformal_surgery.tex'
JET='hexagon/volumes/VOL_IV_B_COMBINATORIAL/papers/conformal_surgery/VOL_IV_B_COMBINATORIAL_papers_finite_cap_jets.tex'
CAP='hexagon/ours/E_IVB_CAP/src/paper.tex'
CLAIM='claimed (unrefereed)'
EST='established literature'
def tsv(name,cols,rows):
    with (OUT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split('\t'))
        for row in rows:
            vals=[str(x) for x in row]
            assert all('\t' not in x and '\n' not in x and '\r' not in x for x in vals),(name,row)
            assert len(vals)==len(cols.split('\t')),(name,row)
            w.writerow(vals)
R=[]
def result(id,section,statement,status,paper,identifier,theorem,proof,evidence):
    R.append([id,section,statement,status,paper,identifier,theorem,proof,evidence])
result('SURG-B01','surg:entry','Inverse infinite grafting for stable pointed surfaces with prescribed nonnegative boundary lengths; real analyticity on fixed cusp strata',EST,'Mondello (2011)','doi:10.4171/JEMS/263','Theorem 5.4; Section 5.5','Published pp. 660–664; supplied Triang-submitted.tex lines 3535–3542 and 4067–4307','Read the marked correspondence and the infinitesimal-injectivity proof; existence/properness use earlier established inputs.')
result('SURG-B02','surg:strebel','Weighted Jenkins–Strebel characteristic disks uniquely maximize the weighted logarithmic conformal radius; zero weights give marked points on the critical graph',EST,'Arbarello and Cornalba (2010)','doi:10.4171/RLM/564','Theorem 33; Lemma 35; Theorem 36','Published pp. 150–155; doubling and equality argument','Read the extremal proof and zero-weight formulation; did not independently reprove preceding Lemma 28.')
result('SURG-B03','surg:strebel','Rescaled grafting projective structures converge to the Jenkins–Strebel differential in the large-boundary regime',EST,'Mondello (2011)','doi:10.4171/JEMS/263','Published Theorem 5.12; arXiv Theorem 5.13','Published Section 5.7; supplied source near lines 4540–4635','Read theorem and its limiting argument in the source comparison; credited as an existing differential limit, not a new project result.')
result('SURG-R01','surg:radii','The canonical log-radius map is the analytic gradient diffeomorphism onto the exact downward closed convex support domain; support strictly couples distinct active coordinates',CLAIM,'Finite cap data and the sewing domain','surg_volume, 2026-12-03','Main Theorem A (thm-radius-domain)','Volume lines 762–1290 and 1355–1443','Read entire radius proof; checked energy positivity, properness, support inequalities and equality case. Latest strict-support refinement retained.')
result('SURG-R02','surg:radii','The derivative of the radius map satisfies the positive symmetric energy identity with hyperbolic core and flat-cap terms',CLAIM,'Finite cap data and the sewing domain','surg_volume','Proposition prop-radius-energy','Volume lines 762–1039, especially 968 onward','Reread jump conditions, end constants, integrations by parts and equality case; normalization h is half the metric logarithmic variation.')
result('SURG-R03','surg:radii','The support defect satisfies 0 < H(x)-x·F(x) <= 2g-2+n',CLAIM,'Finite cap data and the sewing domain','surg_volume; hexagon:2612.00008v1','Proposition prop-radius-defect; radius Proposition 4.4','Volume lines 1177–1290','Read area comparison and strictness; no numerical sampling offered as proof of the bound.')
result('SURG-R04','surg:strebel','Every divergent squared-length sequence has its weighted Strebel cap limit, including collapse of all zero-weight cap radii',CLAIM,'Finite cap data and the sewing domain','surg_volume','Main Theorem B (thm-radius-limit)','Volume lines 1291–1443 with uniform bounds in 1040–1290','Read positive- and zero-weight cases; distinguished pointed kernel convergence from boundary Hausdorff convergence and squared lengths from lengths.')
result('SURG-R05','surg:strebel','Sharp three-puncture one-active radius is 4 and two-active product bound is 1',CLAIM,'The radius domain and geodesic-gluing image','hexagon:2612.00008v1; surg_volume','Examples 7.1–7.2','Volume lines 1578–1660','Re-derived slit-plane and half-plane radii from explicit conformal maps; source supplies canonical limiting realization.')
result('SURG-R06','surg:strebel','The equal-weight three-puncture Strebel radius is 4/(3 sqrt(3))',CLAIM,'The radius domain and geodesic-gluing image','hexagon:2612.00008v1; surg_volume','Example 7.3','Volume examples in lines 1578–1691','Read normalized quadratic-differential calculation and limiting comparison; no new priority claimed.')
result('SURG-R07','surg:strebel','An explicit finite boundary-length example obstructs the orange decomposition picture; length 32 suffices in the source normalization',CLAIM,'The radius domain and geodesic-gluing image','hexagon:2612.00008v1; surg_volume','Proposition prop-radius-orange-obstruction; radius Proposition 7.4','Volume lines 1692–1770','Read finite-length estimate and credit to Hua; archival objection is mediated by source, not direct cote-67 collation.')
result('SURG-J01','surg:jets','The capped projective connection satisfies P=S(w)+(1+lambda^2)(w′/w)^2/2',CLAIM,'Canonical caps, tangent tensors and sewing','surg_cap; surg_volume','Local projective cap identity','Volume lines 1771–1855 and 2102–2132','Independently recomputed the Schwarzian chain-rule identity and coefficient expansion; assumes established uniformizing developing map.')
result('SURG-J02','surg:jets','A normalized cap-coordinate jet of order 6κ+1 at one active end determines all lengths; order 2κ+1 suffices when that own length is supplied',CLAIM,'Finite cap data and the sewing domain','surg_volume, 2026-12-03','Main Theorem D (thm-cap-finite-jets)','Volume lines 340–372; finite_cap_jets.tex complete proof','Read finite-jet proof and independently followed divisor bounds and the stable-degree contradiction; latest stronger result replaces old full-germ-only theorem.')
result('SURG-J03','surg:jets','Finite cap data recover the projective connection and all squared lengths by a finite linear reconstruction',CLAIM,'Finite cap data and the sewing domain','surg_volume','Finite-jet reconstruction; sextic and divisor lemmas','finite_cap_jets.tex lines 1–150','Checked projective-connection subtraction, pole bounds, sextic degree and coefficient -m(m+4)/8; symbolic checks cover coefficient identities, not uniformization.')
result('SURG-J04','surg:jets','The first two normalized three-puncture cap coefficients have the stated rational formulas in the three projective double-pole coefficients',CLAIM,'Canonical caps, tangent tensors and sewing','surg_cap; surg_volume','Proposition prop-cap-coefficients','Volume lines 1938–2014','Independently recalculated series coefficients in SymPy; all related checks passed.')
result('SURG-J05','surg:jets','A cap depends on remote boundary lengths even with its own length fixed; the canonical disks cannot all be concentric disks in fixed coordinates',CLAIM,'Canonical caps, tangent tensors and sewing','surg_cap; surg_volume','Example ex-cap-counterexample; Corollary cor-cap-concentric','Volume lines 2015–2054','Verified b=1/2 versus b=5/4 for length triples (2π,2π,2π) and (2π,4π,2π).')
result('SURG-J06','surg:jets','One full cap determines all lengths; forgetting another positive end changes each retained canonical cap as an embedded domain',CLAIM,'Canonical caps, tangent tensors and sewing','surg_cap; surg_volume','Corollary thm-cap-rigidity; corollary on forgetting a positive end','Volume lines 1856–1901; older combined CAP full-cap proof','Read original full-cap proof and the finite-jet strengthening; no confusion between an embedded cap and its scalar radius.')
result('SURG-J07','surg:jets','On a compact torus the canonical caps cannot be translation disks for the flat Bergman metric',CLAIM,'Finite cap data and the sewing domain','surg_volume','Proposition prop-cap-bergman-torus','Volume lines 1902–1937','Read projective-connection pole argument; retained this distinct volume refinement.')
result('SURG-C01','surg:capping','Four-punctured canonical capping has exact gamma-function radius r:(0,infinity)→(0,4) and tensor image 0<|q|<16',CLAIM,'Grothendieck’s capping map for a four-punctured sphere','surg_capping; surg_cap; surg_volume','Main Theorem E (thm-cap-exact)','Volume lines 2055–2446; E_IVB_CAPPING full main proof','Read branch selection adjacent to cusp, continuous gamma phase, endpoints, Jacobian and tensor normalization. General mapping-radius formula credited to Fırat.')
result('SURG-C02','surg:capping','The continuous gamma phase has a strictly positive derivative, giving strict radius monotonicity and the correct small- and large-length endpoints',CLAIM,'Grothendieck’s capping map for a four-punctured sphere','surg_capping; surg_volume','Proposition prop-cap-range','Volume lines 2277–2393','Independently integrated the sine/cosine representation by parts; numerical evaluation only corroborates, not proves, positivity.')
result('SURG-C03','surg:capping','Koebe’s quarter theorem bounds the tangent tensor; use of a dual tensor reverses the size interpretation',EST,'Classical univalent-function theorem; application in surgery manuscript','Koebe quarter theorem; surg_volume','Proposition prop-cap-koebe','Volume lines 2055–2093','Re-derived quarter-theorem application and tangent-frame scaling; tensor/cotangent distinction made explicit.')
result('SURG-C04','surg:capping','No natural monotone radial capping coordinate h(ell)e^{i theta} is holomorphic on the marked four-punctured Teichmüller space',CLAIM,'Grothendieck’s capping map for a four-punctured sphere','surg_capping; surg_volume','Main Theorem F (thm-cap-nonholomorphic)','Volume lines 2447–2520; Wolpert Lemma 4.1; Brock–Margalit Main Theorem','Read Hamiltonian sign and scale and the countability contradiction; classical WP isometry input separately reread.')
result('SURG-G01','surg:graph','The stable-graph geodesic sewing map has exactly the support-inequality image; before finite automorphism quotients it is a diffeomorphism with phase-torus homotopy type',CLAIM,'The radius domain and geodesic-gluing image','hexagon:2612.00008v1; surg_volume','Main Theorem C (thm-radius-graph)','Volume lines 1444–1577','Read incidence operators including loops, strict convexity, relative properness and quotient qualifications; no improper assertion of absolute properness.')
result('SURG-T01','surg:fibers','For each stable graph the full toric map with independent branch lengths is an analytic trivial bundle with fibers R^E',CLAIM,'Toric sewing and isotopy','hexagon:2612.00028v1; surg_volume','Main Theorem G (thm-toric-fibers)','Volume lines 2521–2611, especially prop-toric-difference-slice','Read constrained convex minimization and branch-length difference parameters; coarse finite quotients need orbifold qualifications.')
result('SURG-T02','surg:plumbing','The normalized four-puncture plumbing parameter has cubic coefficient 11/64+1/[64(lambda_1^2+4)(lambda_2^2+4)]',CLAIM,'Toric sewing and isotopy','hexagon:2612.00028v1; surg_volume','Main Theorem H (thm-toric-cubic)','Volume lines 2612–2720, prop-toric-exact-plumbing','Read actual analytic plumbing family before matching formal coefficients; independent symbolic triangular matching verifies the displayed cubic identity.')
result('SURG-T03','surg:plumbing','Two isotopic separating cuts on one fixed four-punctured surface can have different canonical tangent tensors',CLAIM,'Toric sewing and isotopy','hexagon:2612.00028v1; surg_volume','Main Theorem I (thm-toric-isotopy)','Volume lines 2721–2783','Read balanced/unbalanced equal-product construction, analytic continuation to the canonical seam and fixed-surface reduction; did not mistake two different surfaces for the conclusion.')
result('SURG-T04','surg:plumbing','An analytic cutting circle can have a welding map whose cap-coordinate product is nonconstant, hence it is not canonically toric',CLAIM,'Toric sewing and isotopy','surg_volume','Proposition prop-toric-nontoric-cut','Volume lines 2784–2804','Directly checked H(w)=w^{-1} exp((w-w^{-1})/4) and nonconstant wH(w); analytic orientation reversal has derivative -1+(1/2)cos(theta)<0.')
result('SURG-T05','surg:plumbing','The corrected geodesic-cutting/sewing equivalence retains full cap data, equal paired boundary lengths and toric boundary pairings',CLAIM,'Toric sewing and isotopy','surg_volume','Proposition prop-toric-full-cap-equivalence','Volume lines 2805–2815','Read inverse constructions and retained-data conditions; not represented as a tensor-only category equivalence.')
result('SURG-T06','surg:plumbing','The four-point moduli problem retaining one cut class is a punctured disk and is not a finite-type algebraic curve',CLAIM,'Toric sewing and isotopy','surg_volume','Proposition prop-toric-cut-class-moduli','Volume lines 2816–2829','Reread H/<tau→tau+2> description and classification argument distinguishing C* from a punctured disk.')
result('SURG-L01','surg:collars','Geodesic-boundary re-uniformization after an inward cut solves Delta_g u=e^{2u}-1 and outward-normal boundary equation partial_n u=k_out',EST,'Conformal curvature equations; surgery manuscript','Rupflin (2021); surg_volume','Proposition prop-collar-equation','Volume lines 2915–2953; Rupflin Lemma 2.1','Re-derived Gaussian and boundary curvature transformations with the stated outward normal; no global metric-order conclusion inferred.')
result('SURG-L02','surg:collars','Constant-distance inward cuts have positive outward boundary curvature and force u>0; the new corresponding geodesic length is greater than L cosh(d)',CLAIM,'Grothendieck’s collar question','hexagon:2612.00007v1; surg_volume','Proposition prop-collar-positive','Volume lines 2954–2974','Read maximum principle and strict boundary comparison; restricted hypothesis retained.')
result('SURG-L03','surg:collars','For graph displacement a(s), the first response satisfies (Delta-2)h=0 and partial_n h=a-a″',CLAIM,'Grothendieck’s collar question','hexagon:2612.00007v1; surg_volume','Proposition prop-collar-variation','Volume lines 2975–3028','Re-derived curvature linearization and coercive Neumann solvability; Rupflin Lemma 2.9(ii) read for background coercivity.')
result('SURG-L04','surg:collars','On every surface with a geodesic boundary, some positive inward analytic graph cut yields a metric ratio that changes sign relative to 1',CLAIM,'Grothendieck’s collar question','hexagon:2612.00007v1; surg_volume','Main Theorem J (thm-collar-nonorder)','Volume lines 3029–3135','Read exact high-frequency mode, cutoff/energy estimates and passage to nonlinear small displacement; area argument gives the positive point.')
result('SURG-L05','surg:collars','For the fixed pair of pants with all lengths 2π, N=10000 and epsilon=10^{-14}, the prescribed analytic inward cut has u<-2999 epsilon at the stated point',CLAIM,'Grothendieck’s collar question','hexagon:2612.00007v1; surg_volume','Main Theorem K (thm-collar-explicit)','Volume lines 3136–3355','Read global supersolution and all error budgets; independently checked exact mode and rational inequalities. Did not machine-verify every analytic estimate.')
result('SURG-W01','surg:welding','Rectifiable slit welding forces local absolute continuity in both directions on each bank; continuity, a rectifiable graph or one-bank quasisymmetry do not suffice',EST,'Classical boundary correspondence, with explicit surgery counterexamples','Pommerenke (1992), Chapter 6; surg_volume','Proposition prop-toric-slit-biAC','Volume lines 2830–2904','Read boundary-regularity implication; independently checked Cantor-staircase and tip-fold examples. No general existence claim for arbitrary bi-AC maps.')
result('SURG-W02','surg:welding','Rectifiable input curves with arclength identification need not have a rectifiable welded output',EST,'Bishop (1990); Younsi (2018)','doi:10.7146/math.scand.a-12320; arXiv:1703.00974','Bishop Main Theorem; surgery prop-toric-rectifiable-inputs','Bishop pp. 61–71; Younsi Section 1; volume lines 2905–2914','Read Bishop construction and its rectifiability/positive-area budgets through OCR; checked removability contradiction. Polygonal geometry not independently reconstructed.')
result('SURG-F01','surg:field','Short geodesic constraints define the asserted vertex region as a manifold with corners; codimension-one oriented boundary is exactly the sewing locus',CLAIM,'Yu (2026), Hyperbolic string vertices as geometric chains','arXiv:2611.20615','Theorems A and B','Supplied vertices.tex Sections 4–5, lines 154–300','Read proofs, local length-coordinate transversality and boundary orientation. Later homotopy/field-theory conclusions not audited.')
result('SURG-F02','surg:field','The four-point Schwinger–Strebel forgetful map has rank one on path/square types, rank two almost everywhere on other types, and rank two everywhere on maximal six-edge cells',CLAIM,'Sun (2026), Schwinger–Strebel measures for planar four-point correlators','hexagon:2611.00574v1','Rank classification theorem; maximal-cell submersion corollary','main.tex lines 936–1186, 2447–2555 and 2736–2951; square corollary 2090–2119','Read analyticity, contraction and period nondegeneracy proofs; some square-formula algebra and all ten-type enumeration not independently recomputed.')
result('SURG-F03','surg:field','The source flags a bounded gap in the common-solution inference and in a uniform pole-neighborhood WKB argument; this does not refute the entire Fırat result',CLAIM,'Finite cap data and the sewing domain, comparison with Fırat (2023)','surg_volume; arXiv:2302.12843','Literature comparison of the WKB argument','WKB-short.tex lines 535–665; volume discussion of Fırat WKB','Reread the cited local ODE inference and the order of asymptotic limits; criticism already in supplied source, not a new finding of this run.')
result('SURG-F04','surg:field','For the stated finite-type post-singularly finite transcendental surface maps, realization is claimed equivalent to absence of the specified obstruction, with uniqueness up to conformal conjugacy',CLAIM,'Bogdanov, Drach, Prochorov and Rempe (2026)','hexagon:2612.00110v1','Connected Main Theorem; marked theorem','TranscendentalThurston_v9.tex lines 190–300, 542–596, 1099–1174 and 2536–2585','Read definitions, obstruction direction and proof completion; not all intervening extremal/foliation estimates. Context only; no dependency of surgery proofs.')
tsv('RESULTS_CITED.tsv','id\tsection\tstatement\tstatus\tpaper\tidentifier\ttheorem\tproof_locator\tevidence',R)

C=[]
for row in R:
    sid,sec,statement,status,paper,ident,thm,loc,ev=row
    typ='targeted proof check'
    if sid in ['SURG-B03','SURG-F04']:
        typ='carried as background without fault found'
    if sid in ['SURG-J01','SURG-J04','SURG-J05','SURG-T04','SURG-C02','SURG-L03']:
        typ='independent re-proof'
    lim='Independent AI reading, not human or formal certification; inherited checking reports are not counted as current checks.'
    if status==EST: lim='Established cited result; the scope of the present rereading is limited to the locator and evidence stated.'
    if sid=='SURG-F04': lim='Selected proof passages only; unrefereed result remains a claim; intervening analytic estimates not fully read.'
    if sid=='SURG-B03': lim='Theorem and pertinent limiting argument read; not an independent reconstruction of the entire compactification argument.'
    C.append([sid,DATE,WHO,typ,ev,paper+'; '+ident,loc,lim])
for sid,steps in [
 ('SURG-J01','Schwarzian simple-pole and constant coefficients'),
 ('SURG-J03','Sextic zero-order coefficient -m(m+4)/8'),
 ('SURG-J04','First two normalized cap coefficients'),
 ('SURG-T02','Cubic matching equations and canonical coefficient simplification'),
 ('SURG-L04','Exact separated collar ODE and endpoint derivative'),
 ('SURG-L05','Rational cutoff and boundary-error budgets'),
 ('SURG-C01','High-precision radius samples and plotted values; numerical illustration only'),
 ('SURG-T03','Unequal-length equal-product sample; numerical illustration only')]:
    C.append([sid,DATE,WHO,'computation or formal certificate','Passed: '+steps,'deliverable/code/surgery_checks.py','deliverable/records/surgery/COMPUTATION_RESULTS.json; 17 checks passed','Symbolic/rational computation and numerical illustration, not a formal proof certificate or a verification of all source hypotheses.'])
tsv('CHECK_EVENTS.tsv','statement_id\tdate\twho\ttype\toutcome\tsource\tlocator\tlimitations',C)

S=[
 ['surg:entry','67','18–21','Bers letter; source-mediated opening table in surg_volume','Indirect source locator only: cote 67 is absent from both supplied manuscript transcriptions; no archival lines quoted.'],
 ['surg:radii; surg:strebel; surg:jets','67','65–68','Canonical caps, dependence on other boundaries, orange picture; surg_volume and legacy radius/CAP papers','Mathematical papers and proofs read; original French and English leaves unavailable in supplied Book IV selection.'],
 ['surg:capping; surg:graph; surg:fibers; surg:plumbing','67','74–81','Cutting, tangent tensors and sewing; surg_capping, surg_toric, surg_volume','Mathematical papers read; scan references inherited and clearly identified as indirect.'],
 ['surg:welding','67','55–61; 71–73','Boundary regularity and welding; surg_volume','Source-mediated context only; no invented transcription, translation or misreading flag.'],
 ['surg:collars','67','See source opening table; no direct scan claim','Collar question; surg_collar and surg_volume','All source proof sections read; no unsupported exact original-manuscript locator supplied.'],
 ['surg:field','not applicable','not applicable','Contemporary primary preprints and published geometric analysis','Selected proof scopes logged in SOURCE_READS and FIELD_SCREEN.']]
tsv('SOURCES.tsv','section\tcote\tscans\tworks\treading_scope',S)
tsv('HIS_PASSAGES.tsv','id\tcote\tpage_file\tfirst_line\tlast_line\twhy',[])
tsv('READING_FLAGS.tsv','cote\tpage_file\tline\ttranscription\tlikely_reading\twhy\tconfidence',[])

F=[]
def field(id,section,res,src,date,standing,check,locator,role): F.append([id,section,res,src,date,standing,check,locator,role])
field('SURG-FIELD-YU','surg:field','Manifold-with-corners vertex region and exact oriented sewing boundary','https://arxiv.org/abs/2611.20615','2026-11-16',CLAIM,'Theorems A/B proofs read; no external certification','Sections 4–5; source lines 154–300','Direct current context for canonical cap and hyperbolic sewing constructions')
field('SURG-FIELD-SUN','surg:field','Rank classification and measure singularity for four-point Schwinger–Strebel cells','https://hexagonmath.org/2611.00574v1','2026-11-18',CLAIM,'Targeted proof reading; no computation replay','Rank theorem; period block nondegeneracy and maximal-cell submersion','Explains why positive edge measures can project to singular conformal measures')
field('SURG-FIELD-THURSTON','surg:field','Obstruction criterion for finite-type post-singularly finite transcendental surface maps','https://hexagonmath.org/2612.00110v1','2026-12-01',CLAIM,'Definitions, obstruction direction and completion read; intermediate estimates not fully audited','Connected Main Theorem; marked theorem','Bounded neighbouring realization problem, not an input to surgery theorems')
field('SURG-FIELD-RADIUS','surg:radii; surg:strebel; surg:graph','Exact radius domain, Strebel boundary and graph image','https://hexagonmath.org/2612.00008v1','2026-12-01',CLAIM,'Full source proof read; selected independent calculations','Theorems A–C; latest volume strengthens support and finite data','Core project research; deduplicated against latest volume')
tsv('FIELD.tsv','id\tsection\tresult\tsource\tdate\tstanding\tcheck\tlocator\trole',F)

FS=[
 ['2611.00574v1','Schwinger–Strebel measures for planar four-point correlators','Include a bounded current-context discussion','Main statements; analyticity/rank proof lines 936–1186; star/path 2447–2555; period determinant and maximal submersion 2736–2951; square corollary 2090–2119','Direct link between ribbon lengths, conformal moduli and singular pushforward measures. No assertion that ten-cell enumeration or all explicit density formulas were independently checked.'],
 ['2611.00678v1','Algorithms for computing iso-Delaunay domains','Exclude from surgery chapter; pass to whole-book field screen','Introduction and main theorem; computational proof lines 872–935 and verification discussion 948–962','A 21-dimensional L-type domain and 1472 inequivalent found examples concern reduction theory. Not an ingredient of conformal surgery; examples are found, not an exhaustive classification. No data/code replay.'],
 ['2611.01144v1','Strong solidity of the regular hyperbolic circle packing {7,3}','Exclude from surgery chapter; deduplicate p=7 result with expanded companion','Main theorem; exact p=7 identity lines 200–239; nine-site closure, zones, final proof lines 348–427; preceding geometric lemmas only partially read','Relevant to the wider geometric landscape but peripheral here. Primary source links Lean registry; immutable registry claim record could not be retrieved, and Lean was not replayed. p=6 remains open.'],
 ['2611.01143v1','Strong solidity of {7,3} and structural results for the Euclidean case {6,3}','Exclude from surgery chapter; retain expanded-only results in field screen','Intro and theorem statements; Part II No-Hole and Triangle-Count proofs lines 500–567; complete near-lattice proof and three supporting lemmas lines 600–764; p=7 duplicates focused paper','Distinct Part II gives 5/26-side near-lattice rigidity (1/5 for triangular owners), hole/count restrictions and a private-kill obstruction. The 30-circle finite check was not replayed; unrestricted p=6 is open.'],
 ['2611.01157v1','Linear programming certificates for dimension bounds of hyperbolic Coxeter polytopes','Exclude from surgery chapter; pass conditional scope to whole-book field screen','Main statements lines 80–144; LP normalization and dual threshold 324–374; verification scope 2348–2415','Bounds 57 finite-volume, 17 compact, 15 compact arithmetic use geometric/configuration inputs from companions. Selected conditional Lean certificates do not certify every geometric premise. No LP matrices rerun.'],
 ['2612.00008v1','The radius domain and geodesic-gluing image in Grothendieck’s conformal surgery','Include core theorem; use latest volume corrections and extensions','Full radius manuscript proof and corresponding volume proof sections','Direct central result. Legacy v2 is a consolidation notice; latest volume adds strict support coupling and credits Mondello’s differential large-length limit correctly.'],
 ['2612.00110v1','The transcendental Thurston Theorem','Include one bounded neighbouring-result discussion','Definitions/main statements 190–300 and 542–596; obstruction argument 1099–1174; proof completion 2536–2585','Potentially important realization theorem, but not a dependency of cap/radius results. Intermediate extremal/foliation estimates not fully audited; retain claimed-unrefereed status.'],
 ['2611.00913v1','Sharp dimension bounds for right-angled hyperbolic polytopes','Exclude from surgery chapter; pass to whole-book geometric field screen','Entire main proof body lines 46–391: farthest-facet projection, cubic spherical-code bound, finite-volume and ideal contradictions','Claims sharp bounds 8 finite-volume and 4 ideal. Targeted proof reading found no gap in the displayed reduction; external minimum-facet and kissing-number inputs were not reproved and formal artifacts were not replayed.'],
 ['2611.00958v1','On the second smallest ideal right-angled hyperbolic four-polytope','Exclude from surgery chapter; retain in whole-book geometric field screen','Main statement/outline 88–146; lower volume-gap proof 306–345; doubled-octahedron geometry 347–393; verification scope 1203–1236','Claims second volume 8π²/3 and unique reflection double with face vector (42,168,164,38). Equality classification and chain classification were not fully read; no independent check of uniqueness claimed.']]
tsv('FIELD_SCREEN.tsv','id\ttitle\tdecision\tread_scope\treason',FS)

TP=[
 ['surg_volume','Grothendieck’s conformal surgery: Finite cap data and the sewing domain','In preparation; supplied version dated 2026-12-03','All surgery sections','Preserve as supplied unposted manuscript; reconcile final title/version and checking record before any publication. No upload or publication performed.'],
 ['surg_cap','Grothendieck’s conformal surgery: Canonical caps, tangent tensors and sewing','Supplied combined v2 dated 2026-12-01; supplied posting register says not yet posted, while notices cite combined 2612.00005','surg:entry; surg:jets; surg:capping','Resolve register/notice ambiguity at editorial posting stage. Do not invent a verified posting identifier for this exact version.'],
 ['surg_capping','Grothendieck’s capping map for a four-punctured sphere','Unposted source dated 2026-11-30; incorporated in combined Part III','surg:capping','Deduplicate mathematics; retain provenance as an unposted component.'],
 ['surg_radius','The radius domain and geodesic-gluing image in Grothendieck’s conformal surgery','2612.00008v1 posted 2026-12-01; local v2 is consolidation notice','surg:radii; surg:strebel; surg:graph','Cite posted v1 and latest volume distinctly; do not treat notice as replacement full proof.'],
 ['surg_toric','Toric sewing and isotopy in Grothendieck’s conformal surgery','2612.00028v1; local v2 consolidation notice','surg:fibers; surg:plumbing; surg:welding','Retain public component identifier and later combined proof locators.'],
 ['surg_collar','Grothendieck’s collar question: Hyperbolic metrics need not increase','2612.00007v1; local v2 consolidation notice','surg:collars','Retain public component identifier and later explicit proof locators.']]
tsv('TO_POST.tsv','key\ttitle\tcurrent_status\tcited_sections\taction',TP)

SR=[]
def read(key,path,loc,scope):
    p=ROOT/path
    sha=hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else 'not downloaded; metadata-only'
    SR.append([key,path,sha,loc,scope,DATE])
read('surg_volume',VOL,'Main theorems A–K and all corresponding proof sections, lines 74–3419','Full main statements and proof reading; no claim that bibliography, inherited check records or every external dependency was independently certified.')
read('surg_finite_jets',JET,'Complete input, lines 1–end','Full proof reading and independent divisor/coefficient reconstruction.')
read('surg_cap',CAP,'Current paper.tex; main results and full overlapping proof sections','Compared the latest combined v2 with volume; distinct full-cap rigidity and boundary regularity claims retained. Earlier self-correction snapshots are not separate results.')
read('surg_capping','hexagon/ours/E_IVB_CAPPING/src/paper.tex','Complete main result and proof','Full component proof read; overlap with combined Part III deduplicated.')
for key in ['RADIUS','TORIC','COLLAR']:
    read('surg_'+key.lower()+'_notice',f'hexagon/ours/E_IVB_{key}/src/paper.tex','Complete current file','Read consolidation notice; does not itself contain full component proof.')
for key,name,loc,scope in [
 ('surg_radius','2612.00008v1','Complete full-source manuscript','Main statements and proofs read; deduplicated against volume'),
 ('surg_sun2026','2611.00574v1','main.tex selected lines recorded in FIELD_SCREEN','Selected rank/analyticity/period proofs read; explicit cell enumeration not independently rerun'),
 ('field_iso_delaunay','2611.00678v1','Main statement and computational proof lines 872–962','Read computational certificate description; no algorithm/data replay'),
 ('field_packing_focused','2611.01144v1','Exact identity and final proof passages recorded in FIELD_SCREEN','Selected proof reading; not all geometric preliminaries; no Lean replay'),
 ('field_packing_expanded','2611.01143v1','Part II lines 500–567 and 600–764; introduction','Read No-Hole, Triangle-Count and near-lattice proofs; explicit 30-circle distance check not rerun'),
 ('field_dimension_lp','2611.01157v1','Main statements; lines 324–374 and 2348–2415','Read normalization and verification scope; conditional companion premises retained'),
 ('surg_thurston2026','2612.00110v1','Selected lines recorded in FIELD_SCREEN','Partial proof reading only; unrefereed context'),
 ('field_right_angled_dimension','2611.00913v1','Main proof body lines 46–391','Entire proof body read; external facet minima and spherical kissing theorem carried as background'),
 ('field_second_polytope','2611.00958v1','Lines 88–146, 306–393, 1203–1236','Lower gap argument and verification scope read; uniqueness/chain classification not fully read')]:
    paths=sorted(p for p in (ROOT/'hexagon/field/hexagon'/name).glob('*.tex') if p.name!='example_101.tex')
    assert len(paths)==1,(name,paths)
    read(key,str(paths[0].relative_to(ROOT)),loc,scope)
for key,path,loc,scope in [
 ('surg_mondello_source','hexagon/library/arXiv_0804.0605/Triang-submitted.tex','Theorem 5.4, fixed-length injectivity proof lines 4067–4307; limiting theorem comparison','Detailed marked-correspondence proof passages; differential-limit credit checked'),
 ('surg_brock_source','hexagon/library/arXiv_math_0412499/wp.tex','Main Theorem lines 182–200; proof lines 290–375','Read complete main proof including the complexity-one case used here'),
 ('surg_rupflin_source','hexagon/library/arXiv_1807.04464/1807.04464.tex','Lemma 2.1; Lemma 2.9(ii)','Read curvature setup and coercivity proof; not entire uniformization existence proof'),
 ('surg_yu_source','hexagon/library/arXiv_2611.20615/vertices.tex','Sections 4–5, lines 154–300','Read Theorems A/B proofs and orientation conventions; later homotopy statements not audited'),
 ('surg_firat_wkb_source','hexagon/library/arXiv_2302.12843/WKB-short.tex','Lines 535–665','Read the common-solution and uniform-WKB passages criticized in supplied volume'),
 ('surg_hubbard_source','hexagon/library/arXiv_1301.0062/DMCarXiv.tex','Section 8 plumbing construction; final Theorem 9.11 proof assembly','Read plumbing construction and monodromy assembly; preceding analytic local-injectivity estimates not fully audited'),
 ('surg_firat2021_source','hexagon/library/arXiv_2102.03936/Submitted_v2/main.tex','Hyperbolic vertex and mapping-radius formula passages cited in project','Construction/formula comparison; not an independent full-proof audit'),
 ('surg_younsi_source','hexagon/library/arXiv_1703.00974/1703.00974.tex','Section 1 lines 88–150; positive-area discussion 374–388','Read welding/removability formulation and warning against invalid nonremovability inference'),
 ('surg_costello_source','hexagon/library/arXiv_1909.00033/hyper_vertices.tex','Hyperbolic vertex construction and geometric master-equation context','Statement and geometric-construction background reading, not complete proof audit')]: read(key,path,loc,scope)
PDFS=[
 ('surg_mondello_pdf','Mondello2011.pdf','https://ems.press/content/serial-article-files/31778','Published numbering, Theorem 5.4 pp. 660–664 and Theorem 5.12','Published/source numbering compared; core proof reading via supplied TeX'),
 ('surg_arbarello_pdf','ArbarelloCornalba2010.pdf','https://mate.unipv.it/cornalba/papers/RLM_10.pdf','Theorem 33, Lemma 35, Theorem 36 pp. 150–155','Read doubling extremal proof and zero-weight extension'),
 ('surg_brock_pdf','BrockMargalit.pdf','https://arxiv.org/pdf/math/0412499','Main Theorem and proof','Proof reading via supplied TeX; publication metadata checked'),
 ('surg_rupflin_pdf','Rupflin.pdf','https://arxiv.org/pdf/1807.04464','Lemma 2.1 and Lemma 2.9(ii), extracted lines 433–494','Read complete coercivity proof used as background'),
 ('surg_wolpert_pdf','Wolpert1983.pdf','https://math.umd.edu/~swolpert/preprints/On_the_Symplectic.pdf','Section 1 pp. 208–209; Lemma 4.1 p. 229','Scanned page 229 rendered and visually read; twist-Hamiltonian sign checked'),
 ('surg_firat_tadpole_pdf','FiratTadpole.pdf','https://scipost.org/SciPostPhys.15.6.237/pdf','Equation (43) p. 11; (87)–(90) pp. 22–23; (93)–(94) p. 24','Read mapping-radius formula, its variation and asymptotic discussion'),
 ('surg_yu_pdf','Yu2026.pdf','https://arxiv.org/pdf/2611.20615','Theorems A/B; Sections 4–5','Live primary metadata and supplied proof compared'),
 ('surg_costello_pdf','CostelloZwiebach.pdf','https://arxiv.org/pdf/1909.00033','Vertex construction','Background construction and metadata reading; no full audit'),
 ('surg_hubbard_pdf','HubbardKoch.pdf','https://arxiv.org/pdf/1301.0062','Section 8 pp. 27–28; final Theorem 9.11 pp. 35–36','Read local plumbing construction and final proof assembly'),
 ('surg_bishop_pdf','Bishop1990.pdf','https://journals.msp.org/mscand/article/download/1359/1358/1390','Main theorem pp. 61–62; Sections 2–3 pp. 63–71','OCR read of all 12 pages and construction budgets; diagram geometry not independently reconstructed')]
for key,fn,url,loc,scope in PDFS:
    read(key,'work/surgery_sources/'+fn,loc,scope)
    SR.append([key+'_url',url,SR[-1][2],loc,'Retrieved primary PDF corresponding to the locally hashed file; '+scope,DATE])
for id in ['2611.00574v1','2611.00678v1','2611.01144v1','2611.01143v1','2611.01157v1','2612.00008v1','2612.00110v1','2611.00913v1','2611.00958v1']:
    SR.append(['live_'+id,'https://hexagonmath.org/'+id,'web retrieval; no local byte snapshot','Primary abstract, date, authorship and checking declarations','Live primary page opened; declarations are attributed, not independently certified.',DATE])
SR.extend([
 ['surg_pommerenke_metadata','https://doi.org/10.1007/978-3-662-02770-7','metadata-only','Chapter 6 Linear Measure, pp. 126–154; book publication 1992','Publisher metadata and chapter locator verified; established boundary theorem used as background, not full book proof rereading.',DATE],
 ['surg_farb_background','Farb and Margalit (2012), A primer on mapping class groups','background reference; no local source hash','Chapters 1, 3 and 10','Classical marking/pants-coordinate background; no full proof reading claimed.',DATE],
 ['packing_registry_scope','https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000005&version=1','landing page only; immutable record inaccessible','Linked entry from 2611.01144 and 2611.01143','Entry landing page and registry API documentation opened; immutable JSON retrieval failed (403). No claim-level formal verification or Lean replay.',DATE]])
tsv('SOURCE_READS.tsv','key\tpath_or_url\tsha256\tlocator\treading_scope\tdate',SR)
print(json.dumps({'results':len(R),'check_events':len(C),'source_reads':len(SR),'field_screen':len(FS),'field_included':len(F)},indent=2))

# Map each original/component and current-volume main theorem, not just distinct statements.
main_map={
 'thm-radius-domain':('SURG-R01','surg:radii'),
 'thm-radius-limit':('SURG-R04','surg:strebel'),
 'thm-radius-graph':('SURG-G01','surg:graph'),
 'thm-cap-rigidity':('SURG-J06','surg:jets'),
 'thm-cap-finite-jets':('SURG-J02; SURG-J03','surg:jets'),
 'thm-cap-exact':('SURG-C01; SURG-C02','surg:capping'),
 'thm-cap-nonholomorphic':('SURG-C04','surg:capping'),
 'thm-toric-fibers':('SURG-T01','surg:fibers'),
 'thm-toric-cubic':('SURG-T02','surg:plumbing'),
 'thm-toric-isotopy':('SURG-T03','surg:plumbing'),
 'thm-collar-nonorder':('SURG-L03; SURG-L04','surg:collars'),
 'thm-collar-explicit':('SURG-L05','surg:collars')}
MC=[]
for src in [CAP,'hexagon/ours/E_IVB_CAPPING/src/paper.tex','hexagon/field/hexagon/2612.00008v1/the_radius_domain_in_grothendiecks_conformal_surgery.tex',VOL]:
    s=(ROOT/src).read_text()
    count=0
    for m in re.finditer(r'\\begin\{maintheorem\}\[([^\]]+)\]\\label\{([^}]+)\}',s):
        title,label=m.groups(); count+=1
        ids,section=main_map[label]
        line=s[:m.start()].count('\n')+1
        disposition='Included with statement, proof idea or short proof, and exact long-proof locator.'
        if label=='thm-cap-rigidity': disposition+=' Superseded in strength by finite-jet theorem; full-cap conclusion still explicitly included.'
        if label=='thm-radius-domain' and src==VOL: disposition+=' Includes new strict support coupling omitted by older version.'
        if label=='thm-cap-finite-jets': disposition+=' New stronger successor, not deduplicated away as the older full-cap theorem.'
        MC.append([src,'Theorem '+chr(64+count),label,title,str(line),ids,section,disposition])
for src,items in [
 ('hexagon/ours/E_IVB_TORIC/src/paper.tex',[('A','thm-toric-fibers'),('B','thm-toric-cubic'),('C','thm-toric-isotopy')]),
 ('hexagon/ours/E_IVB_COLLAR/src/paper.tex',[('A','thm-collar-nonorder'),('B','thm-collar-explicit')]),
 ('hexagon/ours/E_IVB_RADIUS/src/paper.tex',[('A','thm-radius-domain'),('B','thm-radius-limit'),('C','thm-radius-graph')])]:
    for letter,label in items:
        ids,section=main_map[label]
        MC.append([src,'Version 1 Theorem '+letter,label,'Component theorem identified by the version-2 notice','notice concordance',ids,section,'Current file is a notice; theorem and proof read in combined CAP and latest volume, with public radius v1 also supplied.'])
MC.append([CAP,'Version 1 Theorem A','thm-cap-rigidity','One cap determines every boundary length','version history in title note; combined Theorem D at line 1364','SURG-J06','surg:jets','Original CAP v1 is Part II of current combined file. Full-cap assertion is explicitly retained and strengthened by SURG-J02.'])
tsv('MAIN_THEOREM_COVERAGE.tsv','source\toccurrence\tlabel\tstatement\tline\tresult_id\tsection\tdisposition',MC)
print('Main theorem occurrences mapped:',len(MC))
