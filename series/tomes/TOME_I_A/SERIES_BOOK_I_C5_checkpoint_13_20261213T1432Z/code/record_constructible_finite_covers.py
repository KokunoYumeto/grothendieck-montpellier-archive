"""Record the source-aware ten-entry constructive-sheaf/cover review.

Writes only this worker's bounded records. It never edits an inventory,
adjudication ledger, or either accepted/frozen arithmetic review.
"""
import csv
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path('/workspace/scratch/318630248380')
OUT = ROOT / 'SERIES_BOOK_I/TOME_I_A/records'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/arithmetic_continue'
NOW = datetime.now(timezone.utc).isoformat()
REVIEW = 'HUMAN_CONSTRUCTIBLE_FINITE_COVERS_REVIEW.md'
PREFIX = 'HUMAN_CONSTRUCTIBLE_FINITE_COVERS'

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def read_tsv(path):
    with Path(path).open(newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

def write_tsv(path, rows):
    with Path(path).open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)

def j(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)

records = {}
with (ROOT / 'work/input_registration_cache/SOURCE_RECORDS.jsonl').open() as handle:
    for line in handle:
        item = json.loads(line)
        records[item['row_id']] = item

existing_sources = {r['source_key']: r for r in read_tsv(OUT / 'HUMAN_ARITHMETIC_SOURCES.tsv')}
sources = {}
for key in [
    'SGA1_Galois', 'Stacks_Limits', 'MS29_058', 'SGA1_MR_ArtinSchreier',
    'SGA7_MicheleRaynaud_FinitePresentation', 'HaradaHiranouchi_Smallness',
    'Stacks_ArithmeticExact', 'Stacks_ComponentBaseChange', 'ESS2021_Intro',
    'DegliseGabber_Finiteness',
]:
    sources[key] = dict(existing_sources[key])

def add_source(key, authors, title, locator, paths, url, read, caveat='', refs=''):
    sources[key] = {
        'source_key': key,
        'authors': authors,
        'title': title,
        'exact_locator': locator,
        'local_paths': j(paths),
        'sha256_by_path': j({p: sha(ROOT / p) for p in paths}),
        'url': url,
        'access': 'read',
        'component_tier': 'a',
        'scope_actually_read': read,
        'edition_or_scope_caveat': caveat,
        'web_refs': refs,
        'who': WHO,
        'checked_at': NOW,
    }

add_source(
    'MS29_052', 'Alexander Grothendieck', 'Montpellier manuscript, cote 29',
    'scan 052, manuscript p. III, archive foliation 51; Lemma 2 lines 4–5, Lemma 3 lines 9–18, Lemma 4 lines 19–20',
    ['inputs/TOME_I_A/his_french/29/29_scan052.tex'], '',
    'Complete supplied physical transcription, including deletions, insertion of universal Japanese, strengthened finite-fibre wording, and gluing instruction.',
    'No new visual scan collation. The inherited later transcription and the held physical file differ in the short reference/comment following Lemma 2; no mathematical conclusion uses that wording.',
)
add_source(
    'MS29_Finiteness_Generation', 'Alexander Grothendieck', 'Montpellier manuscript, cote 29',
    'scans 054, 056, 061: complete supplied transcriptions, including the distinct first-cohomology and topological-generation claims',
    [f'inputs/TOME_I_A/his_french/29/29_scan{n}.tex' for n in ['054','056','061']], '',
    'All three physical transcriptions read; finite first-cohomology hypotheses and prime-to-characteristic generation are distinct statements.',
    'The counterexample in SA12-8 and the explanatory affine-line example in SA12-9 come from the earlier AI reconstruction and human references, not from an asserted geometric example on these pages.',
)
add_source(
    'SGA4_Artin_Constructible', 'Michael Artin', 'SGA 4, Exposé IX, Faisceaux constructibles, cohomologie d’une courbe algébrique',
    'Lemma 2.2 p. 8; Definition 2.3 pp. 8–9; Proposition 2.4 with proof pp. 9–10; supplied French TeX 375–478',
    ['inputs/TOME_I_A/latex_sources/SGA4_FR/current/09/09.tex'], '',
    'Representation of locally constant sheaves, definition of constructibility, and all clauses and complete proof of Proposition 2.4. Also read Proposition 2.9 and its proof context, without mistaking Noetherian objects for a finite subobject set.',
    'Supplied French edition; original printed page numbers recovered from explicit pageoriginal markers. Finite-set constructibility is used, not arbitrary finitely generated module fibres.',
)
add_source(
    'SGA4_GrothendieckVerdier_Gluing', 'Alexander Grothendieck; Jean-Louis Verdier', 'SGA 4, Exposé IV, Topos',
    '9.5.1–9.5.3 pp. 463–464; Theorem 9.5.4(a) p. 464; proof 9.5.6 pp. 465–466; supplied French TeX 7012–7162',
    ['inputs/TOME_I_A/latex_sources/SGA4_FR/current/04/04.tex'], '',
    'Triples, the gluing functor, complete statement of part (a), and its displayed full-faithfulness and fibre-product reconstruction proof.',
    'The source leaves verification of the reconstructed restrictions to the reader; it follows from the complementary open/closed adjunctions. No claim that every line of part (b) was needed or read.',
)
add_source(
    'SGA4_Grothendieck_EtaleGluing', 'Alexander Grothendieck', 'SGA 4, Exposé VIII, Foncteurs fibres, supports, étude cohomologique des morphismes finis',
    'Theorem 6.3 with proof pp. 391–392 and paragraph 6.5 pp. 392–393; supplied French TeX 1122–1202',
    ['inputs/TOME_I_A/latex_sources/SGA4_FR/current/08/08.tex'], '',
    'Theorem and complete proof of identification of the closed étale subtopos; paragraph 6.5 applies the general gluing theorem explicitly to sheaves on a scheme.',
    'Supplied French edition includes corrected cross-references; no new visual collation is claimed.',
)
add_source(
    'DegliseGabber_Draft1_1', 'Frédéric Déglise; theorem credited to Ofer Gabber', 'Le théorème de finitude pour les coefficients non abéliens, held 2007 draft',
    'Theorem 1.1 p. 1; section 2 complete, pp. 2–6; held text lines 1–464',
    ['inputs/TOME_I_A/library/DegliseGabber2007/DegliseGabber2007.txt'],
    'https://perso.ens-lyon.fr/frederic.deglise/docs/2007/gabber.pdf',
    'Title, explicit Gabber credit in the main theorem, and the complete degree-zero proof through the end of section 2.',
    'The catalogue title is a loose description. Text extraction has damaged formulas; the published primary version was separately opened and compared. Later first-cohomology sections are not claimed as fully read.',
)
add_source(
    'DegliseGabber_Published1_1', 'Frédéric Déglise; theorem of Ofer Gabber', 'Le théorème de finitude pour les coefficients non abéliens, Astérisque 363–364 (2014), Exposé XXI, pp. 529–553',
    'Theorem 1.1 p. 529; section 2, pp. 530–535, complete degree-zero argument',
    [], 'https://www.numdam.org/item/AST_2014__363-364__529_0.pdf',
    'Published statement and section 2.1, 2.2, 2.3.1–2.3.5, including the final connectedness argument on p. 535, read through the primary PDF text.',
    'The public published version removes the explicit parenthetical Gabber label of the held draft; the original human credit is retained. No positive-degree finiteness follows without the separate hypotheses of Theorem 1.2.',
    'turn489035321view0; turn599236136view2; turn557470163view0; turn557470163view1; turn557470163view2',
)
add_source(
    'Helbig2015', 'Patrick Helbig', 'On small profinite groups, arXiv:1511.08760v2 (28 December 2015)',
    'Corollary 3.8 and Proposition 3.13 with proof, p. 6; Example 3.14(ii), p. 7',
    [], 'https://arxiv.org/pdf/1511.08760v2',
    'These statements and the complete product proof of Proposition 3.13 were read. The explicit example is small and not topologically finitely generated.',
    'The example credits Fried–Jarden, Field Arithmetic, Example 16.10.4. That book passage is a retained lead, not a claimed fresh reading. The elementary-abelian product used in this review is an alternative verification already suggested by the older AI row.',
    'turn796929407view0; turn557470163view3',
)

direct = r'For a finite-type morphism \(f:X\to Y\) with \(Y\) locally Noetherian and universally Japanese and a constructible finite-set étale sheaf \(F\) on \(X\), the sheaf \(f_*F\) is constructible.'
torsor = r'For a Noetherian universally Japanese scheme \(X\), a finite locally closed partition \(X=\coprod_i X_i\), and a finite constant group \(G\), the map \(H^1_{\mathrm{et}}(X,G)\to\prod_iH^1_{\mathrm{et}}(X_i,G)\) has finite fibres.'
hom = r'For constructible finite-set étale sheaves \(F,G\) on a Noetherian scheme \(X\), the set \(\operatorname{Hom}_X(F,G)\) is finite.'
curve = r'If every smooth algebraic curve over a fixed field \(k\), without a properness restriction, has finitely many finite étale covers of each fixed degree up to isomorphism, then every finite-type \(k\)-scheme has the same property.'

direct_keys = ['MS29_052','DegliseGabber_Draft1_1','DegliseGabber_Published1_1','SGA4_Artin_Constructible']
torsor_keys = direct_keys + ['SGA4_GrothendieckVerdier_Gluing','SGA4_Grothendieck_EtaleGluing','SGA1_Galois']
hom_keys = ['MS29_052','SGA4_Artin_Constructible','SGA1_Galois','DegliseGabber_Draft1_1']
curve_keys = ['MS29_058','SGA1_MR_ArtinSchreier','SGA7_MicheleRaynaud_FinitePresentation','HaradaHiranouchi_Smallness','Stacks_ArithmeticExact','Stacks_ComponentBaseChange','Stacks_Limits','ESS2021_Intro','DegliseGabber_Finiteness']

specifications = [
    ('CL-SA12-003',direct,'a',direct_keys,'1','Grothendieck states exactly the locally Noetherian universally Japanese claim; Gabber’s published theorem is stronger. Affine-local application makes the locally Noetherian scope explicit.','The inherited degree-zero credit is kept and sharpened to the correct title, 2014 edition and proof pages; no first-derived-image hypothesis is imported.'),
    ('CL-SA12-004',torsor,'d',torsor_keys,'3','The literal input permits disconnected schemes. Grothendieck’s connected Lemma 3 and its stated gluing method apply to finitely many clopen connected components. The complete gluing argument proves the literal input.','The manuscript has connectedness; the required claim omits it. This is handled explicitly, not silently identified. The old source-search gap is closed mathematically by the full gluing proof.'),
    ('CL-SA12-005',hom,'a',hom_keys,'2','Exactly stated by Grothendieck as Lemma 4. The standard common-stratification and faithful-geometric-fibre argument is supplied with Artin and SGA 1 at precise locations.','The inherited Déglise credit supplies the constructibility setting; it is not falsely described as the exact numbered finite-Hom theorem.'),
    ('SA12-4',direct,'a',direct_keys,'1','The individually read item matches Grothendieck’s Lemma 2, including local Noetherianness and the universally Japanese assumption.','The inherited editorial note about the short line following Lemma 2 differs from the held physical transcription. No mathematical claim uses that undecided word/reference.'),
    ('SA12-5',torsor.replace('a Noetherian universally Japanese scheme','a connected Noetherian universally Japanese scheme'),'a',torsor_keys,'3','The item exactly preserves Grothendieck’s connected Lemma 3 and its strengthened finite-fibre wording, rather than the deleted assumption of finite stratum cohomology.','Finite fibres are proved for nonabelian torsors. They are neither injectivity nor total finiteness without finite stratum sets.'),
    ('SA12-6',hom,'a',hom_keys,'2','The item is the exact finite-morphism-set statement of manuscript Lemma 4. The reconstruction in the old AI row was exposed before this source-aware check.','The argument treats finite-set sheaves. It does not claim finite Hom for arbitrary constructible modules over an infinite coefficient ring.'),
    ('SA12-8',r'For a profinite group \(P\), finiteness of \(H^1_{\mathrm{cont}}(P,A)\) for every finite continuous group of coefficients \(A\) is strictly weaker than topological finite generation of \(P\).','d',['MS29_Finiteness_Generation','HaradaHiranouchi_Smallness','Helbig2015'],'4','Harada–Hiranouchi identify cohomological finiteness with smallness; Helbig gives a non-finitely-generated small example. The alternative product from the old AI row is fully verified.','The result concerns abstract profinite groups; no scheme realization or example asserted by Grothendieck on these scans is claimed.'),
    ('SA12-9',r'If \(\operatorname{char}k=p>0\), then \(H^1_{\mathrm{et}}(\mathbb A^1_k,\mathbb Z/p\mathbb Z)\) is infinite, so prime-to-characteristic restrictions cannot be dropped from the unrestricted affine finiteness statements.','a',['MS29_Finiteness_Generation','SGA1_MR_ArtinSchreier','ESS2021_Intro'],'5','Michel Raynaud states the Artin–Schreier polynomial description and Esnault–Shusterman–Srinivas state the monomial examples. The pole-order proof is checked at the full arbitrary-field scope.','The original manuscript’s prime-to-characteristic restriction is distinguished from the earlier AI run’s explanatory example. Michel Raynaud and Michèle Raynaud are not conflated.'),
    ('SA12-81',curve,'d',curve_keys,'5','This individual question row has exactly the all-smooth-curves and all-degrees quantifiers resolved by the separate full curve-to-scheme proof.','The earlier check called agrees is a transcription/hypothesis check. The present mathematical recommendation is supported by the new complete proof, not inferred from that older status.'),
    ('MP-SA12-03',curve,'d',curve_keys,'5','The whole problem object’s as_he_states assertion was read and matched to the separate curve proof; its same-field and every-degree warning is honored.','The old published-fate-unlocated field is preserved historically, while the mathematical implication is now proved. No proper-curve-only or geometric prime-to-characteristic substitute is made.'),
]

rows = []
for short,statement,tier,keys,section,reason,faithfulness in specifications:
    eid = 'E:DOSSIER_EGA_SGA:' + short
    raw = records[eid]
    imported = raw['imported_assertions']
    sources_for_row = {key:sources[key]['exact_locator'] for key in keys}
    prior_credit = imported.get('decoded_human_source_leads', [])
    rows.append({
        'eid': eid,
        'required_index_line': int(raw['locators'][0].rsplit(':',1)[1]),
        'required_kind': imported['input_kind'],
        'input_source': imported['input_source'],
        'input_statement_at': imported['statement_at'],
        'input_proof_at': imported.get('proof_at',''),
        'raw_text_sha256': raw['raw_text_sha256'],
        'printed_locator': 'not printed',
        'source_statement': statement,
        'inherited_credits': j(prior_credit),
        'whole_entry_tier': tier,
        'placement_status': 'placed; mathematical recommendation proved; root review pending',
        'checked_statement_scope': statement,
        'human_source_keys': '; '.join(keys),
        'tier_reason': reason,
        'unresolved_reason': '',
        'external_theorem_input': '',
        'human_method_and_assembly': f'{REVIEW}, section {section}; precise human methods and complete argument are recorded there.',
        'whole_statement_search': 'Read the individual raw required record and its inherited leads, the relevant physical manuscript transcription, the named supplied human passages, and the primary online sources in the source receipts. No AI course page or old AI row is used as human provenance.',
        'statement_faithfulness': faithfulness,
        'origin': 'Known human mathematics; current source-aware exposition and any compound assembly credited to this named worker. Earlier AI reconstruction remains separately credited in the raw source record.',
        'human_exact_locations': j(sources_for_row),
        'human_component_tiers': j({key:'a' for key in keys}),
        'ai_or_formal_check': 'Full source-aware mathematical review of this precise statement and its indicated proof. Exposure to the prior row and cited sources is disclosed. No formal proof replay.',
        'human_expert_review': 'none recorded',
        'who': WHO,
        'checked_at': NOW,
    })

assert len(rows) == len({r['eid'] for r in rows}) == 10
assert Counter(r['whole_entry_tier'] for r in rows) == {'a':6,'d':4}
assert all(Path(ROOT / p).exists() for r in sources.values() for p in json.loads(r['local_paths']))

map_path = OUT / (PREFIX + '_ENTRY_MAP.tsv')
source_path = OUT / (PREFIX + '_SOURCES.tsv')
write_tsv(map_path, rows)
write_tsv(source_path, list(sources.values()))

proof_path = OUT / 'independent/CURVE_TO_SCHEME_FINITE_COVERS.md'
assert sha(proof_path) == 'fbc69064c081cc8004a9e513cdda0c854e64e768b413a42aa07640d90f2689cf'
assert sha(OUT / 'independent/INTEGER_FIELD_AND_SCALAR_TARGET_REVIEW.md') == '6b6fdfb45eb8238465df75e96c6cd7f83f7d5c992d1375f0054378009b9ab366'

receipt = {
    'recorded_at': NOW,
    'who': WHO,
    'required_rows_individually_read': 10,
    'unique_ids': [r['eid'] for r in rows],
    'whole_entry_tiers': dict(Counter(r['whole_entry_tier'] for r in rows)),
    'source_receipts': len(sources),
    'recommendation': 'All ten precise mathematical assertions proved; independent root review pending.',
    'files_sha256': {str(p.relative_to(OUT)):sha(p) for p in [map_path,source_path,OUT/REVIEW]},
    'referenced_curve_proof_sha256': sha(proof_path),
    'integer_review_preserved_sha256': sha(OUT/'independent/INTEGER_FIELD_AND_SCALAR_TARGET_REVIEW.md'),
    'arithmetic_companion_preserved_sha256': sha(OUT/'HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md'),
    'no_inventory_edit': True,
    'no_adjudication_edit': True,
    'no_printed_chapter_written': True,
    'mathematical_and_historical_status_separated': True,
    'inherited_human_credits_retained_at_checked_scope': True,
    'original_scan_visual_collation': 'not performed in this continuation',
}
(OUT/(PREFIX+'_RECEIPT.json')).write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows':len(rows),'tiers':receipt['whole_entry_tiers'],'sources':len(sources),'review_sha256':sha(OUT/REVIEW)},ensure_ascii=False))
