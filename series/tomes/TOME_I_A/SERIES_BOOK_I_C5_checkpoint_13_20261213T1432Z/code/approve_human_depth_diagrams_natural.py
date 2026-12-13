#!/usr/bin/env python3
"""Record root-reviewed placements; no heuristic theorem admission or printed text."""
from pathlib import Path
import csv, json, hashlib, datetime, collections

R = Path(__file__).resolve().parents[1]
D = R / 'records'
def read(name):
    with (D / name).open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Formatted scope companions. The source maps and their original raw wording stay
# immutable. These sentences describe the checked scope, not printed book entries.
scopes = {
 'thm-vsd-pair': r'For a combinatorially locally finite polyhedral pair $(|K|,|J|)$ and $n\geq3$, local homotopical depth at least $n$ is equivalent to $P^2=0$, $A^i=0$ for $i<n$, and torsion-freeness of $A^n$. For $n\geq4$, the first two conditions leave a finite group $P^{n-1}$ with character dual $\operatorname{Tor}A^n$. The test is constant on each open support simplex and implies global $(n-1)$-connectivity.',
 'thm-vsd-brieskorn': r'For $N\geq4$ and $f=z_1^2+z_2^3+\cdots+z_N^3$, the origin satisfies $A^i=0$ for $i<N$ and $A^N\simeq P^{N-1}\simeq(\mathbf Z/2)^{a_N}$, where $a_N=(2^{N-1}+2(-1)^{N-1})/3$. Small complements are simply connected and the local depth is exactly $N-1$.',
 'lem-vsd-transverse': r'At an interior point of a support simplex $\sigma$, small complement neighborhoods have the stable homotopy type of the finite order complex of nonempty faces of $\operatorname{lk}_K\sigma$ not contained in $\operatorname{lk}_J\sigma$. For a nonempty model $L$, $A^i\simeq\widetilde H^{i-1}(L;\mathbf Z)$ for $i\geq1$ and $P^i\simeq\pi_{i-1}(L)$ for $i\geq2$. An empty model instead has $A^0=\mathbf Z$.',
 'rem-vsd-epi': r'The endpoint in the relative connectivity criterion requires surjectivity of $\pi_{n-1}(U\setminus Y)\longrightarrow\pi_{n-1}(U)$. For the punctured ball in $\mathbf R^n$, with $n\geq3$, the endpoint is $\mathbf Z\longrightarrow0$.',
 'ex-vsd-six': r'For the specified six-vertex triangulation $P$ of $\mathbf{RP}^2$, set $L=\Sigma P$ and $X=cL$, with support the cone point. Then $X$ is a four-dimensional nine-vertex complex, $A^i=0$ for $i<4$, $A^4\simeq\mathbf Z/2$, $P^2=0$, and $P^3\simeq\mathbf Z/2$.',
 'theorem-finite-conical-depth-criterion': r'For a nonempty connected finite polyhedron $L$ and $n\geq3$, its cone has depth at least $n$ at the vertex exactly when $\pi_1(L)=0$, $\widetilde H^j(L;\mathbf Z)=0$ for $j<n-1$, and $H^{n-1}(L;\mathbf Z)$ is torsion-free.',
 'theorem-known-eyral-local-global': r'For $n\geq1$, let $(X,Y)$ be a Hausdorff polyhedral pair with $X$ second countable. Local $(n-1)$-connected complement pairs at every point of $Y$ imply that $(X,X\setminus Y)$ is $(n-1)$-connected. This applies to a second-countable Hausdorff finite-dimensional complex analytic space and a closed analytic subspace.',
 'lemma-cone-local-invariants': r'For the cone on a nonempty connected finite polyhedron $L$, with support the vertex $v$, local cohomology and relative homotopy are respectively the shifted reduced cohomology and homotopy of $L$. All supported groups away from $v$ vanish; these stable groups determine local depth.',
 'lemma-six-vertex-torsion-complex': r'The complex with facets $123,124,135,146,156,236,245,256,345,346$ is connected, has $H_1\simeq\mathbf Z/2$, and has zero reduced integral homology in every degree other than $1$.',
 'theorem-finite-local-hurewicz-counterexample': r'There is a finite four-dimensional polyhedron supported at a vertex with $A^i=0$ for $i<4$, $A^4\simeq\mathbf Z/2$, $P^2=0$, and $P^3\simeq\mathbf Z/2$. Thus these cohomological vanishings and local simple connectivity do not imply depth at least $4$.',
 'theorem-coinduction': r'For a one-sided pseudo-category with cartesian ring, the forgetful functor $U$ has coinduction $Q$, with $UQ=s_*t^*$ and the specified action and counit. The augmented complex $C(M,QJ)$ contracts naturally. There are enough injectives without goodness, and injectives are coinduced summands. Under $(I)$, the underlying and final-vertex pullbacks preserve injectives; in the good case, $(I)$ is equivalent to exactness of final-vertex left adjoints.',
 'theorem-ordinary': r'Under goodness, the canonical one-sided mate and final-vertex injective preservation, both endpoint nerves preserve derived Hom for arbitrary first complex $E$ and bounded-below second complex $F$ in the required entry.',
 'theorem-mixed': r'For arbitrary $E$ and bounded-below $F$ in the required entry, equivariant derived Hom is $R\!\varprojlim_{\Delta}R\operatorname{Hom}^{!}(N^oE,NF)$, with the specified signed product-total model. For modules there is the stated first-quadrant Ext spectral sequence.',
 'theorem-images': r'For each endpoint nerve, $D^b$ of equivariant modules embeds fully faithfully into the corresponding bounded total derived category. Its essential image consists exactly of complexes with cohomology in the abelian nerve image.',
 'lemma-exact-nerves': r'Equivariant modules form an abelian category; $U$ creates kernels, cokernels, exact filtered colimits and coproducts. Both endpoint nerves are exact and fully faithful and preserve coproducts.',
 'lemma-coinduction': r'The canonical last-edge evaluation specifies the unique coinduction action on $s_*t^*J$ with $\varepsilon_{jk}c_{ij}=\varepsilon_{ik}$. It gives $U\dashv Q$, the specified unit and counit, and the last-edge adjunction at every level.',
 'lemma-injectives': r'Equivariant modules have enough injectives without goodness. Every injective is a summand of $QJ$ for an injective $J$. Under $(I)$, $U$ and all final-vertex pullbacks preserve injectives. For good $X$, $(I)$ is equivalent to exactness of final-vertex left adjoints.',
 'lemma-contraction': r'The augmented complex $C(M,QJ)$ has the natural signed final-degeneracy contraction, including degree $-1$. For an injective $I$, $C(M,I)$ has cohomology only in degree zero, equal to equivariant Hom.',
 'example-point': r'For the identity simplicial point and the category $0\longrightarrow1$, the specified low-degree coinduced cochains have the displayed alternating signs, endpoint augmentation and contractions.',
 'lemma-evaluation-adjoints': r'Level evaluation on the first total category has the exact left adjoint given by the sum over order maps $[n]\longrightarrow[m]$. On the opposite total category its right adjoint is the corresponding finite product and preserves injectives.',
 'proposition-first-resolution': r'The weak-string simplicial object $P_n(M)=r_{n!}(v_0^*UM)$ resolves $NM$. Under $(I)$, its terms are Ext-acyclic against $NI$, and the resulting Hom cochains are $C(M,I)$.',
 'proposition-second-resolution': r'The weak-string cosimplicial object $R^nI=r_{n*}^o(v_n^*UI)$ is an injective resolution of $N^oI$. Applying Hom from $N^oM$ identifies its differential with that of $C(M,I)$.',
 'corollary-Ext': r'For an equivariant module $M$ and an injective equivariant module $I$, both $\operatorname{Ext}^k(NM,NI)$ and $\operatorname{Ext}^k(N^oM,N^oI)$ vanish for $k>0$. In degree zero they are equivariant Hom.',
 'lemma-relative-comparison': r'An exact fully faithful functor between abelian categories with enough injectives induces the canonical derived-Hom isomorphism for $E\in D^-$ and $F\in D^+$ if the image of each injective is Ext-acyclic against every image object.',
 'lemma-derived-limit': r'For arbitrary unbounded cosimplicial complexes of abelian groups, derived limit is Hom from the signed representable projective resolution $T$ of the constant functor $\mathbf Z$. It is the product totalization and respects products and cones.',
 'lemma-mixed-model': r'For $A^\prime\in D(B^o)$ and $B^\prime\in D^+(B)$, a bounded-below levelwise-injective replacement of $B^\prime$ computes $R\operatorname{Hom}^{!}(A^\prime,B^\prime)$. Under $(I)$, $NI$ is such a model when $I$ is a bounded-below complex of injective equivariant modules.',
 'proposition-mixed-bounded': r'The canonical mixed comparison is an isomorphism for $E\in D^-(A)$ and $F\in D^+(A)$, with the signed cosimplicial model specified in the entry.',
 'lemma-unbounded-adjoints': r'Under goodness and $(I)$, the equivariant and total module categories are Grothendieck, and the required exact adjoints preserve K-injectives. Thus the levelwise mixed model applies to arbitrary second complexes.',
 'lemma-unbounded-product': r'For double complexes of abelian groups in horizontal degrees $n\geq0$ and arbitrary vertical degrees, every columnwise quasi-isomorphism induces a quasi-isomorphism of product total complexes.',
 'lemma-essential-image': r'If an exact functor of abelian categories induces a fully faithful functor on $D^b$, its bounded derived essential image consists exactly of complexes whose cohomology lies in its abelian image.',
 'proposition-diagram-unbounded-images': r'Both endpoint nerves have the specified derived left adjoints built from weak-string resolutions. Their adjunctions and upper bounds extend the cohomological essential-image criterion to all unbounded complexes.',
 'lemma-diagram-restricted-mate': r'The opposite base-change map is invertible on coefficients pulled back from the final vertex. Its derived extension is obtained using K-injective replacements; the assertion is restricted to those coefficients.',
}

stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
out = D / 'APPROVED_DEPTH_DIAGRAMS_NATURAL_HUMAN_PLACEMENTS_01.json'
assert not out.exists(), 'Approval snapshot is immutable; use a new revision.'
placements = []
for name in ['HUMAN_DEPTH_ENTRY_MAP.tsv', 'HUMAN_DIAGRAMS_ENTRY_MAP.tsv']:
    for r in read(name):
        label = r['eid'].split(':')[-1]
        assert label in scopes
        placements.append(dict(eid=r['eid'], whole_entry_tier=r['whole_entry_tier'],
          checked_statement_scope=scopes[label], human_source_keys=r['human_source_keys'],
          human_exact_locations=r['human_exact_locations'],
          human_component_tiers=r['human_component_tiers_and_roles'],
          whole_statement_search=r['whole_statement_search'], who=r['who'],
          source_map=name, source_map_sha256=sha(D/name),
          human_full_source_strings=r['human_full_source_strings'],
          exact_statement_binding={k:r[k] for k in ['raw_text_sha256','input_statement_at','input_proof_at','statement_faithfulness','exact_index_integration_bindings']},
          checked_current_statement={k:r[k] for k in r if k.startswith('checked_current_')},
          original_scope_preserved_in_source_map=True))

sources={r['source_key']:r for r in read('HUMAN_NATURAL_BUNDLES_SOURCES.tsv')}
groups=collections.defaultdict(list)
for r in read('HUMAN_NATURAL_BUNDLES_ENTRY_MAP.tsv'):
    groups[r['eid']].append(r)
partial=[]
for eid, variants in groups.items():
    tiers={r['whole_entry_tier'] for r in variants}
    assert len(tiers)==1
    if tiers=={''}:
        partial.append(dict(eid=eid,reason=variants[0]['statement_relation']))
        continue
    assert tiers=={'d'}
    keys=sorted({k for r in variants for k in json.loads(r['human_source_roles'])})
    first=variants[0]
    placements.append(dict(eid=eid,whole_entry_tier='d',
      checked_statement_scope=first['registered_raw_statement'],
      human_source_keys='; '.join(keys),
      human_exact_locations=json.dumps({k:sources[k]['exact_locator'] for k in keys},ensure_ascii=False),
      human_component_tiers=json.dumps({k:{'tier':sources[k]['component_tier'],'role':json.loads(first['human_source_roles']).get(k,'Role in another exact registered variant; see bindings.'),'access_limit':sources[k]['source_limit']} for k in keys},ensure_ascii=False),
      whole_statement_search='The exact whole-scope searches and individual comparisons are recorded in HUMAN_NATURAL_BUNDLES_REVIEW.md, sections 3–13. No inspected human text was found for the whole arbitrary-base assembly. This is not a novelty claim.',
      who=first['who'],source_map='HUMAN_NATURAL_BUNDLES_ENTRY_MAP.tsv',
      source_map_sha256=sha(D/'HUMAN_NATURAL_BUNDLES_ENTRY_MAP.tsv'),
      human_full_source_strings=json.dumps({k:sources[k]['authors']+'; '+sources[k]['title'] for k in keys},ensure_ascii=False),
      exact_statement_bindings=[{k:r[k] for k in ['source_kind','registered_locators','registered_raw_sha256','registered_whole_file_sha256','statement_relation','target_statement_sha256','target_proof_sha256']} for r in variants],
      source_authors=list(dict.fromkeys(sources[k]['authors'] for k in keys))))

assert len(placements)==84 and len({r['eid'] for r in placements})==84
assert len(partial)==2
evidence_names=['HUMAN_DEPTH_ENTRY_MAP.tsv','HUMAN_DIAGRAMS_ENTRY_MAP.tsv','HUMAN_DEPTH_DIAGRAMS_ENTRY_MAP.md','HUMAN_DEPTH_DIAGRAMS_ENTRY_RECEIPT.json','HUMAN_DEPTH_DIAGRAMS_ENTRY_RECEIPT_REVISION_02.json','HUMAN_NATURAL_BUNDLES_ENTRY_MAP.tsv','HUMAN_NATURAL_BUNDLES_SOURCES.tsv','HUMAN_NATURAL_BUNDLES_REVIEW.md','HUMAN_NATURAL_BUNDLES_RECEIPT.json']
data=dict(root_approved_at=stamp,root_reviewer='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',root_reading='Complete readable companions, individual depth/diagram checked scopes and exact source locations, every natural-bundle label and actual variant relation, and all additional source locations/access limitations. Earlier full mathematical review readings are recorded separately.',evidence_sha256={n:sha(D/n) for n in evidence_names},human_placements=placements,partial_only=partial,boundary='Human-source placement only. Mathematical verdicts, historical checks and frozen reviews are unchanged. No printed admission and no claim of whole-volume completion.')
out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'approval':str(out),'placements':len(placements),'tiers':dict(collections.Counter(r['whole_entry_tier'] for r in placements)),'partial':partial,'sha256':sha(out)},ensure_ascii=False,indent=2))
