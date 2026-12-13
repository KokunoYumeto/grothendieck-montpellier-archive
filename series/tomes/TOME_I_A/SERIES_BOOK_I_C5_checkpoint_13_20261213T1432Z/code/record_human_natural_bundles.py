"""Bind natural-bundles source placements; never edit inventory or adjudication."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import json

ROOT = Path('/workspace/scratch/318630248380')
OUT = ROOT / 'SERIES_BOOK_I/TOME_I_A/records'
PREFIX = 'HUMAN_NATURAL_BUNDLES'
REVIEW = OUT / (PREFIX + '_REVIEW.md')
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/arithmetic_continue'
NOW = datetime.now(timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def j(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def write_tsv(path, rows):
    with path.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)


frozen = {
    'independent/NATURAL_BUNDLES_TARGET_REVIEW.md':
        'ccd8f7face9ebf02347cebb8d315aba0e09ebf3869d8af2adbc840c7cb6e7b51',
    'NATURAL_BUNDLES_TARGET_BINDINGS.tsv':
        '6d1c97df11b54f13863dad1a7d8f8b2cad34219420bfc544bf9d4e4307ad65e5',
    'NATURAL_BUNDLES_TARGET_RECEIPT.json':
        'a77def9dcd5726bc4018e43a1fc7d364c263ae854d2d10e433910cdc08bd4345',
    'independent/NATURAL_BUNDLES_ROOT_RECONSTRUCTION.md':
        '4fdef32cfda25494320a2646fd081fa03a72b07252a93861c1cc06158e7bb2b6',
    'NATURAL_BUNDLES_ROOT_SOURCE_RECEIPTS.json':
        '0973d32ecd05057f75df76c32ce1344fe104092f78ad4a6ea871c7a4a3ad4adf',
}
for path, expected in frozen.items():
    assert sha(OUT/path) == expected, (path, 'frozen dependency changed')

cache_path = ROOT/'work/input_registration_cache/SOURCE_RECORDS.jsonl'
cache = {i: json.loads(line) for i, line in enumerate(cache_path.open(), 1)}
inventory_ids = {
    r['row_id'] for r in csv.DictReader(
        (ROOT/'SERIES_BOOK_I/TOME_I_A/INVENTORY.tsv').open(), delimiter='\t')
}
target_receipt = json.loads((OUT/'NATURAL_BUNDLES_TARGET_RECEIPT.json').read_text())
bindings = list(csv.DictReader(
    (OUT/'NATURAL_BUNDLES_TARGET_BINDINGS.tsv').open(), delimiter='\t'))
root_receipt = json.loads((OUT/'NATURAL_BUNDLES_ROOT_SOURCE_RECEIPTS.json').read_text())

titles = {
    'Cliff2017': 'Universal D-modules, arXiv:1410.8457v3',
    'KMS1993': 'Natural Operations in Differential Geometry',
    'NavarroNavarroTejero2018': 'Natural operations on holomorphic forms, arXiv:1610.04559v1',
    'Frenkel2001': 'Vertex algebras and algebraic curves, arXiv:math/0007054',
    'KatsyloTimashev2008': 'Natural differential operations on manifolds: an algebraic approach',
    'Archive23Natural': 'Montpellier mathematical archive, cote 23, unsigned natural-bundle leaves',
    'EGAIV4Natural': 'Éléments de géométrie algébrique IV, quatrième partie',
}
own_reads = {
    'Cliff2017': 'Full held-source Lemma 5.1.3 and Theorem 5.2.1 with proof, physical lines 1290–1473; Proposition 7.2.5 passage, lines 2427–2474. Primary-PDF retrieval failed in this worker continuation; root read the primary PDF.',
    'KMS1993': 'After the frozen target review: held text Sections 14.1–14.12, physical lines 22530–22735; full displayed statements and proofs. No fresh direct reading of Palais–Terng or Epstein–Thurston.',
    'KatsyloTimashev2008': 'After the frozen target review: held author TeX Section 1.1, physical lines 210–332, including real/complex manifold convention and finite-order associated-bundle definition.',
    'Stacks_0H93': 'Full official statement and displayed proof; common base ring maintained despite a stray R-prime in the source.',
    'Stacks_0H8Z': 'Full official statement and displayed proof of arbitrary base change.',
}
limits = {
    'Cliff2017': 'Algebraically closed characteristic-zero ground field; numerical bound credited to Cliff. No arbitrary-base or infinite-rank whole-source claim; narrow Step 2 inference distinguished from theorem falsity.',
    'KMS1993': 'Smooth manifolds, finite-dimensional fibres and smooth-family regularity. Automatic-order passage is used only as an attribution by KMS; original cited papers not newly read.',
    'NavarroNavarroTejero2018': 'Holomorphic scope and analytic-family regularity; no arbitrary-scheme transfer.',
    'Frenkel2001': 'Complex-geometry formal-coordinate construction; not the arbitrary-base categorical recognition theorem.',
    'KatsyloTimashev2008': 'Natural bundles are defined by finite-order coframe association; not automatic recognition over arbitrary schemes.',
    'Archive23Natural': 'Unsigned working hand unconfirmed. Fixed-order question; no assertion of automatic finite order.',
    'EGAIV4Natural': 'Original printed error verified by root; no claim about the history or state of a corrected online edition.',
    'Stacks_0245': 'Complete displayed proof read by root; earlier module-descent dependency not newly reread.',
    'Stacks_0H93': 'Use common base R throughout; do not propagate the isolated printed R-prime.',
}
sources = []
for r in root_receipt['sources']:
    paths = [r['path']] if r.get('path') else []
    if paths:
        assert sha(ROOT/paths[0]) == r['sha256'], (r['source_key'], 'held source changed')
    readings = [{
        'who': r['who'], 'recorded_at': r['recorded_at'],
        'kind': r['reading_kind'], 'scope': r['scope_actually_read'],
        'receipt_path': 'SERIES_BOOK_I/TOME_I_A/records/NATURAL_BUNDLES_ROOT_SOURCE_RECEIPTS.json',
        'receipt_sha256': frozen['NATURAL_BUNDLES_ROOT_SOURCE_RECEIPTS.json'],
    }]
    if r['source_key'] in own_reads:
        readings.append({
            'who': WHO, 'recorded_at': NOW,
            'kind': 'separate direct source reading by this worker',
            'scope': own_reads[r['source_key']],
        })
    sources.append({
        'source_key': r['source_key'],
        'authors': r['authors'],
        'title': titles.get(r['source_key'], 'The Stacks Project'),
        'exact_locator': r['locator'],
        'local_paths': j(paths),
        'sha256_by_path': j({p: sha(ROOT/p) for p in paths}),
        'primary_url': r['url'],
        'component_tier': 'a',
        'scope_actually_read': r['scope_actually_read'],
        'source_limit': limits.get(r['source_key'], 'Exact displayed scope only.'),
        'reading_receipts': j(readings),
        'web_refs': r.get('web_ref', ''),
        'recorded_by': WHO,
        'recorded_at': NOW,
    })


def add_source(key, authors, title, locator, paths, url, read, limit, refs):
    sources.append({
        'source_key': key, 'authors': authors, 'title': title,
        'exact_locator': locator, 'local_paths': j(paths),
        'sha256_by_path': j({p: sha(ROOT/p) for p in paths}),
        'primary_url': url, 'component_tier': 'a',
        'scope_actually_read': read, 'source_limit': limit,
        'reading_receipts': j([{
            'who': WHO, 'recorded_at': NOW,
            'kind': 'direct source reading after the frozen target review',
            'scope': read,
        }]),
        'web_refs': refs, 'recorded_by': WHO, 'recorded_at': NOW,
    })


add_source(
    'SGA3I_FunctorialAffine',
    'Michel Demazure; corrected re-edition edited by Philippe Gille and Patrick Polo',
    'SGA 3 I, Exposé I, Structures algébriques. Cohomologie des groupes',
    'Section 2.3, Definitions 2.3.1 and 2.3.5, Propositions 2.3.7–2.3.8; Sections 4.2–4.3. Held text physical lines 930–1265; corrected 13 October 2024 PDF Section 4.2 pp. 21–22.',
    ['inputs/TOME_I_A/library/SGA3I/SGA3I.txt'],
    'https://webusers.imj-prg.fr/~patrick.polo/SGA3/Exp1-13oct24.pdf',
    'Complete held passages on functorial actions, semidirect products, affine-scheme/quasi-coherent-algebra duality and the Hopf structure. Corrected primary-PDF Section 4.2 and its complete displayed explanation also read.',
    'Foundational human language and operations; the natural-bundle classification and finite-type coefficient descent are not stated here. Pagination of held and corrected copies differs.',
    'turn818355125view0; turn263265903view0; turn561031757view0',
)
add_source(
    'SGA3I_QuasiCoherentWeights',
    'Michel Demazure; corrected re-edition edited by Philippe Gille and Patrick Polo',
    'SGA 3 I, Exposé I, quasi-coherent representations and gradings',
    'Held Propositions 4.7.2–4.7.4 and proofs, pp. 21–22, original margin pp. 34–36. Corrected 2024 Remark 4.7.1.0 p. 28; Proposition 4.7.2 p. 30; Proposition 4.7.3 and Corollary 4.7.3.1 p. 31.',
    ['inputs/TOME_I_A/library/SGA3I/SGA3I.txt'],
    'https://webusers.imj-prg.fr/~patrick.polo/SGA3/Exp1-13oct24.pdf',
    'Full held coaction and orthogonal-projector grading arguments, including the algebra version; corrected primary-PDF statements and proofs, inverse-action remark, and the flatness qualification on categorical abelianness.',
    'Arbitrary-base quasi-coherent weights need no finite rank or module flatness. The inverse-action remark is an editorial addition credited there to Demazure–Gabriel; that separate book was not freshly read. No incorrect unrestricted abelianness assertion from the held edition is imported.',
    'turn116165136view0; turn792421956view1; turn792421956view2',
)
add_source(
    'Stacks_0FMH', 'The Stacks Project authors', 'Euler sequence on projective space',
    'Lemma 50.11.1, Tag 0FMH, complete displayed statement and proof',
    [], 'https://stacks.math.columbia.edu/tag/0FMH',
    'Euler sequence and its explicit maps on standard affine opens read in full.',
    'The printed proof omits the final exactness verification. The needed projective-line specialization is also checked directly in companion Section 11.2.',
    'turn152207780view0',
)
add_source(
    'Stacks_01XT', 'The Stacks Project authors', 'Cohomology of projective space',
    'Lemma 30.8.1, Tag 01XT, full displayed statement and proof including the final contracting-homotopy computation',
    [], 'https://stacks.math.columbia.edu/tag/01XT',
    'Complete current statement, graded Cech calculation, three exponent cases and final homotopy proof read.',
    'Only the projective-line global-section consequences are used in the assembly; the n=0 exception in the general source is not suppressed.',
    'turn152207780view1; turn735697794view0',
)
add_source(
    'Stacks_01TP', 'The Stacks Project authors', 'Morphisms of finite presentation',
    'Definition 29.22.1, Tag 01TP, all three clauses',
    [], 'https://stacks.math.columbia.edu/tag/01TP',
    'Read exact definition of local finite presentation and finite presentation as local finite presentation, quasi-compactness and quasi-separatedness.',
    'A definition, not a separately claimed proof; it is applied to the actual relative morphism in the disjoint-union example.',
    'turn735697794view1',
)
add_source(
    'Stacks_01S7', 'The Stacks Project authors', 'Affine morphisms',
    'Lemma 29.11.2, Tag 01S7, full statement and displayed proof',
    [], 'https://stacks.math.columbia.edu/tag/01S7',
    'Read the proof that an affine morphism is separated and quasi-compact, using an affine open around each common image point.',
    'Only the needed separation and quasi-compactness consequences are used; the target scheme need not be quasi-compact.',
    'turn792421956view0; turn753143143view0',
)
assert len(sources) == 19
source_keys = {s['source_key'] for s in sources}

placement = {}


def p(label, section, roles, deps, assembly, origin):
    assert set(roles) <= source_keys
    placement[label] = {
        'section': section, 'roles': roles, 'dependencies': deps,
        'assembly': assembly, 'origin': origin,
    }


p('theorem-fixed-order-natural-bundles', '4', {
    'KMS1993': 'Sections 14.2, 14.4–14.6 and 14.12: translation, polynomial representatives, fixed-order smooth reconstruction and morphisms.',
    'Stacks_054L': 'Etale coordinate charts for arbitrary smooth schemes.',
    'Stacks_0H90': 'Diagonal-ideal model of principal parts.',
    'Stacks_0H8Z': 'Arbitrary base change of principal parts.',
    'Stacks_0H93': 'Etale invariance over the common coefficient ring.',
    'Stacks_0245': 'Effective affine descent.',
    'SGA3I_FunctorialAffine': 'Functorial algebraic actions and affine-scheme/algebra duality.',
}, ['lemma-truncated-coordinate-frames'],
  'Universal translations and polynomial representatives on their etale loci; pointed equality over every parameter scheme; double composition reversal; overlap descent and full faithfulness; n=0 and d=0 cases.',
  'Arbitrary-base formulation of classical fixed-order methods; no priority claim.')
p('theorem-categorical-natural-bundles', '5', {
    'KMS1993': 'Classical fixed-order reconstruction method, at smooth scope.',
    'Stacks_054L': 'Coordinate neighborhoods underlying the comparison construction.',
    'Stacks_023E': 'A concrete human effective-descent model for quasi-coherent objects.',
    'Stacks_0245': 'A concrete human effective-descent model for affine objects.',
    'SGA3I_FunctorialAffine': 'Action laws formulated over the universal parameter schemes.',
}, ['theorem-fixed-order-natural-bundles', 'lemma-truncated-coordinate-frames'],
  'Interpret the universal comparisons in the target fibre category and use its expressly assumed effective Zariski descent for objects and morphisms. No claim that Stacks proves every target effective.',
  'Explicit categorical assembly from the coordinate method and the stated descent hypothesis; no priority claim.')
p('theorem-formal-locality-finite-order', '6', {
    'Frenkel2001': 'Formal-coordinate torsors and associated constructions in complex geometry; antecedent only.',
    'SGA3I_FunctorialAffine': 'Affine actions and coactions.',
    'Stacks_0245': 'Affine descent of local models.',
    'Stacks_023E': 'Quasi-coherent descent for the linear case.',
}, ['lemma-finite-coordinate-action-stage', 'theorem-fixed-order-natural-bundles'],
  'Use the additional formal-locality hypothesis to identify the origin-fibre action and transitions, descend to a finite coefficient stage, and glue. Quasi-compactness supplies a global maximum.',
  'Formal-locality criterion assembled at arbitrary-base finite-type scope; no automatic-order or priority claim.')
p('theorem-natural-module-weight', '7', {
    'Cliff2017': 'Theorem 5.2.1 and its Step 1 give the exact weight spread plus one, over an algebraically closed field of characteristic zero; Proposition 7.2.5 gives the universal-module context.',
    'SGA3I_QuasiCoherentWeights': 'Arbitrary-base QC weight decomposition and algebra grading, without module flatness or finite rank.',
    'Stacks_054L': 'Etale coordinate charts used by the contraction.',
    'Stacks_0H90': 'Principal-parts augmentation used for exact-order examples.',
    'Stacks_0H8Z': 'Parameter base change, including nonflat changes.',
    'Stacks_0H93': 'Etale chart invariance.',
    'Stacks_023E': 'Module gluing.',
}, ['theorem-categorical-natural-bundles', 'lemma-truncated-coordinate-frames'],
  'Actual chart contraction with injective multiplication by t; Laurent coefficient comparison on arbitrary modules; local finite-type bounds; current-only FLL/finitely-many-components global clause; sharp principal-parts examples over nonempty bases.',
  'Cliff numerical bound retained; checked arbitrary-base bounded-weight extension and explicit scope clauses; no priority claim.')
p('lemma-truncated-coordinate-frames', '8', {
    'KatsyloTimashev2008': 'Truncated polynomial automorphism/coframe construction over real or complex manifolds; antecedent only.',
    'SGA3I_FunctorialAffine': 'Representable functorial group actions and affine coordinate-ring language.',
    'Stacks_054L': 'Etale coordinates.',
    'Stacks_0H90': 'Diagonal-ideal principal-parts formula.',
    'Stacks_0H8Z': 'Arbitrary base-change compatibility.',
    'Stacks_0H93': 'Etale invariance.',
    'EGAIV4Natural': 'Principal-parts conventions and nonseparated setting.',
}, [],
  'Universal homogeneous inverse recursion without integer division; coefficient count, polynomial truncation projection, augmented local frames, torsor gluing and zero-order cases over arbitrary rings.',
  'Standard algebraic assembly of coordinate and principal-parts inputs; no whole human theorem or novelty claim.')
p('lemma-normal-neighborhood-transition', '8', {
    'EGAIV4Natural': 'Original printed p. 6 visually collated by root; principal-parts context. The source contains the error, not the corrected asserted identity.',
}, [],
  'Elementary quotient-of-nested-ideals identity, together with the root visual collation of the original printed expression. Historical online-edition sentence excluded where present.',
  'Elementary identity and original-source correction; no claim to a human text already printing the whole correction.')
p('lemma-finite-coordinate-action-stage', '9', {
    'SGA3I_FunctorialAffine': 'Affine-scheme/quasi-coherent-algebra equivalence and coaction identities.',
    'SGA3I_QuasiCoherentWeights': 'Representation/comodule description; no finite-presentation hypothesis imported.',
    'Stacks_0245': 'Faithfully flat affine descent/equality detection in gluing.',
}, ['lemma-truncated-coordinate-frames'],
  'Split polynomial coefficient-ring inclusions remain injective after tensoring. Finitely many generator images land at one stage; every relation and both action identities descend by injectivity. This needs finite type only.',
  'Special finite-type coaction descent assembly; not a weakened citation to a finite-presentation limit theorem.')
p('corollary-natural-affine-weights', '10', {
    'Cliff2017': 'Origin of the numerical weight estimate.',
    'SGA3I_FunctorialAffine': 'Affine-scheme/algebra contravariance.',
    'SGA3I_QuasiCoherentWeights': 'Algebra grading and corrected inverse-action convention in Remark 4.7.1.0.',
    'Stacks_054L': 'Etale coordinates for the inherited contraction.',
}, ['theorem-natural-module-weight'],
  'Use inverse comorphisms, then apply the contracted-chart comparison to homogeneous algebra generators. Only generator input weights have a lower bound; every output weight has an upper bound. Equality on generators suffices.',
  'Explicit algebra-generator consequence of Cliff-bound contraction with human grading and duality inputs; no priority claim.')
p('example-unaugmented-jet-actions', '11.1', {
    'SGA3I_FunctorialAffine': 'Functorial group/action and semidirect-product framework.',
    'KatsyloTimashev2008': 'Marked coordinate/coframe construction as antecedent; no attribution of the characteristic-two example.',
}, ['theorem-fixed-order-natural-bundles', 'lemma-truncated-coordinate-frames'],
  'Compute all dual-number substitutions over every F2-algebra; distinguish the two actions on infinitesimal translations; check composition reversal and extension of structure group.',
  'Elementary counterexample assembly; no exact human-example attribution or novelty claim.')
p('example-ineffective-natural-bundle-descent', '11.2', {
    'Stacks_0245': 'Ordinary affine scheme descent is effective.',
    'Stacks_0FMH': 'Euler sequence; printed local formulas read, omitted exactness check disclosed.',
    'Stacks_01XT': 'Projective-line negative twist has no global sections, whereas O has Q as global sections.',
    'EGAIV4Natural': 'First principal parts and cotangent-coordinate context.',
}, ['lemma-truncated-coordinate-frames', 'theorem-categorical-natural-bundles'],
  'Weight-one frames give the cotangent line O(-2) on P1. A hypothetical trivial total space would identify the normal bundle of the zero section with a trivial one. Thus descent leaves the chosen full target category.',
  'Standard non-effective-target example assembled from human projective-space and descent results.')
p('example-infinite-formal-frame-bundle', '11.3', {
    'Frenkel2001': 'Human formal-coordinate torsor antecedent.',
    'Stacks_0H90': 'Principal-parts coordinates.',
    'Stacks_0H8Z': 'Base-change compatibility.',
    'Stacks_0H93': 'Etale naturality.',
    'Stacks_0245': 'Gluing the affine coordinate models.',
}, ['lemma-truncated-coordinate-frames'],
  'Infinite independent coordinate coefficients give an affine non-finite-type fibre. The pointed substitution z -> z+z^(n+1) detects each finite-order failure; dilation treats order zero.',
  'Formal-coordinate example with explicit pointed-germ verification; no whole-source or novelty claim.')
p('example-unbounded-jet-orders', '11.4', {
    'Stacks_0H90': 'Principal-parts coordinate construction on each component.',
    'Stacks_0H8Z': 'Base-change compatibility.',
    'Stacks_0H93': 'Etale naturality.',
    'Stacks_01TP': 'Exact finite-presentation definition.',
    'Stacks_01S7': 'Affineness implies separatedness and quasi-compactness.',
}, ['lemma-truncated-coordinate-frames', 'example-infinite-formal-frame-bundle'],
  'Disjoint open-and-closed base components carry increasing finite orders. The relative morphism is affine and locally finitely presented, hence finitely presented. Each proposed common order fails on a later component.',
  'Standard disjoint-union assembly; no confusion between finite presentation of the morphism and quasi-compactness of the base.')
p('remark-smooth-natural-bundle-comparison', '12', {
    'KMS1993': 'Fixed-order smooth classification and transformations in Sections 14.1–14.12; vector case 14.8; automatic-order sentence verified only as KMS attribution, not direct original-theorem reading.',
    'KatsyloTimashev2008': 'Included variants only: Section 1.1 definition by finite-order coframe association on real/complex manifolds.',
}, ['theorem-fixed-order-natural-bundles', 'theorem-categorical-natural-bundles', 'theorem-formal-locality-finite-order'],
  'Compare the exact human categories and definitions with the current theorems. Original Palais–Terng and Epstein–Thurston papers remain not freshly read; no automatic finite-order theorem for schemes is asserted.',
  'Literature-and-scope comparison assembled from read human passages and the current checked theorem assumptions.')
assert len(placement) == 13

entries = []
current_path = 'inputs/TOME_I_A/ours/E_IIID_13_NATBUN/src/paper.tex'
current_hash = '8c405ef9465d7b975d0cde0170303083e85a0ae1c2765d327b4e9d9d94ae0786'
assert sha(ROOT/current_path) == current_hash
review_sha = sha(REVIEW)
for b in bindings:
    r = cache[int(b['cache_line'])]
    assert r['row_id'] == b['eid']
    assert r['raw_text_sha256'] == b['registered_raw_sha256']
    assert b['eid'] in inventory_ids
    lab = b['statement_label']
    q = placement[lab]
    partial = 'extra historical online-edition assertion' in b['statement_relation']
    entries.append({
        'eid': b['eid'], 'source_kind': b['source_kind'],
        'cache_line': b['cache_line'],
        'registered_locators': b['registered_locators'],
        'registered_raw_sha256': b['registered_raw_sha256'],
        'registered_whole_file_sha256': b['registered_whole_file_sha256'],
        'registered_raw_statement': r['raw_text'],
        'historical_check_ids_provenance_only': j(r.get('historical_check_ids', [])),
        'statement_label': lab,
        'statement_relation': b['statement_relation'],
        'target_current_path': b['target_current_path'],
        'target_current_sha256': b['target_current_sha256'],
        'target_statement_lines': b['target_statement_lines'],
        'target_statement_sha256': b['target_statement_sha256'],
        'target_proof_lines': b['target_proof_lines'],
        'target_proof_sha256': b['target_proof_sha256'],
        'whole_entry_tier': '' if partial else 'd',
        'placement_recommendation': 'partial only: mathematical identity and original printed error checked; online-edition history pending' if partial else 'whole statement supported by explicit human-component assembly',
        'component_tier': 'a',
        'human_source_roles': j(q['roles']),
        'checked_internal_dependencies': j(q['dependencies']),
        'additional_assembly': q['assembly'],
        'origin_recommendation': q['origin'],
        'companion_section': q['section'],
        'companion_path': str(REVIEW.relative_to(ROOT)),
        'companion_sha256': review_sha,
        'mathematical_review_path': 'SERIES_BOOK_I/TOME_I_A/records/independent/NATURAL_BUNDLES_TARGET_REVIEW.md',
        'mathematical_review_sha256': frozen['independent/NATURAL_BUNDLES_TARGET_REVIEW.md'],
        'exposure': 'source-aware; current and historical statements, root reconstruction and human-source receipts seen; no blind claim',
        'human_expert_review': 'none recorded',
        'who': WHO, 'recorded_at': NOW,
    })

for line in [8069, 11266, 11798, 12056]:
    r = cache[line]
    eid = r['row_id']
    assert eid in inventory_ids
    lab = 'remark-smooth-natural-bundle-comparison'
    q = placement[lab]
    old = line == 8069
    roles = dict(q['roles'])
    if old:
        roles.pop('KatsyloTimashev2008')
    file_hash = r.get('imported_assertions', {}).get('whole_file_sha256', '')
    if line == 11798:
        file_hash = target_receipt['version_files'][
            'inputs/TOME_I_A/ours/E_IIID_13_NATBUN/src/paper_from_stage2.tex']
    entries.append({
        'eid': eid, 'source_kind': r['source_kind'], 'cache_line': line,
        'registered_locators': j(r['locators']),
        'registered_raw_sha256': r['raw_text_sha256'],
        'registered_whole_file_sha256': file_hash,
        'registered_raw_statement': r['raw_text'],
        'historical_check_ids_provenance_only': j(r.get('historical_check_ids', [])),
        'statement_label': lab,
        'statement_relation': 'earlier contextual substatement: lacks the Katsylo–Timashev paragraph; no extra automatic-order conclusion' if old else 'byte-identical current contextual remark',
        'target_current_path': current_path,
        'target_current_sha256': current_hash,
        'target_statement_lines': '197–218',
        'target_statement_sha256': cache[11266]['raw_text_sha256'],
        'target_proof_lines': 'source comparison in companion Section 12; no separately labelled manuscript proof',
        'target_proof_sha256': '',
        'whole_entry_tier': 'd',
        'placement_recommendation': 'whole contextual statement supported, including KMS attribution only; no direct original automatic-order theorem reading claimed',
        'component_tier': 'a',
        'human_source_roles': j(roles),
        'checked_internal_dependencies': j(q['dependencies']),
        'additional_assembly': q['assembly'],
        'origin_recommendation': q['origin'],
        'companion_section': q['section'],
        'companion_path': str(REVIEW.relative_to(ROOT)),
        'companion_sha256': review_sha,
        'mathematical_review_path': 'source scope comparison is new in this companion, outside the frozen target-review verdict',
        'mathematical_review_sha256': '',
        'exposure': 'source-aware; all four actual raw registered remarks read; KMS and Katsylo–Timashev read directly',
        'human_expert_review': 'none recorded',
        'who': WHO, 'recorded_at': NOW,
    })

entries.sort(key=lambda r: int(r['cache_line']))
assert len(entries) == 70
by_id = {}
for row in entries:
    by_id.setdefault(row['eid'], []).append(row)
assert len(by_id) == 47
for eid, rows in by_id.items():
    assert len({r['whole_entry_tier'] for r in rows}) == 1, eid
counts = Counter(rows[0]['whole_entry_tier'] or 'partial only' for rows in by_id.values())
assert counts == Counter({'d': 45, 'partial only': 2}), counts
assert len({r['statement_label'] for r in entries}) == 13
write_tsv(OUT/(PREFIX+'_ENTRY_MAP.tsv'), entries)
write_tsv(OUT/(PREFIX+'_SOURCES.tsv'), sources)
for path, expected in frozen.items():
    assert sha(OUT/path) == expected, (path, 'frozen dependency changed during recording')

receipt = {
    'who': WHO, 'recorded_at': NOW,
    'scope': 'bounded human-source placement only; no adjudication',
    'review_sha256': review_sha,
    'entry_map_sha256': sha(OUT/(PREFIX+'_ENTRY_MAP.tsv')),
    'source_map_sha256': sha(OUT/(PREFIX+'_SOURCES.tsv')),
    'recording_script_sha256': sha(Path(__file__)),
    'source_registration_cache_sha256': sha(cache_path),
    'registered_records': len(entries),
    'unique_registered_inventory_ids': len(by_id),
    'labels': len(placement),
    'whole_entry_tiers_by_unique_id': dict(counts),
    'whole_entry_tiers_by_record': dict(Counter(r['whole_entry_tier'] or 'partial only' for r in entries)),
    'human_component_source_records': len(sources),
    'human_component_tiers': dict(Counter(s['component_tier'] for s in sources)),
    'source_kinds': dict(Counter(r['source_kind'] for r in entries)),
    'all_ids_exist_in_current_inventory': True,
    'frozen_dependencies_sha256': frozen,
    'current_versions': target_receipt['version_files'],
    'partial_only_ids': sorted(eid for eid, rows in by_id.items() if not rows[0]['whole_entry_tier']),
    'new_contextual_ids': sorted({cache[i]['row_id'] for i in [8069, 11266, 11798, 12056]}),
    'contextual_scope': 'The actual remarks attribute automatic-order theory to Palais–Terng and Epstein–Thurston through KMS; they do not state an automatic-order theorem for schemes. The original two papers were not freshly read.',
    'fresh_reads_after_frozen_target': [
        'KMS Sections 14.1–14.12 full displayed proofs',
        'Katsylo–Timashev Section 1.1',
        'Demazure SGA 3 I Sections 2.3, 4.2–4.3, 4.7.1–4.7.4; corrected 2024 inverse-action remark and representation/grading passage',
        'Stacks 0FMH full displayed proof, including disclosed omitted exactness check',
        'Stacks 01XT full statement and proof',
        'Stacks 01TP full definition',
        'Stacks 01S7 full statement and proof',
    ],
    'searches': [
        {'query': '"natural bundles" "arbitrary base" algebraic',
         'outcome': 'AI-authored Hexagon/aiXiv current work appeared; not human provenance.'},
        {'query': '"natural bundles" "finite type" "formal" Cliff',
         'outcome': 'Read human Cliff source at exact cited scope; no inspected whole arbitrary-base theorem located.'},
        {'query': '"quasi-coherent" "weight" "natural bundles"',
         'outcome': 'Current AI-authored work appeared; no inspected whole infinite-rank arbitrary-base human theorem located.'},
    ],
    'source_search_limit': 'No exhaustive novelty or priority conclusion; whole composite formulations assigned d, not c.',
    'original_credits_preserved': 'GPT-6 Astra mathematical text; Claude Fable 5.2 effort max abstract/opening; earlier Claude Opus 5.5 effort max checks as recorded by manuscript. No human expert review claimed.',
    'root_visual_reader_preserved': True,
    'no_inventory_edit': True,
    'no_adjudication_edit': True,
    'no_printed_chapter_edit': True,
    'no_frozen_file_modified': True,
}
(OUT/(PREFIX+'_RECEIPT.json')).write_text(
    json.dumps(receipt, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({
    'review_sha256': review_sha, 'records': len(entries),
    'ids': len(by_id), 'tiers': dict(counts),
    'human_sources': len(sources), 'entry_map_sha256': receipt['entry_map_sha256'],
    'source_map_sha256': receipt['source_map_sha256'],
}, ensure_ascii=False, indent=2))
