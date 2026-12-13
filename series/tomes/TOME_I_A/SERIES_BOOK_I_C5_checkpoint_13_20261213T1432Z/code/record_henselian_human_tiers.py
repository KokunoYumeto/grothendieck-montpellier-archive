"""Write exact, review-scoped human placement without changing adopted evidence."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

W=Path('/workspace/scratch/318630248380')
R=W/'SERIES_BOOK_I/TOME_I_A'
D=R/'records'
stamp=datetime.now(timezone.utc).isoformat()
worker='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/inventory_continue'

# The human statement is paraphrased; the access boundary is inherited from
# the exact source receipts, not inferred from a citation in the AI paper.
meta={
 'theorem-noetherian-henselian-comparison':{
  'tier':'d','title':'Finite-type henselian comparison',
  'human':'Pippi Theorem 3 treats a proper scheme over a Noetherian ring and a henselian couple. HHW Corollary 2.34(1) treats a proper scheme over a henselian ring pair and torsion sheaves of spaces. Neither inspected theorem has only separated finite type as its geometric hypothesis.',
  'where':'Pippi, arXiv:1710.01908v1, Theorem 3 p.10; Lemmas 7–8 pp.7–10. Haine–Holzschuh–Wolf, published 2024, Definition 1.9 p.7, Corollaries 2.31 p.23 and 2.34 p.24. Stacks 0F41 and 0A0B.',
  'components':['PIPPI','HHW','ST0F41','ST0A0B','ST0A02','ST0AGU','ST0AGV','ST03SA','ST04FX'],
  'assembly':'Factor through the henselization, prove horizontal properness by compactification and local curve avoidance, and glue the horizontal proper part to the vertical closed-fibre part. This assembled argument is credited to the preceding AI manuscript and this run’s reconstruction/check, not offered as human provenance or labelled new.',
  'whole':'No inspected human text was found to state this entire finite-type classification. The older indexed abelian henselian-base consequence and stronger paper statement are distinguished.',
  'search':'A-search; inspected Pippi, HHW, Stacks compactification/connectedness and related proper-part lemma 0CT9; exact closed-points/properness web searches. B-search supplies complementary counterexample placement.'},
 'proposition-horizontal-properness':{
  'tier':'d','title':'Horizontal properness',
  'human':'Nagata compactification gives a proper compactification. Stacks 0A0B gives the connectedness of the closed fibre in the proper henselian setting. Stacks 0CT9 instead assumes a proper clopen part of the closed fibre and lifts it to a proper clopen part; it does not assert the present all-closed-points criterion.',
  'where':'Stacks Theorem 38.33.8 (0F41); Lemma 59.91.1 (0A0B); comparison only: Lemma 37.53.9 (0CT9).',
  'components':['ST0F41','ST0A0B','ST00KQ','ST0BBZ','ST00KV'],
  'assembly':'Apply the standard local curve argument at a boundary point; its isolated closed-fibre point and proper henselian connectedness remove the boundary. Only local dimension one is used.',
  'whole':'No inspected human theorem covers the whole horizontal statement at these hypotheses. The compactification and connectedness theorems retain their human credit.',
  'search':'A-search; exact henselian closed-points/properness queries; Stacks 0CT9 inspected as a nearby statement.'},
 'lemma-local-curve-avoidance':{
  'tier':'d','title':'A local curve avoiding an equation',
  'human':r'The parameter and height theorems give the standard construction. Artin–Tate, EGA \(0_{\mathrm{IV}}\) 16.3.3, states that a Noetherian domain whose fraction field is a single principal localization is semilocal of dimension at most \(1\). It also gives the desired curve after taking a prime maximal among those avoiding the equation.',
  'where':'Stacks Proposition 10.60.9 (00KQ), Lemmas 10.60.12 (0BBZ) and 10.60.11 (00KV). Artin–Tate in EGA IV, first part, preliminary chapter, Corollary 16.3.3, p.29 (original PDF page 28).',
  'components':['ST00KQ','ST0BBZ','ST00KV','EGA_ARTIN_TATE'],
  'assembly':r'Choose \(\mathfrak p\) maximal among primes avoiding \(h\). Every nonzero prime of \(B/\mathfrak p\) then contains \(h\); Artin–Tate gives dimension at most \(1\), and the nonzero nonunit \(h\) gives equality and the radical assertion. The frozen induction and manuscript parameter proof are also standard derivations.',
  'whole':'No independently authenticated human text with this entire three-clause statement was located in the bounded search. This elementary consequence is standard mathematics, with no novelty claim.',
  'search':'A-search; attached EGA preliminary dimension text and original p.29; Stacks dimension and applications sections; exact one-dimensional quotient/avoidance queries. The agent-written O’Desky catalogue was excluded as human provenance.'},
 'corollary-closed-point-criterion':{
  'tier':'d','title':'Closed-point criterion',
  'human':'Stacks 0A0C supplies all-set-sheaf sections for proper schemes over henselian pairs. Stacks 04FX computes closed-immersion direct-image stalks. Neither states the equivalence for separated finite-type schemes without properness.',
  'where':'Stacks Lemmas 59.91.2 (0A0C) and 59.46.3 (04FX); HHW Corollary 2.34 p.24 for the proper component.',
  'components':['ST0A0C','ST04FX','HHW'],
  'assembly':'Combine the horizontal classification with the complement-open subterminal test and the direct image of a two-element abelian sheaf from a closed point.',
  'whole':'No inspected human theorem was found for the whole three-way equivalence at the exact finite-type scope.',
  'search':'A-search; proper comparison and closed-point/properness literature comparisons.'},
 'corollary-flat-local-properness':{
  'tier':'d','title':'Flat local properness',
  'human':'Flat going down says a prime below the contracted prime can be lifted below a given prime. It makes source generic points map to minimal base primes. Proper henselian comparison begins with properness and therefore does not by itself supply this properness criterion.',
  'where':'Stacks Lemma 10.39.19 (00HS); main-A horizontal derivation; HHW Corollary 2.34 p.24 for the resulting comparison.',
  'components':['ST00HS','ST0F41','ST0A0B','HHW'],
  'assembly':'Positive base dimension and flat going down exclude vertical irreducible components; the horizontal reduction has the whole underlying space, and properness follows. The DVR comparison clause without flatness is the general comparison theorem, not the flat properness assertion.',
  'whole':'No inspected human theorem was located for the whole stated flat-local criterion together with its broader DVR comparison clause.',
  'search':'A-search; henselian closed-points/properness searches and the exact Stacks flat-going-down lookup.'},
 'proposition-proper-henselian-comparison':{
  'tier':'a','title':'Proper comparison over a henselian ring pair',
  'human':r'HHW Corollary 2.34(1), with its Notation 2.33, asserts section-space equivalence for every torsion sheaf of spaces on a proper scheme over an arbitrary henselian ring pair. All set sheaves and \(K(\mathcal F,q)\) for torsion abelian \(\mathcal F\) lie in its Definition 1.9 class, by Stacks 03SA and preservation of filtered colimits by the Eilenberg–Mac Lane construction. Thus this one human theorem covers both clauses.',
  'where':'Haine–Holzschuh–Wolf, Nonabelian basechange theorems and étale homotopy theory, Journal of Topology 17(4) (2024), e70009, Definition 1.9 p.7; Notation 2.33, Corollary 2.34(1) and proof p.24. Stacks Lemma 59.73.2(1)–(2) (03SA); independently, Lemma 59.91.2 (0A0C) for all sets.',
  'components':['HHW','ST03SA','ST0A0C'],
  'assembly':'Only specialization and explicit identification of the coefficient class are required. The arbitrary torsion coefficient need not have a common annihilator. Human theorem credit is HHW, with the classical Gabber input named as their cited antecedent.',
  'whole':'Yes: the entire entry is a specialization of the inspected open HHW theorem. Its printed proof cites Gabber; the original Gabber proof was not inspected and must not be represented as directly read.',
  'search':'Input credit matched to published HHW version, then checked against Definition 1.9 and Stacks 03SA. Open author PDF takes precedence over the paywalled original Gabber source.'},
 'proposition-pippi-proper-pair':{
  'tier':'a','title':'Pippi’s proper-pair theorem',
  'human':'Pippi Theorem 3 states that a henselian couple proper over a Noetherian ring, with the indicated closed fibre, satisfies the torsion comparison conditions for all primes and all degrees. Pippi Corollary 1 makes the map proper over the henselization. The original ring pair is not assumed henselian.',
  'where':'Pippi, Proper base change over henselian pairs, arXiv:1710.01908v1 (2017), Theorem 3 and Corollary 1 p.10; Lemma 7 pp.7–8, Lemma 8 pp.8–10, Remark 3 p.3. SGA 4 XII Proposition 6.5 and Remarks 6.13 identify the referenced comparison conditions.',
  'components':['PIPPI','HALL_RYDH','HHW'],
  'assembly':r'Translate the finite-base-change clopen definition of a henselian couple to \((H_0)\). The older proof directly cites Pippi; the current proof expands Corollary 1 followed by HHW. Both are faithful uses of the human theorem.',
  'whole':'Yes: Pippi Theorem 3 covers the entry. Its printed cross-reference says Remarks 6.13 although the numbered conditions are those recalled from Proposition 6.5; this locator slip does not change the asserted comparison.',
  'search':'Input citation and exact original arXiv statement/proof read; Hall–Rydh Proposition 5.4 and Definition 5.5 checked for the terminology translation.'},
 'theorem-torsion-comparison-counterexample':{
  'tier':'d','title':'Failure for general henselian scheme pairs',
  'human':'Nagata gives the corrected primary normal-domain construction. Grothendieck asks the degree-zero-to-torsion question; EGA IV 18.5.16(i) and Česnavičius ask the corresponding general finite-cover question. The inspected human sources do not contain this normal integral nonseparated double or its simultaneous cohomology and fundamental-group calculation.',
  'where':'Nagata (1952), Theorem 1 pp.29–31, corrected (1955) pp.209–212; Grothendieck cote 66 scan 004, subject 21; SGA 4 XII 6.13 pp.123–125; EGA IV 18.5.16(i) p.134; Česnavičius MathOverflow 149231, original question of 18 November 2013.',
  'components':['NAGATA_1952','NAGATA_1955','ST06DI','ST09ZH','ST03QO','ST0A50','ST04GK','ST0BLY','ST0BND','EGA_ARTIN_TATE'],
  'assembly':'The construction combines either the Nagata fractions and two-branch overring or the explicit monomial pullback ring with strict henselization, the equality-locus gluing argument, Mayer–Vietoris and finite-set descent. Questions are credited as questions, not as proof inputs.',
  'whole':'No inspected human source was found to cover the whole counterexample; no priority claim is made. The older index has no fundamental-group clauses, while the paper statement does.',
  'search':'B-search in HENSELIAN_B_LITERATURE_SEARCH.json; original question/source comparisons in the frozen B comparison. Nearby affine flat-cohomology and structure-sheaf examples were checked and distinguished.'},
 'lemma-nagata-fractions':{
  'tier':'d','title':'Fractions in Nagata’s corrected example',
  'human':'Nagata Theorem 1 with the 1955 correction constructs a completely integrally closed primary domain that is not a valuation ring. It does not literally print the exact chosen two fractions, their product, or the older indexed henselian/all-four-exclusions assertion.',
  'where':'Masayoshi Nagata, On Krull’s Conjecture concerning Valuation Rings, Nagoya Mathematical Journal 4 (1952), Theorem 1 pp.29–31; Corrections, volume 9 (1955), entire pp.209–212. Stacks Lemma 15.46.6 (06DI) for the older henselian extension.',
  'components':['NAGATA_1952','NAGATA_1955','ST06DI'],
  'assembly':r'Take \(\alpha=\sqrt2\), \(d=t^{1/4}\), \(a=d^8/x\), \(b=d^{-7}x\); endpoint signs give the exclusions and \(ab=d\). For the older row take \(R=N^h\); faithful flatness gives \(R\cap\operatorname{Frac}(N)=N\), preserving all four exclusions.',
  'whole':'The human ring theorem is tier (a), but this exact specialized entry is tier (d). The scope extension is proved and credited; it is not a claim that Nagata printed the entire indexed statement.',
  'search':'Input Nagata citation, both original papers, exact endpoint comparison, and henselization source. See frozen B comparison §4 for the stronger old row.'},
 'lemma-normal-overring-two-branches':{
  'tier':'d','title':'A normal overring with two branches',
  'human':'Stacks gives connected fibres for the proper normal-base situation, normalization, filtered finite integral intermediates, descent of global sections along affine inverse limits, and profiniteness of zero-dimensional affine spectra. None of the inspected statements constructs the two prescribed branch primes in this overring.',
  'where':'Stacks Lemmas 37.53.6 (0AY8), 29.55.5 (035Q), 28.23.13(1) (0817), 32.4.7 (01Z0), 10.26.5 (04MG).',
  'components':['ST0AY8','ST035Q','ST0817','ST01Z0','ST04MG'],
  'assembly':'Use the projective conic and its connected two-line special fibre, normalize through finite integral intermediates, and force the closures of the two branch opens to meet. Localize at a meeting point. The starting ring need not be henselian.',
  'whole':'No inspected human proof covers the entire overring construction. This lemma was checked after reading its predecessor proof; it is not part of the frozen independent B reconstruction.',
  'search':'B-search; Nagata original/correction and the exact Stacks connectedness/normalization inputs; no matching whole-construction human text located.'},
 'proposition-goldman-double':{
  'tier':'d','title':'The strictly henselian Goldman double',
  'human':'Affine henselian comparison, strict-local acyclicity and Mayer–Vietoris give the separate ingredients. The inspected human statements do not assert this specific nonaffine double with its Cartier divisor and split cohomology summand.',
  'where':'Stacks Lemmas 59.82.6 (09ZH), 59.55.1 (03QO), 59.50.1 (0A50); Hall–Rydh, arXiv:1606.08517v2, Proposition 5.4 and Definition 5.5 pp.18–19.',
  'components':['ST09ZH','ST03QO','ST0A50','HALL_RYDH'],
  'assembly':r'Lift sections on the two henselian branches and use the Jacobson equality locus to glue. Mayer–Vietoris gives \(H^1(Z,\underline\Lambda)=\Gamma(T,\underline\Lambda)/\Lambda\) for every abelian group \(\Lambda\), with the indicated split summand. Domain and nonzero divisor hypotheses supply integrality and the Cartier divisor.',
  'whole':'No inspected human source covers this whole doubled-scheme statement. The coefficient group is arbitrary abelian; torsion is not an additional hypothesis.',
  'search':'B-search; affine comparison, Mayer–Vietoris and henselian-couple sources opened and compared at the exact hypotheses.'},
 'proposition-jacobson-overlap-double':{
  'tier':'d','title':'A double with Jacobson overlap',
  'human':'The affine comparison theorem is for a henselian ring pair; strict-local acyclicity and Mayer–Vietoris apply on the branches. Their statements do not include the complete non-domain Jacobson-overlap double criterion.',
  'where':'Stacks Lemmas 15.11.9 (0DYD), 59.82.6 (09ZH), 59.55.1 (03QO), 59.50.1 (0A50); Hall–Rydh Proposition 5.4 and Definition 5.5 pp.18–19.',
  'components':['ST0DYD','ST09ZH','ST03QO','ST0A50','HALL_RYDH'],
  'assembly':r'Injectivity on the overlap follows because the open equality locus contains all maximal ideals when \(IA_h\subseteq\operatorname{Jac}(A_h)\). Combine branch lifts and the cohomology calculation. No domain, normality or Cartier conclusion is asserted in this general proposition.',
  'whole':'No inspected human proof covers the entire general criterion. Its scope is kept distinct from the Goldman-domain specialization.',
  'search':'B-search; exact affine henselian and finite-clopen sources; no matching whole double criterion located.'},
 'proposition-henselian-double-finite-covers':{
  'tier':'d','title':'Finite covers of the double',
  'human':'Henselian local finite étale algebras are controlled by the residue field. Finite étale covers descend, and the resulting category is a Galois category described by finite continuous actions. These inspected sources do not state the present inverse limit indexed by clopen partitions or its splittings.',
  'where':'Stacks Lemmas 10.153.7 (04GK), 95.6.1 (0BLY), 58.5.5 (0BNB); Definition 58.6.1 (0BNC); Theorem 58.6.2 (0BND). Question: EGA IV 18.5.16(i) p.134 and Česnavičius MathOverflow 149231.',
  'components':['ST04GK','ST0BLY','ST0BNB','ST0BNC','ST0BND'],
  'assembly':'Glue finite sets by locally constant permutations on the overlap, normalize on the marked part, and use free profinite groups on the unmarked parts. Surjectivity of the inverse-system projections and a lift of each free generator give noncanonical splittings.',
  'whole':'No inspected human theorem covers the complete formula with these transition maps and split projections. The exact older finite-cover question is nevertheless credited to its authors.',
  'search':'B-search; original EGA and Česnavičius question read; finite étale descent and Galois-category sources opened. Stacks 0BLY supplies a one-sentence citation proof, not printed descent details.'},
 'proposition-explicit-normal-goldman-domain':{
  'tier':'d','title':'The explicit normal Goldman domain',
  'human':'Olberding Example 3.10 treats an individual constant-residue pullback; Example 4.6 gives a different, nonlocal two-dimensional Prüfer Goldman ring. HLOT Theorem 1.2 relates connected valuation sets to normal local overrings of a two-dimensional regular local ring. None states the all-positive-rational-slope pullback intersection with its four-point spectrum and localization formulas.',
  'where':'Olberding, arXiv:1710.01774v1, Examples 3.10 p.13 and 4.6 p.17. Heinzer–Loper–Olberding–Toeniskoetter, arXiv:2406.10966v1, Theorem 1.2 p.2 and proof pp.15–16, immediate §§3–4. Gilmer (1966), Lemma 3 and Theorem 1 pp.278–279.',
  'components':['OLBERDING','HLOT','GILMER','EGA_ARTIN_TATE'],
  'assembly':'The exact formula is credited to the preceding AI statement. The independent reconstruction proves coherence of constant residues across all slopes, endpoint quotient/localization formulas, the four-point spectrum, and failure of complete integral closedness. The imported human pullback and valuation methods are credited separately.',
  'whole':'No inspected human theorem covers this entire explicit ring. This bounded search is not a priority assertion. The alternative older localization proof was separately checked.',
  'search':'B-search, including both search engines and the original Olberding/HLOT/Gilmer statements and arguments. Exact formula/spectrum queries found no authenticated matching human proof.'},
 'corollary-dimension-two-goldman-input':{
  'tier':'d','title':'A dimension-two sufficient input',
  'human':'Stacks 04MG makes a zero-dimensional affine spectrum profinite; 06DI preserves normal domains under strict henselization. The inspected human statements do not make the complete deduction from two height-one primes to this doubled-scheme counterexample.',
  'where':'Stacks Lemmas 10.26.5 (04MG) and 15.46.6 (06DI); the separately checked double and finite-cover propositions.',
  'components':['ST04MG','ST06DI'],
  'assembly':'The two-dimensional Goldman hypothesis makes the localized closed overlap zero-dimensional; its two surviving primes force disconnection. Strict henselization preserves the required nonempty pieces, after which the double construction applies.',
  'whole':'No inspected human theorem covers the full criterion. The older index is explicitly conditional and omits fundamental groups; the paper conclusion references the stronger main theorem. The explicit-ring proposition supplies an input separately.',
  'search':'B-search and exact normality/profinite-spectrum sources. This general criterion was checked source-aware; the independent freeze contains its explicit-ring specialization.'}
}

receipts={b:json.loads((D/f'HENSELIAN_{b}_SOURCE_RECEIPTS.json').read_text()) for b in ['A','B']}
sources={}
named={'PIPPI':('A','Pippi 2017'),'HHW':('A','Haine–Holzschuh–Wolf published 2024'),
 'HALL_RYDH':('A','Hall–Rydh arXiv:1606.08517v2, 3 April2023'),
 'NAGATA_1952':('B','Masayoshi Nagata1952'),'NAGATA_1955':('B','Masayoshi Nagata1955'),
 'GILMER':('B','Robert W. Gilmer Jr1966'),'OLBERDING':('B','Bruce Olberding arXiv1710.01774v1,4Oct2017'),
 'HLOT':('B','Heinzer–Loper–Olberding–Toeniskoetter arXiv2406.10966v1,16Jun2024'),
 'QUESTION_GROTHENDIECK':('A','Grothendieck Montpellier cote66'),
 'QUESTION_SGA4':('A','SGA4 Expose XII original'),
 'QUESTION_EGA':('B','Grothendieck–Dieudonné EGA IV fourth part1967'),
 'QUESTION_CESNAVICIUS':('B','Kęstutis Česnavičius, MathOverflow149231,18November2013')}
for key,(batch,name) in named.items():
 sources[key]=next(dict(x) for x in receipts[batch]['sources'] if x['source']==name)
for batch,data in receipts.items():
 for x in data['sources']:
  if x['url'].startswith('https://stacks.math.columbia.edu/tag/'):
   sources['ST'+x['url'].split('/')[-1]]=dict(x)
sources['ST00HS']={'source':'The Stacks Project Authors','url':'https://stacks.math.columbia.edu/tag/00HS','place':'Lemma 10.39.19','read':'Exact statement and complete printed localization/faithfully-flat argument read in this addendum; upstream lemmas not recursively re-proved.'}
sources['EGA_ARTIN_TATE']={'source':'Artin–Tate, as credited by Grothendieck–Dieudonné in EGA IV first part (1964)','url':'https://www.numdam.org/item/PMIHES_1964__20__5_0.pdf','place':'Preliminary chapter, Corollary 16.3.3 p.29; original PDF page 28','read':'Original French page image and complete printed proof read. The supplied EGA preliminary dimension text was read first. Bourbaki prime avoidance and preceding principal-ideal theorem are referenced in that proof.','local':'work/ega_lifting_review/EGA_IV1.pdf','sha256':'df11afc6b6318fc491032b1239cd4af9cbc2a7c73219dcc49bf65e5ee6c13140'}
meta['theorem-noetherian-henselian-comparison']['components']+=['QUESTION_GROTHENDIECK','QUESTION_SGA4']
meta['theorem-torsion-comparison-counterexample']['components']+=['QUESTION_GROTHENDIECK','QUESTION_SGA4','QUESTION_EGA','QUESTION_CESNAVICIUS']
meta['proposition-henselian-double-finite-covers']['components']+=['QUESTION_EGA','QUESTION_CESNAVICIUS']

def write_tsv(path,rows):
 with path.open('w',newline='') as f:
  q=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');q.writeheader();q.writerows(rows)

components=[]
used=sorted({c for m in meta.values() for c in m['components']})
for key in used:
 s=sources[key]
 components.append({'component_id':key,'human_access_tier':'a','human_source':s['source'],'exact_locator':s['place'],'url':s['url'],'actual_reading_boundary':s['read'],'source_sha256':s.get('sha256',''),'receipt_origin':('records/HENSELIAN_HUMAN_TIER_ADDENDUM.md' if key in ['ST00HS','EGA_ARTIN_TATE'] else 'records/HENSELIAN_A_SOURCE_RECEIPTS.json ; records/HENSELIAN_B_SOURCE_RECEIPTS.json'),'role':('human question and definition credit; not a proof of its answer' if key.startswith('QUESTION_') else 'human theorem input; exact whole-entry coverage is separately assessed'),'checked_by':worker})
components.append({'component_id':'GABBER_HISTORICAL','human_access_tier':'b','human_source':'Ofer Gabber, Affine analog of the proper base change theorem, Israel Journal of Mathematics 87 (1994), 325–335','exact_locator':'§5 Corollary 1 is reported through the inspected HHW proof and Pippi; original internal locator not directly inspected','url':'https://link.springer.com/article/10.1007/BF02773001','actual_reading_boundary':'Publisher metadata and abstract inspected; page explicitly offers subscription/purchase access. Original proof not inspected (paywalled). This is historical attribution, not a substitute for the inspected open HHW/Pippi theorem.','source_sha256':'','receipt_origin':'records/HENSELIAN_HUMAN_TIER_ADDENDUM.md','role':'historical source of record; not a newly imported proof input','checked_by':worker})
write_tsv(D/'HENSELIAN_HUMAN_COMPONENT_ACCESS.tsv',components)

entries=[]
for batch in ['A','B']:
 check=list(csv.DictReader((D/f'HENSELIAN_{batch}_ENTRY_CHECKS.tsv').open(),delimiter='\t'))
 binds=list(csv.DictReader((D/f'HENSELIAN_{batch}_VARIANT_BINDINGS.tsv').open(),delimiter='\t'))
 for e in check:
  m=meta[e['label']];scope=e['checked_scope']
  if e['row_id']=='E:VOL_III_D_SCHEMES:corollary-dimension-two-goldman-input':
   scope='The older indexed conditional criterion constructs the normal integral Cartier-divisor counterexample and its split cyclic cohomology summands from the stated ring. It does not assert existence of that ring or include the later fundamental-group conclusions.'
  matching=[x for x in binds if x['row_id']==e['row_id']]
  entries.append({'row_id':e['row_id'],'label':e['label'],'batch':batch,'whole_entry_human_access_tier':m['tier'],'exact_reviewed_entry_scope':scope,'nearest_human_statement':m['human'],'exact_human_locator':m['where'],'human_component_ids':' ; '.join(m['components']),'whole_statement_comparison':m['whole'],'remaining_assembly_or_specialization':m['assembly'],'whole_proof_search':m['search'],'source_variant_note':e['version_note'],'bound_input_statement_hashes':' ; '.join(sorted({x['input_raw_statement_sha256'] for x in matching})),'bound_cleaned_statement_hashes':' ; '.join(sorted({x['cleaned_library_statement_sha256'] for x in matching if x['cleaned_library_statement_sha256']})),'mathematical_recommendation_at_review':e['recommended_mathematical_status'],'mathematical_status_note':'Mathematical status is independent of source-access tier. In particular Nagata’s exact specialized rows are derived and may be recorded as proved by the parent ledger; this map does not change that ledger.','proof_review_record':e['comparison_record'],'proof_exposure_boundary':e.get('exposure_boundary','The A reconstruction saw auxiliary statements and introduction before freezing; the successor review is source-aware. No strict main-statement-only check is claimed.'),'assembly_credit':e['credited_to'],'admission_state':'Not a chapter admission; whole-volume provenance and remaining proof/editorial gates remain separate.','checked_by':worker,'checked_at_utc':stamp})
assert len(entries)==59 and len(meta)==15
assert len({x['row_id'] for x in entries})==59
assert sum(x['whole_entry_human_access_tier']=='a' for x in entries)==8
assert sum(x['whole_entry_human_access_tier']=='d' for x in entries)==51
write_tsv(D/'HENSELIAN_HUMAN_WHOLE_ENTRY_MAP.tsv',entries)

rows=['# Henselian human statement map: reviewed main A and main B batches','',
 f'Recorded {stamp}. Worker: {worker}.','',
 'This is a placement map for 59 exact registered row IDs under 15 labels. It does not replace the mathematical verdict ledger or admit a chapter. Eight rows are tier (a), directly covered by inspected open human theorems; 51 are tier (d), assembled from cited human results. No whole entry in this batch is assigned tier (b) or (c). The separately listed historical Gabber article is tier (b), not inspected (paywalled), while the operative open theorems are Pippi and HHW.','',
 'The whole-entry map preserves the older scopes and raw/cleaned statement hashes through the existing variant bindings. Human components have their own access tiers and reading boundaries in HENSELIAN_HUMAN_COMPONENT_ACCESS.tsv. Tier (d) never means new; AI statements and reconstructions receive assembly credit but are not human provenance.','',
 '| Exact label | Row IDs | Whole-entry tier | Human statement and exact scope comparison |','|---|---:|:---:|---|']
for label,m in meta.items():
 count=sum(x['label']==label for x in entries)
 rows.append(f'| `{label}` | {count} | ({m["tier"]}) | {m["human"]} {m["whole"]} |')
rows+=['','## Exact human locators and the remaining assembly','']
for label,m in meta.items():
 rows += [f'### {m["title"]}','',f'**Entry:** `{label}`. **Whole-entry tier:** ({m["tier"]}).','',m['where'],'',m['assembly'],'',f'**Search boundary:** {m["search"]}','']
rows+=['## Evidence boundaries','',
 'The original main-A comparison remains byte-identical to the adopted evidence. Its mathematical typography companion is HENSELIAN_CLASSIFICATION_COMPARISON_FORMATTED.md. The main-B comparison was frozen after its question-source and typography additions. Neither frozen reconstruction is changed by this map.','',
 'Pippi’s main theorem and HHW’s published theorem were inspected, including their printed proofs and the immediately relevant definitions and factorization arguments. A short printed proof that invokes earlier human work is not represented as a recursive verification of that entire dependency tree. In particular no direct reading of Gabber’s original proof is claimed.','',
 'For the two counterexample route auxiliaries—normal overring with two branches and the general dimension-two criterion—the check is source-aware. Other B reconstruction steps were frozen before predecessor proofs but after the auxiliary statements and explicit formula were exposed. The strict main-statement-only procedural requirement is not discharged here.','',
 'All searches are bounded. The A-search record and this addendum complement the earlier B literature-search record. Repeated AI postings, openmaths course material, agent-written catalogues and formalization roadmaps are not counted as independent human placement. No human referee review or proof-assistant certification is asserted.','']
(D/'HENSELIAN_HUMAN_WHOLE_ENTRY_MAP.md').write_text('\n'.join(rows))
out={'recorded_at_utc':stamp,'worker':worker,'row_count':59,'label_count':15,'whole_entry_tier_counts':{'a':8,'b':0,'c':0,'d':51},'human_component_count':len(components),'human_component_tier_counts':{'a':len(components)-1,'b':1},'global_inventory_modified':False,'global_adjudications_modified':False,'source_access_ledger_modified':False,'chapter_admission':False,'strict_main_statement_only_check_claimed':False,'frozen_evidence':{n:hashlib.sha256((D/'independent'/n).read_bytes()).hexdigest() for n in ['HENSELIAN_CLASSIFICATION_REPROOF.md','HENSELIAN_CLASSIFICATION_COMPARISON.md','HENSELIAN_COUNTEREXAMPLE_REPROOF.md','HENSELIAN_COUNTEREXAMPLE_COMPARISON.md']}}
(D/'HENSELIAN_HUMAN_WHOLE_ENTRY_SUMMARY.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
