#!/usr/bin/env python3
"""Record the root's completed source-aware fixed-boundary review.

This is a bookkeeping script, not a mathematical proof checker. Its five
scopes and individual decisions were read and decided before this script.
"""
from pathlib import Path
import csv, datetime, hashlib, json

R = Path(__file__).resolve().parents[1]
D = R / 'records'
W = R.parents[1]
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def tsv(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
maps = tsv(D / 'HUMAN_FIXED_BOUNDARY_ENTRY_MAP.tsv')
catalog = {r['source_key']: r for r in tsv(D / 'HUMAN_FIXED_BOUNDARY_SOURCES.tsv')}
by_id = {}
for m in maps:
    assert hashlib.sha256(m['registered_raw_statement'].encode()).hexdigest() == m['registered_raw_sha256']
    by_id.setdefault(m['eid'], []).append(m)

scopes = {
 'E:DOSSIER_EGA_SGA:CL-SA12-017': r'For every normal connected scheme \(X\), proper over an algebraically closed field, and closed \(Y\subsetneq X\), the quotient \(Q(X,Y)\) imposing tameness only at the original codimension-one boundary points is topologically finitely generated.',
 'E:DOSSIER_EGA_SGA:CL-SA12-018': r'For a normal connected proper variety \(X\) over an algebraically closed field and closed \(Z\) of codimension at least two, the full group \(\pi_1(X\setminus Z)\) is topologically finitely generated. No finite-generation assertion about the kernel of its map to \(\pi_1(X)\) is included.',
 'E:DOSSIER_EGA_SGA:SA12-11': r'Both registered clauses hold: the maximal prime-to-characteristic quotient for a connected finite-type scheme over an algebraically closed field is topologically finitely generated, and the original-boundary quotient \(Q(X,Y)\) for a proper normal compactification is topologically finitely generated. The two quotient constructions remain distinct.',
 'E:RESEARCH_SA12:D:fixed-boundary-positive': r'The registered projective, characteristic-zero and regular normal-crossing positive cases for \(Q(X,Y)\) hold. Its stated codimension-two projective consequence also holds componentwise without normality by finite normalization descent; its regular proper codimension-two consequence follows from purity. The latter consequence does not impose a claim about arbitrary boundary divisors.',
 'E:RESEARCH_SA12:D:fixed-boundary-small': r'For a normal connected proper \(X\) in positive characteristic with the original fixed-boundary convention, \(Q(X,Y)\) is small, and every open subgroup has a topologically finitely generated maximal pronilpotent quotient. Both registered formulations, including the explicit smallness definition, are covered.'
}
reasons = {
 'E:DOSSIER_EGA_SGA:CL-SA12-017': 'The formerly unresolved proper nonprojective fixed-boundary clause is proved by the checked compatible curve/local patching argument. Grothendieck remains author of the exact manuscript statement; a separate clean reconstruction and complete chapter admission remain pending.',
 'E:DOSSIER_EGA_SGA:CL-SA12-018': 'The complete proper theorem makes the divisorial inertia family empty in codimension at least two. This supplies the proper case that the historical projective embedding argument did not establish; the distinct kernel question is excluded.',
 'E:DOSSIER_EGA_SGA:SA12-11': 'The frozen prime-to-characteristic review proves the first clause and the new fixed-boundary comparison proves the second. The archive wording is generation finiteness. Neither the groups nor generation and presentation finiteness are conflated.',
 'E:RESEARCH_SA12:D:fixed-boundary-positive': 'The three cases and both stated consequences have exact source comparisons. The characteristic-zero source is corrected from the positive-characteristic Orgogozo statement to Michele Raynaud SGA 7 I II 2.3.1; inherited valid proof claims and credits are retained.',
 'E:RESEARCH_SA12:D:fixed-boundary-small': 'The new route deduces both complete variants from actual finite generation, finite generator-image counts, and the finite-index Schreier argument. This is not described as a fresh check of the older proof or as new strict movement over its inherited proved status.'
}
relations = {
 'E:DOSSIER_EGA_SGA:CL-SA12-017': 'Exact registered scheme scope; no new projectivity, regularity, normal-crossing or exceptional-inertia hypothesis. The larger algebraic-space implication is separately checked and is not silently inserted into this ID.',
 'E:DOSSIER_EGA_SGA:CL-SA12-018': 'The original normal proper scope is kept. The old generic-curve explanation covers the projective setting; the full proper proof is now supplied through the main theorem. The separate kernel assertion is not part of this row.',
 'E:DOSSIER_EGA_SGA:SA12-11': 'The compound historical row has two mathematical clauses, each separately checked. The prime-to-characteristic quotient uses the recorded characteristic-exponent convention; the fixed-boundary quotient is not substituted for it.',
 'E:RESEARCH_SA12:D:fixed-boundary-positive': 'The literal older three-case statement is proved, together with its referenced codimension-two consequences. A stronger theorem is available but does not erase the exact older scope or its historical checks.',
 'E:RESEARCH_SA12:D:fixed-boundary-small': 'Both index and integration statements are read and hash-bound. The integration variant spells out fixed original divisors and the equivalence of the two smallness definitions. Those definitions are respected.'
}
proof = 'records/independent/SA12_FIXED_BOUNDARY_SOURCE_REVIEW_REVISED.md'
comparison = 'records/independent/SA12_FIXED_BOUNDARY_ROOT_COMPARISON.md'
assert sha(R / proof) == '53dea11e168bf856d2e6d12fb5db57b701b127147255ced91b824d2a3f5537a0'
assert sha(D / 'independent/SA12_FIXED_BOUNDARY_SOURCE_REVIEW.md') == '6d58568a8a5870311d2e8c1c58c9193a35ed6b746a4bacffb04e046f45a7fa23'
math_rows, human_rows = [], []
for eid, scope in scopes.items():
    variants = by_id[eid]
    m = variants[0]
    keys = json.loads(m['human_source_keys'])
    source_names = list(dict.fromkeys(catalog[k]['authors'] for k in keys))
    credit = ('; '.join(source_names) + '. Exact statement and method roles in HUMAN_FIXED_BOUNDARY_SOURCES.tsv. '
        'Grothendieck cote 29 scans 61/64 retains original statement credit. '
        'New general proof: hexagon:2611.01072v2, Claude Opus 5.5 (Anthropic), effort max, Part I and II.6; '
        'earlier Part II material: GPT-6 Astra (OpenAI), ChatGPT Pro mode. '
        'Current source-aware checks and explicit normalization clarification: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A. '
        'All valid inherited credits and historical checks retained; no novelty or human-expert claim.')
    math_rows.append({'row_id': eid, 'cluster': 'fixed original boundary: ' + eid.split(':')[-1],
        'mathematical_status': 'proved', 'checked_scope': scope,
        'relation_to_input': relations[eid] + ' Exposure: source-aware review, not independent main-statement reconstruction.',
        'proof_record': proof, 'proof_sha256': sha(R / proof),
        'comparison_record': comparison, 'comparison_sha256': sha(R / comparison),
        'credited_to': credit,
        'human_source_placement': 'Individually approved whole-entry tier (' + m['whole_entry_tier'] + '), exact human statement/component limits in APPROVED_FIXED_BOUNDARY_HUMAN_PLACEMENTS_01.json.',
        'remaining_admission_work': 'Clean main-statement reconstruction, whole-volume human census, full written proof in the chapter, chapter-level admission and both editions remain pending for this exact occurrence. Source-aware mathematical proof acceptance is recorded separately.',
        'individual_reason': reasons[eid]})
    human_rows.append({'eid': eid, 'whole_entry_tier': m['whole_entry_tier'],
        'checked_statement_scope': scope,
        'human_source_keys': '; '.join(keys),
        'human_exact_locations': '; '.join(catalog[k]['authors'] + ', ' + catalog[k]['title'] + ', ' + catalog[k]['exact_locator'] for k in keys),
        'human_component_tiers': '; '.join(k + ': (' + catalog[k]['component_tier'] + '); ' + catalog[k]['scope_actually_read'] + ' Limits: ' + catalog[k]['edition_or_scope_caveat'] for k in keys),
        'whole_statement_search': m['human_statement_relation'] + ' Input credits, held human corpus, archive, SGA/EGA, Saidi, Katz, Beauville-Laszlo, Drinfeld, Esnault-Kindler with erratum, Kerz-Schmidt, ESS and AHLS were examined as recorded. No inspected whole human proof of the arbitrary original-boundary theorem was located; exact human statements without a printed proof remain tier (a).',
        'who': m['who'] + '; root approval: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
        'raw_bindings': [{k: v[k] for k in ('source_kind','cache_line','registered_locators','registered_raw_sha256')} for v in variants]})

root_readings = [
 {'path': 'work/fixed_boundary_sources/Katz1986.txt', 'scope': '1.3.1-1.3.3, Theorem 1.4.1, full proof through 1.4.6, pp.74-81; held lines248-578'},
 {'path': 'work/fixed_boundary_sources/BeauvilleLaszlo1995.txt', 'scope': 'Entire eight-page text, theorem, Lemmas1-3, proofs, global corollary'},
 {'path': 'inputs/TOME_I_A/library/EGAIII1/EGAIII1.txt', 'scope': '5.1.1-5.1.8 and projective existence proof5.2.1-5.2.5, pp149-153; held10872-11222'},
 {'path': 'inputs/TOME_I_A/library/AC_SGA2/smf_doc-math_4_01.tex', 'scope': 'XIII2.1 full printed sketch, Cor2.2-2.4; held4881-4941'},
 {'path': 'inputs/TOME_I_A/library/SGA1/smf_doc-math_3_01.tex', 'scope': 'IX5.1-5.2 and printed deduction15799-15867; XIII2.12 full proof23461-23574; XIII5.2 full proof and5.3.0-5.3,25272-25414'},
 {'path': 'inputs/TOME_I_A/library/arXiv_1909.08992/1909.08992.tex', 'scope': 'Intro110-177; Notations205-233; Def1.1.4,L1.1.5 with proof315-342; patching definitions, Proposition1.2.3 statement and descriptive subsection1.2.4 at360-425; Def1.3.1435-457; Proposition2.5 full argument573-641; Remark3.1 and Theorem3.2 full argument648-771. Subsection1.2.4 is not a numbered proposition; original Garuti/Pries/Harbater proofs not freshly inspected.'},
 {'path': 'work/fixed_boundary_sources/Drinfeld2012.txt', 'scope': 'Entire Appendix C, pp18-19,964-1007'},
 {'path': 'inputs/TOME_I_A/library/EK2016/lefschetzNCDh.tex', 'scope': 'Section6 Th6.1,Prop6.2 complete proof,Remark6.3;473-526'},
 {'path': 'work/fixed_boundary_sources/EK2016_erratum.txt', 'scope': 'Entire one-page29September2016erratum; ample-complete-intersection hypothesis retained'},
 {'path': 'inputs/TOME_I_A/library/KerzSchmidt2010/main.tex', 'scope': 'Prop4.2 full proof, definitions,Th4.4 full proof,Rem4.5;635-774'},
 {'path': 'inputs/TOME_I_A/library/AHLS2026/arXiv-2-pit-schemes.tex', 'scope': 'Definitions and Prop2.2.3 full proof345-447; Th2.6.1 full proof1053-1080; valuation/adic convention retained'},
 {'path': 'inputs/TOME_I_A/library/ESS2021/main.tex', 'scope': 'Th1.1 statement253-273; finite-generation Proposition3.2 full proof534-545'},
 {'path': 'inputs/TOME_I_A/stacks/algebra.tex', 'scope': 'Miracle flatness full lemma and printed proof32640-32730, corroborated official tag00R4'},
]
for scan in ('061','064','068'):
    root_readings.append({'path': f'inputs/TOME_I_A/his_french/29/29_scan{scan}.tex', 'scope': 'Complete held transcription including uncertain/deleted text; no fresh visual facsimile collation'})
for r in root_readings:
    r['sha256'] = sha(W / r['path'])
web_readings = [
 {'url': 'https://stacks.math.columbia.edu/tag/0ACX', 'ref': 'turn823754292view0', 'scope': '70.16.1-70.16.3 full statements and displayed proofs'},
 {'url': 'https://stacks.math.columbia.edu/tag/0EXY', 'ref': 'turn823754292view1', 'scope': '15.116.9 full statement and printed proof, retaining explicitly omitted details'},
 {'url': 'https://stacks.math.columbia.edu/tag/037P', 'ref': 'turn148846054view0', 'scope': '10.47.8 full statement and printed proof'},
 {'url': 'https://stacks.math.columbia.edu/tag/05DT', 'ref': 'turn148846054view1', 'scope': '10.44.1-10.44.4 full statements and displayed proofs'},
 {'url': 'https://stacks.math.columbia.edu/tag/00R4', 'ref': 'turn148846054view2', 'scope': '10.128.1 full statement and printed proof'},
]
target_reads = [
 {'ref':'turn898283573view0','scope':'I.2 and beginningI.3'},
 {'ref':'turn441367717view0','scope':'I.3 complete through its end; surrounding presentation statements exposed but not adjudicated'},
 {'ref':'turn805100964view0','scope':'I.5.1-1.5.3 complete; mixed-characteristic and numerical-presentation scope not adjudicated'},
 {'ref':'turn903183059view0','scope':'II.6 through the construction near1904; source II.4 inertia calculation also read'},
 {'ref':'turn766217084view0','scope':'II.6 conclusion through1932, with exact equivariant orbit and compactness argument'},
 {'ref':'turn908859742view0','scope':'II.2 complete projective proof1423-1489; II.3 adjacent assertions exposed but not wholly adjudicated'}
]
read_receipt = {'recorded_at':stamp,'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'kind':'source-aware targeted proof check','accepted_scheme_scope':scopes['E:DOSSIER_EGA_SGA:CL-SA12-017'],
 'proof_sha256':sha(R/proof),'comparison_sha256':sha(R/comparison),
 'root_local_human_readings':root_readings,'root_web_human_readings':web_readings,
 'target_url':'https://hexagonmath.org/pdf/2611.01072v2','target_actual_readings':target_reads,
 'target_pdf_local_hash':'not available; no whole-PDF download or hash claimed',
 'other_named_reader_boundaries':'The unchanged source catalog retains the source worker and helper identities; upstream proofs not read by root are not promoted to root readings.',
 'normalization_correction_sha256':sha(D/'independent/SA12_FIXED_BOUNDARY_NORMALIZATION_ADDENDUM.md'),
 'controls_sha256':sha(D/'SA12_COSET_EQUIVARIANCE_CONTROL.json'),
 'clean_independent_main_reproof':'pending; initial search-exposure incident retained; isolated attempt active',
 'printed_admission':False,'human_expert_review':'none recorded','formal_certificate':'none'}
rp = D / 'independent/SA12_FIXED_BOUNDARY_ROOT_COMPARISON_RECEIPT.json'
assert not rp.exists(); rp.write_text(json.dumps(read_receipt,ensure_ascii=False,indent=2)+'\n')
ap = D / 'APPROVED_FIXED_BOUNDARY_BATCH_01.json'
assert not ap.exists(); ap.write_text(json.dumps({'root_review_completed':True,'approved_at':stamp,
 'approved_rows':math_rows,'root_receipt':str(rp.relative_to(R)), 'root_receipt_sha256':sha(rp),
 'strict_new_movement':{'question':'general proper original-boundary finite generation',
 'previously_unresolved_ids':['E:DOSSIER_EGA_SGA:CL-SA12-017','E:DOSSIER_EGA_SGA:SA12-11'],
 'mathematical_questions_count':1,'not_counted_again':'inherited proved positive cases and smallness; old codimension-two claim; proof comparisons and source placements'}},ensure_ascii=False,indent=2)+'\n')
hp = D / 'APPROVED_FIXED_BOUNDARY_HUMAN_PLACEMENTS_01.json'
assert not hp.exists(); hp.write_text(json.dumps({'root_approved_at':stamp,'human_placements':human_rows,
 'source_catalog_sha256':sha(D/'HUMAN_FIXED_BOUNDARY_SOURCES.tsv'),
 'source_entry_map_sha256':sha(D/'HUMAN_FIXED_BOUNDARY_ENTRY_MAP.tsv'),
 'root_receipt_sha256':sha(rp),'no_tier_c_entries':True,
 'boundary':'Five unique whole-entry placements; three exact human statements without complete printed proof, two compound consequences. No whole-volume census completion or printed admission.'},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'math_rows':len(math_rows),'human_rows':len(human_rows),'tiers':{'a':3,'d':2},
 'math_approval_sha256':sha(ap),'human_approval_sha256':sha(hp),'root_receipt_sha256':sha(rp)},indent=2))
