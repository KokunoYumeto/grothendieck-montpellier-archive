#!/usr/bin/env python3
"""Statement-specific human placement for checked nerve entries, no adjudication."""
import csv,hashlib,json
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
B=Path('SERIES_BOOK_I/TOME_I_A');R=B/'records';NOW=datetime.now(timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources'
def read_tsv(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def write_tsv(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
access={r['source_key']:r for r in read_tsv(R/'SOURCE_ACCESS.tsv')}
new=json.loads((R/'NERVE_DEFECTS_SOURCE_ACCESS_ADDENDUM.json').read_text())
meta=new['component_metadata']
keys=[
 'IllusieII-good-module-adjoints','IllusieII-one-sided-adjunctions','IllusieII-standard-resolutions',
 *meta.keys()
]
catalog={}
fulls={
 'nerve-root-Segal1968':'Graeme Segal, Classifying spaces and spectral sequences, Publications Mathématiques de l’IHÉS 34 (1968), 105–112, DOI 10.1007/BF02684591.',
 'nerve-root-Groth2013':'Moritz Groth, Derivators, pointed derivators and stable derivators, Algebraic & Geometric Topology 13 (2013), 313–374, DOI 10.2140/agt.2013.13.313.',
 'nerve-root-GPS2014':'Moritz Groth, Kate Ponto and Michael Shulman, Mayer–Vietoris sequences in stable derivators, Homology, Homotopy and Applications 16(1) (2014), 265–294; inspected arXiv:1306.2072v2; DOI 10.4310/HHA.2014.v16.n1.a15.',
 'nerve-root-Maltsiniotis2011':'Georges Maltsiniotis, Carrés exacts homotopiques, et dérivateurs, Cahiers de Topologie et Géométrie Différentielle Catégoriques 53(1) (2012), 3–63; inspected arXiv:1101.4144v1.',
 'Chakhvashvili2025-nerve-comparison':'Gaga Chakhvashvili, Beck–Chevalley Conditions in Simplicial Sets, arXiv:2507.15341v3, 30 July 2025.'
}
for k in keys:
    a=access[k];m=meta.get(k,{})
    if k in fulls:bib=fulls[k]
    elif 'Illusie' in k:
        bib='Luc Illusie, Complexe cotangent et déformations II, Lecture Notes in Mathematics 283, Springer, 1972, Chapter VI, Cohomologie de diagrammes, pp.1–179, DOI 10.1007/BFb0059574.'
        if 'errata' in k:bib='Luc Illusie, Errata, Complexe cotangent et déformations II, one-page author-hosted sheet, undated; accessed 10 December 2026.'
    elif 'Hatcher' in k:bib='Allen Hatcher, Algebraic Topology, Cambridge University Press, 2002; open author edition https://pi.math.cornell.edu/~hatcher/AT/AT.pdf.'
    else:bib='The Stacks Project Authors, The Stacks Project, open project text, accessed 10 December 2026; '+a['locator']+'.'
    catalog[k]={'full_bibliography':bib,'locator':a['locator'],'component_access_tier':m.get('tier','b'),
                'actual_reader':a['who'],'actual_reading_time':a['checked_at'],'scope_actually_read':a['scope_read'],
                'access':a['access'],'edition_and_dependency_boundary':a['edition_caveat'],
                'path_or_url':a['path_or_url'],'local_sha256':a['sha256'],
                'primary_url':m.get('primary_url','https://doi.org/10.1007/BFb0059574'),
                'receipt':m.get('reading_receipt','records/SOURCE_ACCESS.tsv')}

I='IllusieII-induced-assertion-nerve'
F='IllusieII-derived-left-adjoints-nerve'
O='IllusieII-one-sided-adjunctions'
S='IllusieII-standard-resolutions'
BARS='nerve-root-Stacks08PG'
SEG='nerve-root-Segal1968'
MOORE='nerve-root-Hatcher2002Moore'
CHAIN='Hatcher-chain-comparison-nerve'
MV='Hatcher-Mayer-Vietoris-nerve'
HEP='Hatcher-cofibration-nerve'
GPS='nerve-root-GPS2014'
MAL='nerve-root-Maltsiniotis2011'
GROTH='nerve-root-Groth2013'
KP='nerve-root-Stacks09KP'
PROJ='Stacks-K-projective-nerve'
FLAT='Stacks-K-flat-nerve'

# Each family receives its own reason and its own actual method, not a citation-presence default.
plans={
 'th-realize':{
 'roles':{I:'corrects: the two overbroad induced-nerve conclusions',F:'uses: derived standard-bar computation',BARS:'uses: category chains and derived colimits',SEG:'uses: carrier natural transformation gives a nerve homotopy',HEP:'uses: collapse and attachment homotopy',MOORE:'uses: finite simplicial models for the torsion corollary',GPS:'comparison: unrestricted exact-square criteria do not impose the required simplicial constraints'},
 'reason':'No inspected human proof states realization of every double suspension in a good one-sided simplicial topos with the specified two comparison maps and preservation properties. Illusie supplies the derived method and the stronger comparison being corrected; the constrained sheet construction is an explicit additional assembly.',
 'method':r'Build the simplicial quotient and its stars; compute the bar by Illusie/Stacks; identify labelled simplex carriers using Segal; collapse the auxiliary edges and attach the sheets using Hatcher to obtain $\Sigma^2|L|$. Check all adjoints and the second fold separately.',
 'search':'Input realization and predecessor credits; held Illusie VI6.6 and VI8.3; Hatcher Moore/simplicial models; open searches “induced nerve double suspension” and “simplicial topos one-sided nerve”; published exact-square criteria compared. No whole constrained theorem found.'
 },
 'cor-torsion':{
 'roles':{MOORE:'uses: finite Moore spaces and finite simplicial replacements',CHAIN:'uses: finite chain homology and finite generation',HEP:'uses: suspension/collapse homotopy'},
 'reason':'Hatcher states the Moore-space and finite-model inputs, but not their realization as the particular induced-nerve defect with simultaneous rational and mod-p comparison behavior. The statement combines that human construction with the checked sheet realization and an explicit two-term tensor calculation.',
 'method':r'Realize the free and finite cyclic summands in a finite Moore model in degree $j-2$, apply double suspension in the sheet construction, and tensor the cyclic two-term complex with $\mathbb Q$ and $\mathbb F_p$. Positivity of $m$ is indispensable in the torsion clause.',
 'search':'Input corollary and complete v1/current diff; Hatcher Example2.40 and Theorem2C.5 read by named root; exact constrained-realization search above. The original finite-model input is credited to Hatcher, not to the AI construction.'
 },
 'th-global':{
 'roles':{BARS:'uses: the augmentation of a category-chain complex',I:'corrects: unrestricted induced comparison under one-sidedness',MV:'uses: homology of sheets glued along a common boundary',CHAIN:'uses: simplicial homology and finite generation',GPS:'comparison: global exactness is stronger than a chosen rational pointwise test',MAL:'comparison: ordinary and homotopy exact squares'},
 'reason':'The inspected human exactness criteria do not give the specific facet-inclusion equivalence for these quotient-star simplicial objects. The missing-face witness and its multiplicity are checked deductions from the concrete sheet formula.',
 'method':r'Containing $\{1,\ldots,N\}$ forces a single prefix at every surviving word and contracts the bar. Otherwise use an inclusion-minimal missing $J$ to obtain $\min J$ spheres of degree $|J|-1$, detected rationally.',
 'search':'Compared the exact quotient-star facet statement with inherited credits, Illusie and primary Groth–Ponto–Shulman/Maltsiniotis criteria. Searched “one-sided topoi nerve” and “induced nerve double suspension”; no whole facet criterion found.'
 },
 'lem-bar':{
 'roles':{F:'uses: bounded-above derived standard resolution',S:'uses: induced simplicial resolution and evaluation splitting',BARS:'uses: covariant category bar via opposite indexing',KP:'uses: arbitrary semifree resolutions',PROJ:'uses: homotopical projectivity',FLAT:'uses: homotopical flatness',GROTH:'comparison: diagram model and Kan-adjunction foundations'},
 'reason':'Illusie VI6.6.2 directly supplies the bounded-above standard-bar component. The current presheaf statement also identifies the exact coefficient diagram and permits arbitrary unbounded coefficient complexes, a scope not stated in that human proposition. These additional comparisons are proved explicitly.',
 'method':r'Use exact induction and evaluation to identify the bar and its initial coefficient. Resolve the constant diagram by a bounded-above projective complex $P$ and the coefficient by a semifree complex $U$; the tensor-Hom identity makes $P\otimes U$ homotopically projective and yields the unbounded derived tensor.',
 'search':'Held Illusie VI6.1,6.6,8.3; Stacks08PG,09KP,09KM,0BYZ; exact model-structure passages in Groth2013. Whole-statement search distinguishes the arbitrary-unbounded presheaf formula from the bounded-above ringed-topos theorem.'
 },
 'lem-stars':{
 'roles':{'IllusieII-good-module-adjoints':'uses: module left-adjoint formalism',O:'uses: canonical mate convention',F:'uses: explicit Kan left-adjoint coefficient formula'},
 'reason':'The whole lemma packages a particular terminal/discrete comma computation, pointwise flatness, the canonical first square and injective preservation. These are standard categorical deductions, but no inspected human text states this entire pointed-star package.',
 'method':r'The comma at $*$ has a terminal object; every other comma is discrete. This gives exact sums, proves flat preservation objectwise, and computes the first mate. Evaluation at $*$ is an exact left adjoint to the constant diagram, giving injective preservation.',
 'search':'Input lemma and held Illusie module adjoints read; searches “pointed stars Kan” and “pointed star left Kan extension” found no exact whole lemma. This is an elementary assembly, not a novelty claim.'
 },
 'prop-sheets':{
 'roles':{F:'uses: standard derived-bar construction',BARS:'uses: category-chain interpretation',SEG:'uses: carrier homotopy',CHAIN:'uses: simplicial chain realization',I:'corrects: the induced comparison can have a nontrivial augmentation kernel'},
 'reason':'No inspected human source states the prefix-indexed sheet formula for this quotient-star object. It is an explicit identification of an instance of the human category-bar formalism, with the coefficient and gluing maps individually checked.',
 'method':r'Enumerate prefixes $a\leq j_0$ at each surviving face, keep distinct labels before they enter $D$, identify the category of elements with labelled simplex carriers, and read the second comparison as the fold of $j_0+1$ summands.',
 'search':'Input definitions and all proof maps compared with Illusie standard resolutions, Stacks08PG and Segal2.1. Constrained induced-nerve and double-suspension searches did not locate this sheet formula in a human work.'
 },
 'prop-floor':{
 'roles':{MV:'uses: terminal-tail Mayer–Vietoris injection',CHAIN:'uses: finite simplicial homology groups',MOORE:'uses: converse finite torsion realization',HEP:'uses: the double suspension construction'},
 'reason':'The degree-at-least-three floor is a statement about this constrained family, not a general homotopy-exactness criterion. The inspected human sources provide homology tools and realization inputs, but not the terminal-tail argument or the resulting classification of pointwise defects.',
 'method':r'Collapse the initial sheet, sum shifted reduced homology of terminal restrictions, and choose a minimal tail with nonzero $H_1$. Mayer–Vietoris makes that group free, contradicting rational invisibility. Finite generation leaves finite torsion in degrees at least $3$; Moore models give the converse.',
 'search':'The exact finite-poset-point quantifier and rational floor were compared with Hatcher, the sheet proof and the general factorization-category criteria. Searches for one-sided induced nerves and double suspensions found no whole classification. The finite-poset point argument is supplied explicitly.'
 },
 'ex-sphere':{
 'roles':{I:'corrects: both induced-nerve conclusions',F:'uses: the derived bar',BARS:'uses: category homology',SEG:'uses: carrier homotopy',MV:'uses: two simplices glued along a boundary',CHAIN:'uses: integral simplicial chains'},
 'reason':'The homology of a sphere and its chain model are classical. The whole assertion additionally exhibits that homology as the designated induced-nerve failure while proving the remaining simplicial constraints; no inspected human source states that compound example.',
 'method':r'For the designated face the coefficient construction gives two $d$-simplices glued along their full boundary. Other degree-$d$ faces have one prefix. Use the canonical bar augmentation and compute the second fold, retaining integral primitivity when $d=2$.',
 'search':'Exact predecessor sphere family and current example read; Illusie VI8.3.3 is the precise corrected assertion. Hatcher and category-bar sources cover the homology methods, not the constrained topos example.'
 },
 'prop-const':{
 'roles':{O:'uses: canonical first and second mates',F:'uses: comma-colimit expression for the left Kan map',GPS:'comparison: coefficient-sensitive exactness',MAL:'comparison: exact-square and factorization conditions',I:'corrects: second induced comparison need not follow from one-sidedness'},
 'reason':'General exact-square criteria distinguish coefficient systems, but none of the inspected human texts gives this three-cell simplicial example with every constant test passing. The seven-object comma and all-degree zigzag are the extra construction.',
 'method':r'Attach $x,y,z$ with boundary $(d_iy)=(x,x,*,*)$ and both simplicially closed relation families. Every comma is connected by a first-face-preserving zigzag. The nonconstant coefficient has two independent nonzero components, giving $\mathbb Z^2\to\mathbb Z$.',
 'search':'Exact current and predecessor cells, all required index/integration variants, Illusie and primary exact-square criteria inspected. Whole one-sided/nonconstant comparison searches did not locate this explicit witness. Both relation-deletion controls were freshly computed.'
 },
 'prop-slice':{
 'roles':{O:'uses: full adjunction conjugacy and localization example VI8.2.1.4',SEG:'comparison: the classical nerve characterization at the start of Section2',I:'comparison: slice objects form a rigid subclass in which the missing square is forced'},
 'reason':'The Segal nerve criterion and pullback behavior of slices are classical. The exact equivalence between Illusie’s one-sided condition on an internal simplicial object’s slices and all its Segal isomorphisms is an assembly of these formal statements; no inspected human passage states the full equivalence in this notation and scope.',
 'method':r'Compute the full conjugate as $E\times_BA\to E\times_DC$ and test $E=B$. The recovered object square gives the last-edge factorization of the Segal map. The same Segal maps imply the first-edge factorization and hence the other mate.',
 'search':'Illusie VI8.2.1.4 and 8.2.2, the held slice conventions and the primary Segal nerve discussion compared. The argument is internal to a topos and does not assume enough points.'
 },
 'prop-fork':{
 'roles':{F:'comparison: derived adjoints require the actual adapted class',S:'uses: specified first-total standard bar',GROTH:'comparison: ordinary diagram left adjoints and projectives',KP:'uses: resolutions for derived tensor'},
 'reason':'The inspected human sources provide derived adjoints, standard resolutions and tensor products. They do not state the whole fork example that separates the specified first-total bar from the genuine derived left adjoint, including its oriented comparison map.',
 'method':r'Resolve $E(V)$ by the two-row complex of central-induced and leaf projectives. The left adjoint produces a fold with kernel $z\mapsto(-z,z)$, hence $(k\otimes_A^LV)[1]$. Normalize the given bar separately and use second-leaf projection to get coefficient $+1$.',
 'search':'Input current augmented-algebra statement and predecessor polynomial-ring specialization compared; exact Illusie standard/derived constructions and Groth diagram adjunctions read. No whole explicit fork comparison found in those sources or targeted induced-adjoint searches.'
 },
 'proposition-derived-decalage':{
 'roles':{F:'rests_on: Illusie Proposition VI6.6.2 is the direct derived-existence and standard-bar theorem',S:'uses: standard induced resolution',O:'uses: induced action and canonical comparison','Stacks-adapted-resolutions-nerve':'uses: enough bounded-above resolutions','Stacks-derived-computing-class-nerve':'uses: computing-class criterion','Stacks-flat-kernels-nerve':'uses: descending flat-cycle induction','Stacks-split-standard-nerve':'uses: split bar of induced inputs',I:'corrects: the bar formula does not force its augmentation to be a quasi-isomorphism'},
 'reason':'The existence and standard-bar part is Illusie’s VI6.6.2, tier (b), and leads with that attribution. The exact whole corrected proposition also expands the category coefficients/signs and identifies the augmentation with the first nerve without Illusie VI8.3.3’s invalid automatic invertibility. That complete corrected form is an assembly.',
 'method':r'Specialize VI6.6.2 to décalage, with cartesian coefficients making transition pullbacks exact and flat-preserving. The source-aware adapted-class proof reproduces that human method with explicit flat cycles and finite diagonals; the underived calculation identifies the bar augmentation.',
 'search':'The original index credits 05T7/06XN; inspected those and the held human library. Fresh direct reading found Illusie VI6.6.1–6.6.2.1 pp70–74 and VI8.3.3 p98. The stronger assertion is explicitly corrected, and the valid bounded-above theorem receives its human author.'
 },
 'example-derived-integral-sphere':{
 'roles':{CHAIN:'uses: simplicial homology equals singular homology',MV:'uses: the signed Mayer–Vietoris connecting map',SEG:'uses: category/face-poset homotopy'},
 'reason':'Sphere homology and subdivision are classical human mathematics. This entry asks for an explicit opposite-face-poset complex, integral Smith data and fixed signs; the inspected human statements do not tabulate that whole certificate. The fresh finite calculation is an assembly of those methods, not a new homology theorem.',
 'method':r'Enumerate the $8,18,12$ strict chains, form integral incidence matrices and compute saturated images. For the required orientations $\partial U_i=-c$, $z=U_0-U_1$ is primitive, the connecting image is $-c$, and subdivision sends $T_0-T_1$ to $-z$.',
 'search':'Literal required certificate compared with Hatcher2.27 and the Mayer–Vietoris sign derivation; Segal carrier homotopy supplies the category interpretation. No human text was found printing these exact matrices and orientation choices.'
 }
}
aliases={
 'theorem-star':'ex-sphere','lemma-derived-stars':'lem-stars',
 'theorem-restricted':'prop-const','theorem-localization':'prop-slice',
 'proposition-derived-fork':'prop-fork'
}
def placement(label,scope,eid=''):
    p=plans[aliases.get(label,label)]
    # The earlier star lemma has only the Kan and flatness clauses, not the whole current simplicial package.
    reason=p['reason'];method=p['method']
    if label=='lemma-derived-stars':
        reason='The terminal/discrete comma formula and objectwise tensor criterion are standard consequences of the human left-Kan formalism. No inspected human text states this exact pointed-star module formula together with its flat-preservation clause; it is credited as an elementary assembly.'
        method=r'The terminal comma gives $V(*)$ and the discrete fibre gives $\bigoplus_{f(a)=b}V(a)$. Its structure map is the sum of the original maps to $V(*)$; pointwise tensor shows flat preservation. No extra current simplicial-goodness conclusion is imported into this older lemma.'
    if label=='proposition-derived-fork':
        method=r'For the predecessor $k$ a field and $A=k[t]$, use its explicit free fork resolution to obtain $k[2]\oplus k[1]\to k[1]$ with positive projection. The integration variant’s visible exact quotient sequence also suffices for that displayed resolution. This is distinct from the current arbitrary augmented field-algebra theorem.'
    if label=='theorem-star':
        method+=r' The older theorem also checks the constant degree-zero diagram, the degree-$-d$ skyscraper at the designated face, the field version, failure of two-sidedness, and the nonlocalization count.'
    comp={}
    for k,role in p['roles'].items():
        c=catalog[k]
        comp[k]={'tier':c['component_access_tier'],'role':role,'full_source':c['full_bibliography'],
                 'locator':c['locator'],'actual_reader':c['actual_reader'],
                 'read_scope':c['scope_actually_read'],'access_boundary':c['edition_and_dependency_boundary']}
    fault='The literal old m=0 clause is false. Tier (d) describes the valid realization and explicitly corrected positive-modulus consequence; it is not approval of the uncorrected sentence.' if eid=='PAPER:ffae1b8a2c78:cor-torsion' else ''
    return {'whole_entry_tier':'d','placement_status':'statement-specific source placement; mathematical adjudication remains with root; no printed admission',
            'checked_statement_scope_latex':scope,'human_source_keys':'; '.join(p['roles']),
            'human_sources_full':js({k:catalog[k]['full_bibliography'] for k in p['roles']}),
            'human_exact_locations':js({k:catalog[k]['locator'] for k in p['roles']}),
            'human_component_tiers_roles_and_readers':js(comp),
            'whole_entry_tier_reason':reason,'human_methods_and_assembly_latex':method,
            'whole_statement_search':p['search'],'literal_fault_boundary':fault,
            'AI_credit':'Earlier AI manuscript and its inherited checks remain credited as nonhuman work. Present source-aware comparison and fresh finite certificates: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources. Root reconstruction/check scopes remain separately frozen. No priority certificate.',
            'human_expert_review':'none recorded','formal_proof_replay':'none recorded',
            'who':WHO,'placed_at':NOW}

required=[]
for r in read_tsv(R/'NERVE_DEFECTS_ENTRY_CHECKS.tsv'):
    required.append({**r,**placement(r['label'],r['checked_scope_latex'],r['inventory_id'])})
current=[]
for r in read_tsv(R/'NERVE_DEFECTS_CURRENT_STATEMENT_CHECKS.tsv'):
    current.append({**r,**placement(r['label'],r['checked_scope_latex'])})
assert len(required)==28 and len(current)==11
write_tsv(R/'HUMAN_NERVE_DEFECTS_ENTRY_MAP.tsv',required)
write_tsv(R/'HUMAN_NERVE_DEFECTS_CURRENT_STATEMENT_MAP.tsv',current)
(R/'HUMAN_NERVE_DEFECTS_SOURCE_CATALOG.json').write_text(json.dumps({
    'recorded_at':NOW,'recorder':WHO,'sources':catalog,
    'nearest_comparison_only':['nerve-root-GPS2014','nerve-root-Maltsiniotis2011','Chakhvashvili2025-nerve-comparison'],
    'proof_reading_boundary':'Actual named readers and exact scopes are retained; source-access tiers do not approve whole entries or all dependencies.',
},indent=2,ensure_ascii=False)+'\n')
lines=[
 '# Human placement of checked induced-nerve entries','',
 '**28 unique required entries and 11 distinct current assertions have statement-specific source maps.** All whole-entry placements in this packet are tier (d), with human components separately in (a) or (b). There are no tier-(c) entries. One literal old corollary is false before its recorded positive-modulus correction; no source tier certifies that uncorrected sentence.','',
 'This is a source-placement record, not an inventory decision or chapter admission. The older sphere, detailed certificate and bounded-above ringed-topos entries have been compared on their own scope; current automatic crosswalks are not treated as identities.','',
 '## Exact human antecedent and correction','',
 'Illusie, *Complexe cotangent et déformations II*, VI6.6.2 pp.72–73 gives the derived-existence and standard-bar theorem. VI8.3.3 p.98 gives the overbroad induced-nerve assertion corrected by the examples. Both are credited by exact location; the inherited “historical only” description is superseded. The detailed [source addendum](NERVE_DEFECTS_HUMAN_SOURCE_ADDENDUM.md) records the mathematics and the reading boundary.','',
 'The held corrected and diplomatic transcriptions agree at VI8.3.3, but no new original-print collation is claimed. The root’s GPS title correction is preserved as a receipt revision; it was not a manuscript citation error.','',
 '## Current assertions','',
 '| Label | Tier | Checked scope | Human theorem or method and additional assembly |','|---|---|---|---|'
]
for r in current:
    # In Markdown tables an escaped pipe is needed even inside a math span.
    vals=[r['label'],'(d)',r['checked_statement_scope_latex'],r['human_methods_and_assembly_latex']]
    lines.append('| '+' | '.join(v.replace('|',r'\|') for v in vals)+' |')
lines+=['','## Required entries and version boundaries','',
 '| Required ID | Exact scope family | Tier | Literal fault or boundary |','|---|---|---|---|']
for r in required:
    boundary=r['literal_fault_boundary'] or r['variant_fault'] or r['version_boundary'] or 'Exact current assertion; not inferred from a crosswalk.'
    lines.append('| '+' | '.join([r['inventory_id'],r['label'],'(d)',boundary.replace('|',r'\|')])+' |')
lines+=['','## Why these are assemblies','']
for label,p in plans.items():
    lines+=['### '+label,'',p['reason'],'',p['method'],'',
            '**Whole-statement search:** '+p['search'],'']
lines+=['## Source access and provenance limits','',
 'The source catalog gives the full human bibliographic strings, exact locators, access tiers, actual readers, local hashes where available, and the limits of each inspection. Seven actual readings belong to the root and retain that identity. Earlier AI mathematics is carried separately from human provenance. No entry relies on an AI course page as its human source.','',
 'No tier-(c) entry is stated in a human text held or accessible, because this packet contains no tier-(c) entry. This local count does not complete the whole-volume census. The constrained examples are not labelled new; the search is bounded by the recorded places.','',
 'No inventory or adjudication file was edited. No frozen mathematical review was changed.']
(R/'HUMAN_NERVE_DEFECTS_ENTRY_MAP.md').write_text('\n'.join(lines)+'\n')
files=[
 R/'HUMAN_NERVE_DEFECTS_ENTRY_MAP.tsv',R/'HUMAN_NERVE_DEFECTS_CURRENT_STATEMENT_MAP.tsv',
 R/'HUMAN_NERVE_DEFECTS_SOURCE_CATALOG.json',R/'HUMAN_NERVE_DEFECTS_ENTRY_MAP.md',
 R/'NERVE_DEFECTS_HUMAN_SOURCE_ADDENDUM.md',R/'NERVE_DEFECTS_SOURCE_ACCESS_ADDENDUM.json']
receipt={'frozen_at':NOW,'who':WHO,'required_count':28,'current_statement_count':11,
         'required_whole_entry_tiers':dict(Counter(r['whole_entry_tier'] for r in required)),
         'current_whole_entry_tiers':dict(Counter(r['whole_entry_tier'] for r in current)),
         'source_catalog_entries':len(catalog),'literal_false_variant_separately_recorded':1,
         'frozen_mathematical_review_sha256':sha(R/'independent/NERVE_DEFECTS_REVIEW_BY_SOURCES.md'),
         'files':{str(p.relative_to(B)):sha(p) for p in files},'inventory_unchanged_by_this_script':True}
(R/'HUMAN_NERVE_DEFECTS_PLACEMENT_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(js({'required':28,'current':11,'tiers':receipt['required_whole_entry_tiers'],'catalog':len(catalog)}))
