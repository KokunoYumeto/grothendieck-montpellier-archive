#!/usr/bin/env python3
"""Own provenance notes for Picard09. No writes, approvals, or mathematical checks."""
from pathlib import Path
import copy
import json

ROOT = Path(__file__).resolve().parents[3]
NUMBER = 9
PREFIX = 'HUMAN_PICARD_09_FINITE_TORSORS'
PAPER_KEY = 'paper_12'
PAPER_REL = 'inputs/TOME_I_B/volumes/VOL_III_C_PICARD/papers/paper_12/VOL_III_C_PICARD_papers_12.tex'
PAPER_SHA = '555e6075fee93948e501d9b0a6dff4af2e4eaa25b6a65d290a2d54bc67f8ba2a'
RECOVERY_JSON = 'SERIES_BOOK_I/TOME_I_B/records/'+PREFIX+'_RECOVERY_PAGE.json'
RECOVERY_MD = 'SERIES_BOOK_I/TOME_I_B/records/'+PREFIX+'_RECOVERY_PAGE.md'
RECOVERY = json.loads((ROOT / RECOVERY_JSON).read_text())
FETCH_LOG = 'work/tome_b_picard_provenance/PRIMARY_FETCH_09_RECOVERY_01.json'
FETCH = json.loads((ROOT / FETCH_LOG).read_text())
FETCH_BY_KEY = {x['key']: x for x in FETCH['fetches']}
assert len(FETCH_BY_KEY) == 31 and all(x['success'] for x in FETCH['fetches'])

# The preserved draft case objects use doubled presentation escapes. This one
# transformation applies only to those own prose strings, never to raw sources,
# source statements, historical payloads, hashes, or the immutable Page exports.
def own(s):
    return s.replace('\\\\', '\\')

CASES = []
for c0 in RECOVERY['cases']:
    c = copy.deepcopy(c0)
    c['text'] = own(c['text'])
    ps = c['text'].split('\n\n')
    scope = ps[0].removeprefix('Scope. ')
    route = [p for p in ps[1:] if p.startswith(('Local route read.', 'Local argument read.'))]
    limit = [p for p in ps[1:] if p.startswith(('Limit.', 'Limits.', 'Exact exclusions.'))]
    comp = [p for p in ps[1:] if p not in route + limit]
    assert len(route) == len(limit) == 1, c['label']
    CASES.append(dict(eid=c['row_id'], label=c['label'], proposed_human_tier=c['tier'],
        checked_scope_latex=scope, human_credits=c['credits'], source_keys=c['sources'],
        scope_comparison='\n\n'.join(comp), proof_route=route[0], limits=limit[0],
        access_reason=('Accessible exact human statement at the locators below; a missing printed proof would not lower its access tier.' if c['tier']=='a' else
                       'Compound statement assembled from the cited human results, with the specific extension or specialization identified in the comparison. This is not a claim of novelty and is not based on absence of a printed human proof.')))

BY_LABEL = {c['label']: c for c in CASES}
first = BY_LABEL['theorem-p12-equalizer-reduction']
first.update(proposed_human_tier='d',
    scope_comparison=r'''Grothendieck's letter to Serre, dated 18 June 1959, cote 29 PDF 125–126 (printed 124–125), explicitly asserts preservation of equalizers by the pointed torsor functor. Its preceding hypotheses specify a category globally closed under products, equalizers and images, an exact realization functor, admissible realized groups and a connected reduced base. The later handwritten PDF 141–143 (printed 140–142) imposes the corrected category conditions and states property \(I\), with a proof route and the ground-field example. PDF 139 is the earlier broader claim and is not substituted for the corrected one.

The whole current entry begins with a statement for a single pair \(u,v\), assuming that its individual equalizer \(E\) is finite locally free and admissible, without imposing global closure of an ambient category. It then derives the categorical consequence. Thus the categorical consequence has direct human coverage, whereas the complete entry isolates a pair-specific geometric reduction and assembles it with the finite-flat quotient theorem. The proposed whole-entry tier is (d) for this difference of scope. No claim is made that the consequence is new, or that absence of a fully expanded manuscript proof changes human access.''',
    proof_route=r'''The complete local proof at lines 261–296 was read. It forms the finite locally free quotient \(G/E\), identifies its orbit in \(G'\), uses the admissible component quotient to obtain a clopen support and a nilpotent closed immersion, twists by the torsor, and factors a pointed section through that orbit over the original reduced base. It then applies minimality to obtain \(E=G\) and \(u=v\). Gabriel's SGA3 V, Theorem 4.1(iv), provides the quotient infrastructure. This is a description of the supplied argument, not a newly accepted mathematical proof.''',
    access_reason=r'''Proposed (d) for the entire compound entry: the human text's globally closed category and its injectivity consequence are explicitly credited, while the local pair-specific reduction uses only admissibility of \(G,G',E\). This is a hypothesis comparison, not a downgrade for a sketch or an unprinted proof.''',
    limits=r'''The preserved Page left this boundary pending. The new recommendation follows actual additional visual reading of PDF 124–126 and renewed reading of PDF 138–143 after recovery. Both PDF and printed page numbers are specified to avoid an off-by-one locator. The original proof is untouched; this packet assigns no mathematical verdict and claims no independence.''')

BY_LABEL['proposition-p12-prorepresentability']['proof_route'] = r'''The complete proof at lines 333–369 was read. Minimum rank gives minimal permitted reductions. Property \(I\) yields equalizer lifting; the product and diagonal argument also supplies injectivity for subgroup pushout, so the functor preserves finite limits. The category of elements is cofiltered and gives pro-representability. Under the separately stated image-factorization hypotheses, minimal objects give a cofinal system and transition morphisms are faithfully flat. Both the image object and the allowed factorization arrows are required.'''
BY_LABEL['proposition-p12-nonseparated-torsor-space']['limits'] = r'''The special fibre is nonreduced. This does not contradict the separate theorem with geometrically reduced fibres. Rydh and Stacks 07S7 were first read during the outage and are now captured with actual new hashes. SGA3 V's editorial norm remark is not used as a substitute for quotient projectivity. The projectivity import is restricted to a finite discrete group over a noetherian base.'''
BY_LABEL['example-p12-real-picard-obstruction']['limits'] = r'''This packet records the local calculation and its human input without a new mathematical adjudication of the quartic or a general verdict on Mehidi–Poiret. Absence of a section is substantive. The failed web screenshots remain historical failures; after recovery the actual Raynaud PDF 25–26 and Gross–Harris PDF 4–5 images were opened and read. The recaptured Mehidi–Poiret file has a different hash and was freshly reread at PDF 1–2 and 5–8, with PDF 6–7 also viewed.'''

# Proof intervals follow the actual current file and are checked against the
# preserved original continuation receipt. No lost post-CP15 hash is invented.
PROOF_INTERVALS = {
 'theorem-p12-equalizer-reduction': (261,296),
 'theorem-p12-structure-group-descent': (1151,1220),
 'theorem-p12-etale-moduli': (1227,1407),
 'proposition-p12-prorepresentability': (333,369),
 'proposition-p12-cusp-obstruction': (381,412),
 'proposition-p12-smooth-surface-obstruction': (421,470),
 'lemma-p12-pointed-equalizer': (497,598),
 'proposition-p12-global-functions-base-field': (642,699),
 'theorem-p12-ground-field-maps': (709,715),
 'corollary-p12-pointing-conventions': (729,775),
 'lemma-p12-global-function': (785,816),
 'theorem-p12-nonfield-obstruction': (829,913),
 'corollary-p12-rational-marked-classification': (931,960),
 'proposition-p12-subgroup-descent-failure': (972,1055),
 'lemma-p12-finite-target-detector': (1072,1143),
 'proposition-p12-nonseparated-torsor-space': (1415,1459),
 'theorem-p12-finite-flat-stack': (1489,1523),
 'example-p12-real-picard-obstruction': (1543,1581),
 'proposition-p12-class-sheaf-failure': (1601,1654),
}
for c in CASES:
    c['proof_spans'] = [(PAPER_REL, *PROOF_INTERVALS[c['label']])]

GROUPED_STACKS = {
 'STACKS_QUOT': ['03BM','03BB'],
 'STACKS_DVR': ['054F','00PH'],
 'STACKS_UH': ['04DZ'],
 'STACKS_REL': ['0818','0GF6','09Y9','0BUN','03H2','0G7Y','03XX'],
 'STACKS_07S7': ['07S7'],
}
HELD_SPANS = {
 'BV': [('inputs/TOME_I_B/library/D11_BorneVistoli2015/borne_vistoli_fgs.tex',504,516),('inputs/TOME_I_B/library/D11_BorneVistoli2015/borne_vistoli_fgs.tex',675,985)],
 'HR': [('inputs/TOME_I_B/library/D11_HallRydh2019/tannakian.tex',190,245),('inputs/TOME_I_B/library/D11_HallRydh2019/tannakian.tex',1938,2015)],
 'SGA4IX': [('inputs/TOME_I_B/latex_sources/SGA4_FR/current/09/09.tex',30,279)],
 'SGA4XIII': [('inputs/TOME_I_B/latex_sources/SGA4_FR/current/13/13.tex',34,511)],
}
VISUAL_PAGES = {'G29': [124,125,126,138,139,141,142,143], 'RAYNAUD':[25,26], 'GH':[4,5], 'MP':[6,7]}
TEXT_PAGES = {'SGA3V':list(range(11,21)), 'SGA3VIIA':[1,51,52,53], 'ZHANG':list(range(6,11)),
 'RAYNAUD':[2,3,24,25,26], 'MOONEN':[1,19,20,21,22], 'GH':list(range(4,10)),
 'VELU':list(range(1,6)), 'MP':[1,2,5,6,7,8], 'HAI':[1,4,5,27,28,29],
 'MEHIDI26':[1,4,15,16,17,18,19,20], 'SGA4XII':list(range(1,31)),
 'SGA4XIV':list(range(1,8)), 'RYDH_QUOT':[1,8,9,10,11,12,13,14]}

SOURCES = []
for s0 in RECOVERY['sources']:
    s = copy.deepcopy(s0); k = s['key']
    fs = []
    if k in FETCH_BY_KEY: fs.append(FETCH_BY_KEY[k]['path'])
    elif k in GROUPED_STACKS: fs.extend(FETCH_BY_KEY['STACKS_'+t]['path'] for t in GROUPED_STACKS[k])
    if k in HELD_SPANS: fs.extend(sorted({q[0] for q in HELD_SPANS[k]}))
    if k == 'MEHIDI26': fs.extend(FETCH_BY_KEY[t]['path'] for t in ['MEHIDI_AUTHOR','MEHIDI_META'])
    assert fs,k
    for path in list(fs):
        for fetched in FETCH['fetches']:
            if fetched['path']==path and fetched.get('extracted_text_path'):
                fs.append(fetched['extracted_text_path'])
    images=[]
    if k in VISUAL_PAGES:
        stem=Path(FETCH_BY_KEY[k]['path']).stem
        images=[f'work/tome_b_picard_provenance/visual09_recovery/{stem}_pdf{n:03d}.png' for n in VISUAL_PAGES[k]]
    reading=s['read']; limit=s['limits']
    if k=='G29':
        reading='Before the outage: visual PDF 126,138–144. After recovery: visual PDF 124–126,138–139,141–143. PDF 124 is a separator; PDF 125 starts the letter to Serre dated 18 June 1959 and fixes categorical/exact-functor hypotheses, completed at PDF 126. The lower printed numbering is one below the PDF numbering. The manuscript category/equalizer statement and property I must be read with these conventions. Only newly viewed recovered images are listed below.'
        limit='The entire 217-page scan was not read. The earlier broad claim, the corrected category claim and the current single-pair reduction are distinguished. The whole first row is proposed (d) for that exact scope difference; no proof-absence downgrade is used.'
    elif k=='RAYNAUD':
        reading += ' After recovery, original PDF 25–26 were also visually read in full.'
        limit='Case 1 of Proposition 6.2.1 and the whole printed Lemma 6.2.2 argument are read. The remainder of case 2 is not completely read or claimed as an import. The formula is a relative fppf sheaf formula. Failed earlier web screenshot placeholders remain recorded separately.'
    elif k=='GH':
        reading += ' After recovery, actual original PDF 4–5 images were read in full.'
        limit='The exact local quartic is an application, not an assertion located in this source. Earlier failed web screenshots are not counted; the later successful local images are separately bound.'
    elif k=='MP':
        reading += ' The new capture differs in SHA256 from the historically recorded capture; its PDF 1–2 and 5–8 were freshly read after recovery, with PDF 6–7 visually read.'
    elif k in {'SGA4IX','SGA4XIII'}:
        limit=limit.replace('Held-file hash to be re-bound when executor returns. ','').replace('Held-file hash awaits executor re-binding.','The restored held-file bytes and exact read spans are now bound.')
    elif k.startswith('STACKS'):
        reading += ' After recovery, every listed tag header, complete statement and displayed proof was reread from its recaptured text; recursive linked proofs remain outside the declared scope.'
        limit=limit.replace('No local capture/hash yet. ','').replace('Per-tag hashes remain in capture log; not reconstructed here.','Actual recapture hashes are supplied; the lost old hashes are not invented.').replace('per-tag hashes to be recovered from existing capture log.','actual recapture hashes are supplied.').replace('capture hash awaits recovery from log.','actual recapture hash is supplied.').replace('Per-tag hashes not re-created during outage.','New actual recapture hashes are supplied; no lost old hashes are inferred.')
    elif k=='RYDH_QUOT':
        reading += ' Title and author freshly checked in the recovered PDF page 1; PDF 8–14 were then reread completely from the new capture, including the following partial section 2.4 context on page 14. Only sections 2.1–2.3 are imported here.'
        limit=limit.replace('No local capture/hash yet. ','')+' The actual recapture is now bound.'
    SOURCES.append(dict(source_key=k,full_source=s['credit']+'. '+s['title'],primary_url=s['url'],
        exact_locator=reading,printed_proof_boundary=reading,access_and_scope_boundary=limit,
        files=fs,images=images,held_spans=HELD_SPANS.get(k,[]),
        actual_text_read_pdf_pages=TEXT_PAGES.get(k,[]),actual_visual_read_pdf_pages=VISUAL_PAGES.get(k,[]),
        historical_capture_observation=dict(path=s['path'],sha256=s['sha'],status='Historical observation retained from the immutable Page; not a claim that the lost old file still exists.'),
        current_capture_keys=([k] if k in FETCH_BY_KEY else ['STACKS_'+t for t in GROUPED_STACKS.get(k,[])])))

HISTORY_FULL = [
 'checks/paper12_primary_sources_and_corrections.md',
 'checks/paper12_root_whole_source_referee_20261202.md',
 'records/paper12_primary_audit_receipt.json',
 'records/paper12_primary_fetches.json',
 'records/paper12_primary_fetches_additional.json',
 'records/paper12_additional_primary_reads_20261202.json',
 'records/paper12_relative_etale_source_recovery_20261202.json',
 'records/paper12_continuation_literature_20261202.json',
 'checks/independent_late_pointed_torsors.md',
 'checks/independent_late_pointed_torsors.receipt.json',
 'checks/pointed_torsors_root_independent_reconciliation.md',
 'checks/paper12_relative_etale_source_recovery_20261202.md',
 'records/paper12_continuation_final_reading_20261202.md',
 'records/paper12_continuation_final_receipt_20261202.json',
 'records/paper12_A_equals_k_arbitrary_reduced_addendum.md',
 'records/paper12_NEW_recovery_reconstruction_20261202.md',
 'records/paper12_root_whole_source_referee_receipt_20261202.json',
]
VREL='inputs/TOME_I_B/volumes/VOL_III_C_PICARD/'
HISTORY_READINGS=[(VREL+s,'Complete current-task reading: before outage for the first eight records; after recovery for the other nine. Historical assertions are preserved as evidence, never upgraded to current acceptance or independence.') for s in HISTORY_FULL]
LOCAL_READS=[(PAPER_REL,1,1712),(PAPER_REL.replace('.tex','_references.bib'),1,None)]
CAPTURE_LOGS=[FETCH_LOG,'work/tome_b_picard_provenance/RECOVERY_INPUT_TOME_I_B_01.json',
 'work/tome_b_picard_provenance/VISUAL_RENDER_09_RECOVERY_01.json','work/tome_b_picard_provenance/VISUAL_RENDER_09_RECOVERY_02.json']

INTRO=r'''Ce paquet propose une provenance humaine pour les dix-neuf occurrences canoniques du papier 12, après lecture intégrale de son texte, de ses dix-neuf preuves et de sa bibliographie. Deux correspondances exactes sont proposées en (a), dix-sept assemblages ou extensions en (d). Aucun (b) ou (c) n'est proposé. Les assertions humaines accessibles gardent leur crédit, même lorsqu'elles ne sont accompagnées que d'une esquisse. Les distinctions de catégories, de pointage, de base et de topologie sont conservées.

Le dossier a été interrompu par la perte de l'exécuteur après CP15. La Page privée exportée est conservée à l'identique et reste un témoignage provisoire daté. Les présents fichiers sont un nouveau dossier complet, avec les matériaux restaurés et leurs hashes effectivement calculés. Ils ne réinventent pas le fichier de sélection perdu ni ses hashes individuels non retenus.'''
INVENTORY_NOTE=r'''Les dix-neuf occurrences ont le préfixe canonique PAPER:555e6075fee9 et proviennent de deux copies intégralement identiques du même texte. Le papier ne contient aucune question exclue. La sélection initiale observait une union de 146 placements ; l'approbation ultérieure du paquet 08 a porté cette union à 159, toujours disjointe des dix-neuf cibles. Le code recontrôle l'union au moment réel du gel. Les relations E du crosswalk restent des antécédents explicites, sans fusion d'identités.'''
HISTORY_NOTE=r'''Vingt relations CE exactes relient les dix-neuf cibles à l'historique. Les dix-neuf événements de lecture globale de l'ancien papier et la lecture SGA4 distincte sont conservés avec leurs payloads originaux. Trois résultats contextuels supplémentaires concernent le papier 04 parce que leur nom de lecteur contient « paper12 » ; ils sont conservés comme contexte, sans les attacher aux cibles. Les quatorze lignes d'antécédents ont également été lues en entier. Le dernier reçu original permet de comparer réellement les dix-neuf hashes de preuve au texte restauré ; il ne s'agit pas de hashes post-CP15 inventés.

L'ancien essai statement-only demeure incomplet pour l'obstruction générale en caractéristique positive et pour la borne uniforme nécessaire à la quasi-compacité du module étale. Les suivis après exposition, l'extension aux bases localement noethériennes et les lectures des sources sont distincts. Les reconstructions historiques de fichiers perdus demeurent des reconstructions déclarées. Aucun ancien PASS, aucune expérience finie ni aucun compte de tests ne devient une preuve nouvelle dans ce paquet.'''
SEARCH_NARRATIVE=r'''Ordre suivi : crédits et bibliographie des entrées ; bibliothèque humaine fournie, dont les sources TeX Borne–Vistoli, Hall–Rydh et SGA4 ; sources primaires précisément citées ; recherches web bornées pour les originaux et la provenance. Les tags Stacks, les textes Numdam et les pages d'auteurs fournissent les imports indiqués. Nori reste crédité, avec Zhang comme texte humain actuellement accessible. Les recherches infructueuses ne fondent aucun (c). La recherche ne constitue pas une enquête exhaustive de nouveauté.'''
EXPOSURE_NARRATIVE=r'''Les textes et comptes rendus propres sont explicitement produits par IA. Leurs noms de modèles, modes, efforts exposés ou non, dates et résultats sont conservés dans les payloads hérités. La présente lecture est source-aware et n'est pas une reconstruction indépendante. Les résultats de recherche ont montré des extraits Hexagon, un dépôt Zenodo récent et des cours openmaths ; leurs corps n'ont pas été ouverts ni utilisés comme provenance humaine. Les nouveaux dossiers isolés TAU et IGUSA n'ont pas été lus. Aucun sous-agent supplémentaire et aucun upload n'ont été lancés pour ce paquet.'''
SEARCHES=[
 dict(order=1,kind='input credits',scope='Whole paper12, bibliography, 19 CROSSWALK rows and 14 OUR_EARLIER_WORK rows; existing source receipts.',result='Exact source locators retained and refined.'),
 dict(order=2,kind='attached human library',scope='Held Borne–Vistoli, Hall–Rydh, SGA4 IX/XIII; bibliography and manuscript-credit comparison.',result='Human text bodies read at the bound intervals. No earlier AI row promoted to human provenance.'),
 dict(order=3,kind='open primary sources',scope='Official Grothendieck scans; Polo human SGA3 edition; published Zhang; Numdam Raynaud and Gross–Harris; author quotient chapters and Rydh; published Hai–dos Santos and Mehidi–Poiret; official Stacks tags.',result='Exact scopes and proof-reading boundaries recorded in SOURCE_RECEIPTS.'),
 dict(order=4,kind='bounded web source recovery and provenance',scope='Nori 1982 original; SGA4 XII/XIV original/retype; Vélu 1971 original/translation; Sara Mehidi 2026 v2 official author and arXiv metadata.',result='Access limitations retained; no global novelty inference.'),
] + RECOVERY['offline_addendum']['searches']
ACCESS_FAILURES=[
 dict(url='https://repository.ias.ac.in/36451/1/36451.pdf',observed_result='404 in the pre-recovery current run',current_read_claim=False),
 dict(url='historical IAS routes',observed_result='403; no access restriction bypassed',current_read_claim=False),
 dict(url='https://link.springer.com/content/pdf/10.1007/BF02967978.pdf',observed_result='HTML cookie page rather than PDF',current_read_claim=False),
 dict(url='SGA4 original-scan mirrors',observed_result='503/404; identified human retype read instead',current_original_scan_read_claim=False),
 dict(url='Vélu original French 1971',observed_result='Original scan not located; complete Ghitza translation read',current_original_scan_read_claim=False),
 dict(url='web screenshots of Raynaud and Gross–Harris during outage',observed_result='Text placeholders; not counted as visual reading. Successful later local images are separately bound.',current_read_claim=False),
]
REJECTED_SOURCES=[dict(locator=x,exposure='Incidental search snippets only; bodies not opened; no human credit') for x in ['hexagonmath.org/2612.00004v4','hexagonmath.org/2611.01317v1','Zenodo21783548','recent openmaths.org courses']]
EXPOSURES=[dict(kind='supplied AI manuscript and historical checks',scope='Whole current paper and bibliography, full bound historical readings, crosswalk and event payloads',independent=False),
 dict(kind='incidental web snippets',items=REJECTED_SOURCES,independent=False),
 dict(kind='human primary inputs',scope='Only exact sources and actual bounded readings listed in SOURCE_RECEIPTS',independent=False),
 dict(kind='private Page recovery',scope='Exact own notes recovered and exported; provisional draft is immutable; final corrections are additive',independent=False)]
