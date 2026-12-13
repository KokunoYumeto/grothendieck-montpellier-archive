"""Bind the additional sixteen already-checked A occurrences to their text.

This creates family-local handoff files only.  It does not mutate any
central register, approve a new theorem, or rewrite a historical check.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'records/C2_INTEGRATION'
CHAPTER = '11_finite_covers_additional.tex'
NOW = datetime.now(timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/integrate_tome_b'

GROUPS = {
    'c2finite:direct-image': ['E:DOSSIER_EGA_SGA:CL-SA12-003', 'E:DOSSIER_EGA_SGA:SA12-4'],
    'c2finite:hom-finite': ['E:DOSSIER_EGA_SGA:CL-SA12-005', 'E:DOSSIER_EGA_SGA:SA12-6'],
    'c2finite:torsor-restriction': ['E:DOSSIER_EGA_SGA:CL-SA12-004', 'E:DOSSIER_EGA_SGA:SA12-5'],
    'c2finite:small-not-fg': ['E:DOSSIER_EGA_SGA:SA12-8'],
    'c2finite:affine-as': ['E:DOSSIER_EGA_SGA:SA12-9'],
    'c2finite:curve-to-scheme': ['E:DOSSIER_EGA_SGA:CL-SA12-009', 'E:DOSSIER_EGA_SGA:SA12-81', 'E:DOSSIER_EGA_SGA:MP-SA12-03'],
    'c2finite:prime-generation': ['E:DOSSIER_EGA_SGA:CL-SA12-011'],
    'c2finite:prime-presentation': ['E:RESEARCH_SA12:D:prime-to-p'],
    'c2finite:prime-product': ['E:DOSSIER_EGA_SGA:CL-SA12-015'],
    'c2finite:full-product-surjective': ['E:DOSSIER_EGA_SGA:CL-SA12-016'],
    'c2finite:mixed-as-product': ['E:DOSSIER_EGA_SGA:SA12-27'],
}

BIB = {
    'c2finite:Deglise': r'''\bibitem{c2finite:Deglise}
Frédéric Déglise, \emph{Le théorème de finitude pour les coefficients non abéliens},
Astérisque 363--364 (2014), Exposé~XXI, pp.~529--553.
Gabber's degree-zero theorem is Theorem~1.1, p.~529; its proof is \S2,
pp.~530--535. The earlier 2007 draft explicitly credits Ofer Gabber.
\url{https://www.numdam.org/item/AST_2014__363-364__529_0/}.''',
    'c2finite:SGA4': r'''\bibitem{c2finite:SGA4}
M.~Artin, A.~Grothendieck and J.-L.~Verdier (eds.),
\emph{Théorie des topos et cohomologie étale des schémas} (SGA~4),
Tomes~1--3, Lecture Notes in Mathematics 269, 270 and 305,
Springer, 1972--1973. Exposé~IV by A.~Grothendieck and J.-L.~Verdier,
\S9.5, Theorem~9.5.4(a), pp.~464--466; Exposé~VIII by A.~Grothendieck,
Theorem~6.3 and \S6.5, pp.~391--393; Exposé~IX by M.~Artin,
Lemma~2.2, Definition~2.3 and Proposition~2.4, pp.~8--10.
Page numbers belong to the respective original volumes.''',
    'c2finite:HaradaHiranouchi': r'''\bibitem{c2finite:HaradaHiranouchi}
Shinya Harada and Toshiro Hiranouchi,
\emph{Smallness of fundamental groups for arithmetic schemes},
Journal of Number Theory 129 (2009), 2702--2712;
arXiv:0803.2096v3, \S2, Proposition~2.3, Proposition~2.4,
Lemmas~2.6--2.7, pp.~3--5. The proof of the extension lemma
is credited there to Makoto Matsumoto.
\url{https://arxiv.org/abs/0803.2096}.''',
    'c2finite:Helbig': r'''\bibitem{c2finite:Helbig}
Patrick Helbig, \emph{On small profinite groups},
arXiv:1511.08760v2 (28 December 2015),
Corollary~3.8, Proposition~3.13 and Example~3.14(ii), pp.~6--7;
published in Journal of Group Theory 20 (2017), 987--997.
\url{https://arxiv.org/abs/1511.08760}.''',
    'c2finite:SGA7': r'''\bibitem{c2finite:SGA7}
Michèle Raynaud, \emph{Propriétés de finitude du groupe fondamental},
SGA~7~I, Exposé~II, Lecture Notes in Mathematics 288,
Springer, 1972, Theorem~2.3.1, p.~27, and proof pp.~27--30.
The characteristic-zero case includes all connected finite-type schemes.
The supplied French transcription is used at these exact locators.''',
    'c2finite:Orgogozo': r'''\bibitem{c2finite:Orgogozo}
Fabrice Orgogozo, \emph{Altérations et groupe fondamental premier à $p$},
Bulletin de la Société Mathématique de France 131 (2003), no.~1,
123--147. Proposition~4.7 and Lemma~4.8, pp.~140--142;
Theorems~4.10--4.11 and proofs, p.~143.
\url{https://www.numdam.org/item/BSMF_2003__131_1_123_0/}.''',
    'c2finite:OrgogozoErratum': r'''\bibitem{c2finite:OrgogozoErratum}
Fabrice Orgogozo, \emph{Erratum et complément à l'article
« Altérations et groupe fondamental premier à $p$ »},
HAL hal-00196631, version~1, 13 December 2007,
three-page appended erratum and complement, \S1, p.~1.
\url{https://hal.science/hal-00196631v1}.''',
    'c2finite:ScholzeWeinstein': r'''\bibitem{c2finite:ScholzeWeinstein}
Peter Scholze and Jared Weinstein,
\emph{Berkeley Lectures on $p$-adic Geometry},
Annals of Mathematics Studies 207, Princeton University Press, 2020,
Example~16.1.1, pp.~140--141.
\url{https://people.mpim-bonn.mpg.de/scholze/Berkeley.pdf}.''',
}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_json(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

assigned = {r['row_id']: r for r in json.loads((OUT/'B_WORKER_ASSIGNED_ROWS.json').read_text())}
existing = json.loads((OUT/'UNIT_MANIFEST_B_WORKER.json').read_text())
old_clusters = {c for _, _, clusters in existing for c in clusters}
raw = {r['entry']['eid']: r for r in json.loads((OUT/'B_WORKER_ADDITIONAL_RAW_BINDINGS.json').read_text())}
proofs = {}
bindings = []
manifest = []
events = []
entry_maps = {}
for name in ['HUMAN_ARITHMETIC_ENTRY_MAP.tsv',
             'HUMAN_CONSTRUCTIBLE_FINITE_COVERS_ENTRY_MAP.tsv',
             'HUMAN_PRIME_TO_P_PRODUCT_ENTRY_MAP.tsv']:
    for row in csv.DictReader((ROOT/'records'/name).open(), delimiter='\t'):
        entry_maps[row['eid']] = row

for label, ids in GROUPS.items():
    clusters = []
    for eid in ids:
        row = assigned[eid]
        clusters.append(row['cluster'])
        assert row['cluster'] not in old_clusters
        for field in ['proof', 'comparison']:
            path = ROOT / row[field+'_record']
            actual = sha(path)
            assert actual == row[field+'_sha256'], (eid, field)
            proofs[row[field+'_record']] = actual
        m = entry_maps[eid]
        bindings.append({
            'row_id': eid, 'cluster': row['cluster'],
            'printed_label': label, 'chapter_filename': CHAPTER,
            'checked_scope': row['checked_scope'],
            'historical_event_id': row['event_id'],
            'historical_recorded_at': row['recorded_at'],
            'historical_proof_record': row['proof_record'],
            'historical_proof_sha256': row['proof_sha256'],
            'historical_comparison_record': row['comparison_record'],
            'historical_comparison_sha256': row['comparison_sha256'],
            'whole_entry_tier': m['whole_entry_tier'],
            'source_entry_map_row': m,
            'original_index_line': raw[eid]['index_line'],
            'original_raw_text_sha256': raw[eid]['raw_text_sha256'],
            'scope_relation': 'Exact required statement compared with restored approved scope and original index statement; shared labels are explicitly mapped. No stronger general Noetherian torsor theorem or three-way curve equivalence is separately admitted.',
        })
    manifest.append([label, CHAPTER, clusters])
    events.append({
        'statement_id': label, 'date': NOW, 'who': WHO,
        'type': 'source-aware exact-scope integration comparison',
        'outcome': 'pass at the restored assigned scope; central build pending',
        'row_ids': json.dumps(ids, ensure_ascii=False),
        'scope': 'Complete inherited approved proof records read; actual proof/comparison hashes verified; original sixteen index statements matched; current bounded primary-source reads and full source-aware mathematical comparison recorded. No independent, human-expert or formal credit.',
    })

text = (ROOT/'chapters'/CHAPTER).read_text()
labels = re.findall(r'\\label\{([^}]+)\}', text)
assert len(labels) == len(set(labels))
assert all(label in labels for label in GROUPS)
assert text.count(r'\begin{proposition}') == len(GROUPS) == text.count(r'\begin{proof}')
stack = []
for kind, name in re.findall(r'\\(begin|end)\{([^}]+)\}', text):
    if kind == 'begin': stack.append(name)
    else: assert stack.pop() == name
assert not stack
existing_bib = (ROOT/'TOME_BIBLIOGRAPHY.tex').read_text()
all_bib_keys = set(re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}', existing_bib)) | set(BIB)
citations = {k for group in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}', text) for k in group.split(',')}
assert not citations - all_bib_keys, citations - all_bib_keys
assert len(bindings) == 16
assert len({r['row_id'] for r in bindings}) == 16

write_json('UNIT_MANIFEST_B_WORKER_ADDITIONAL.json', manifest)
write_json('B_WORKER_ADDITIONAL_BIBITEMS.json', BIB)
write_json('B_WORKER_ADDITIONAL_EXACT_BINDINGS.json', bindings)
with (OUT/'B_WORKER_ADDITIONAL_CURRENT_CHECK_EVENTS.tsv').open('w') as stream:
    writer = csv.DictWriter(stream, fieldnames=list(events[0]), delimiter='\t')
    writer.writeheader(); writer.writerows(events)

receipt = {
    'created_at': NOW, 'who': WHO,
    'kind': 'Source-aware integration of sixteen already-decided occurrences',
    'chapter': 'chapters/'+CHAPTER,
    'chapter_sha256': sha(ROOT/'chapters'/CHAPTER),
    'characters': len(text),
    'assigned_occurrences': 16, 'canonical_main_units': 11,
    'tier_counts_on_exact_16_occurrence_scope': {
        t: sum(r['whole_entry_tier'] == t for r in bindings) for t in ['a','b','c','d']
    },
    'actual_historical_proof_and_comparison_hashes_verified': proofs,
    'original_archive': '/tmp/series_book_i_c2/recovery/TOME_I_A.zip',
    'original_archive_sha256': '797c8f33f9f050137d04e9c9c87b5da969c2c8b716ecfaf1702f35553fbb7e2f',
    'source_records': 'B_WORKER_ADDITIONAL_RAW_BINDINGS.json',
    'current_primary_reads': 'B_WORKER_ADDITIONAL_PRIMARY_READS.json',
    'methods_preserved': [
        'Gabber degree-zero input with explicit affine-local reduction; no R1 theorem substituted.',
        'Common finite connected stratification and faithful geometric fibres for finite Hom.',
        'Full open/closed fibre-product torsor gluing, equivariance, stalk criterion and Noetherian induction; finite-component route also retained.',
        'Finite homomorphisms, arbitrary finite coefficient actions via semidirect products, and the distinct-prime product counterexample.',
        'Artin--Schreier monic étale algebras, pole-order connectedness and distinction even for unpointed covers.',
        'Smallness under extensions by the explicit centralizer cocycle argument, finite-index invariance, constant covers, geometric/arithmetic exactness, descent of all components and characteristic-zero Raynaud input.',
        'Orgogozo theorem applications at exact hypotheses; corrections credited with original article. These known human theorems are imported, not claimed newly reproved.',
        'Full-product section argument and explicit mixed Artin--Schreier witness with both axis restrictions.',
    ],
    'scope_limits': [
        'No new statement-only reconstruction, human expert review or formal certificate.',
        'Sixteen previously approved occurrences only; the distinct SA12-11 fixed-boundary quotient is untouched.',
        'No separate admission of the stronger general-Noetherian torsor theorem or the three-condition curve equivalence.',
        'The original source records and historical checked_at values remain unchanged.',
        'No central metadata or build files edited by this worker; compilation, actual printed numbers and page review belong to the central A integrator.',
        'Classical imported results are cited at exact locators; not every dependency of those human proofs has been recursively reproved.',
    ],
    'structural_verification': {
        'unique_labels': True, 'proposition_proof_pairs': 11,
        'environments_balanced': True,
        'citation_keys_resolved_against_existing_and_handoff_bib': True,
        'all_16_occurrences_have_exact_disjoint_cluster_bindings': True,
        'lualatex_compilation_by_this_worker': False,
        'visual_review_by_this_worker': False,
    },
}
write_json('B_WORKER_ADDITIONAL_INTEGRATION_RECEIPT.json', receipt)
print(json.dumps({'created_at': NOW, 'occurrences': 16, 'units': 11,
                  'chapter_sha256': receipt['chapter_sha256'],
                  'tier_counts': receipt['tier_counts_on_exact_16_occurrence_scope']}, ensure_ascii=False))
