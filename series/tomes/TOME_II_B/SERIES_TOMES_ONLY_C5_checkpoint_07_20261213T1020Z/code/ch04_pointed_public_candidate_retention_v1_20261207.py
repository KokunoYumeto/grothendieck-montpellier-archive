"""Retain the frozen, uninstalled pointed-fibration text and actual root review."""
from pathlib import Path
import datetime, hashlib, json, os, shutil, stat

R = Path(__file__).resolve().parents[1]
S = R.parent / 'offline_exact_20261207/pointed_fibration_public_candidate_20261207T005707Z'
D = R / 'records/CH04_POINTED_FIBRATION_PUBLIC_CANDIDATE_V1_20261207'
def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(p):
    b = p.read_bytes()
    return {'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest(),
            'mode': stat.S_IMODE(p.stat().st_mode)}
started = now()
census = S / 'FINAL_PUBLIC_CANDIDATE_CENSUS.json'
assert ident(census)['sha256'] == 'a8494c9687304aa4ab26b0ea4ef8848761c27b3aac947178e5c7f9646ca49c1c'
declared = json.loads(census.read_bytes())['packet_files_excluding_this_census']
expected = {x['file']: x for x in declared}
assert set(p.name for p in S.iterdir()) == set(expected) | {census.name}
assert not D.exists()
D.mkdir()
copies = []
for p in sorted(S.iterdir()):
    assert p.is_file() and not p.is_symlink()
    if p.name in expected:
        assert all(ident(p)[k] == expected[p.name][k] for k in ('bytes', 'sha256'))
    q = D / p.name
    shutil.copy2(p, q)
    assert ident(p) == ident(q)
    copies.append({'path': q.relative_to(R).as_posix(), **ident(q)})
review = {
    'actual_recorded_utc': now(), 'reviewer': 'root; GPT-6 Astra (OpenAI), ChatGPT Pro; effort not separately exposed; TOME_II_B',
    'review_scope': 'Root read the entire final public TeX in three bounded outputs covering lines 1 through end, after its earlier first derivation and full fresh-proof, exposed-audit and finite-extension-repair reviews. Root also read the full packet census and integration notes. This does not claim a new independent reproof of the exposed text.',
    'public_candidate': {'path': '04_surface_pointed_fibrations.tex', **ident(D / '04_surface_pointed_fibrations.tex')},
    'mathematical_decision': 'ACCEPT the public proof content, subject to the separate installation, exact-statement metadata, primary-source binding, dual-build and visual publication gates. The criterion has two distinct complete methods: the product hypersurface construction and the repaired Jacobian route.',
    'decisive_points': [
        'The pointed starting surface comes from the independently rebuilt prescribed-zeta criterion, specialized to B=1 and n1=1; the inherited circular dependency is not used.',
        'Two disjoint smoothness strata are combined through exact finite first jets and a limiting tail inequality. No independence of infinite events is assumed.',
        'The full geometric fundamental group, coherent H1, actual section, generic geometric integrality, canonical very ampleness, numerical growth and degree-n transfer are all printed.',
        'The finite-extension lemma uses a fixed parent and a closed fiber of growing residue degree; uniform Lang-Weil constants depend on a fixed relative embedding, fiber degree and dimension. A union bound then gives one section-containing smooth cut.',
        'The successive cuts preserve the section and their original polarization; only the final degree grows for the required Chern slope and genus.',
        'The conjugate primitive sum is actually Frobenius_k-fixed. A divisor is produced over k before base change to F, and the positive pushforward coefficient recovers the original class. No Tate hypothesis over F is inserted.'
    ],
    'scope_limits': ['No new mathematical computation was executed by this retention.',
        'No stronger prescribed-jet, prime-to-degree or separability assertion is admitted.',
        'No canonical public source or master was changed; no build was run.',
        'IDX-07309 remains pending public integration; Chapter 4 remains unadmitted.'],
    'copies': copies, 'actual_started_utc': started,
}
p = D / 'ROOT_RETENTION_AND_PUBLIC_TEXT_REVIEW.json'
with p.open('x', encoding='utf-8') as f:
    json.dump(review, f, ensure_ascii=False, indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())
print(json.dumps({'actual_completed_utc': now(), 'retained_files': len(copies),
                  'candidate': ident(D / '04_surface_pointed_fibrations.tex'),
                  'root_receipt': ident(p), 'canonical_installation': False}, indent=2))
