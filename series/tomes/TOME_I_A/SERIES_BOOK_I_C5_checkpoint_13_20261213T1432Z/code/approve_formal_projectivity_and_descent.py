#!/usr/bin/env python3
"""Record completed root mathematical reviews, then bind their exact artifacts.

Hashes establish identity, not mathematical correctness. The root read and
reasoning described in the reviews preceded execution of this script.
"""
from pathlib import Path
import argparse, datetime, hashlib, json

R = Path(__file__).resolve().parents[1]
W = R.parents[1]
D = R / 'records'
I = D / 'independent'
P = argparse.ArgumentParser()
P.add_argument('which', choices=['projectivity', 'descent'])
P.add_argument('--verify-only', action='store_true')
args = P.parse_args()

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def th(s): return hashlib.sha256(s.encode()).hexdigest()
def readj(p): return json.loads(p.read_text())
def verify(a, frozen=False):
    p = Path(a['path'])
    assert sha(p) == a['sha256'], p
    if 'bytes' in a: assert p.stat().st_size == a['bytes'], p
    if frozen: assert p.stat().st_mode & 0o777 == 0o444, p
def freeze(p, content):
    assert not p.exists(), p
    p.write_text(content if isinstance(content, str) else json.dumps(content, ensure_ascii=False, indent=2)+'\n')
    p.chmod(0o444)
    return sha(p)
def block(p, lo, hi): return b''.join(p.read_bytes().splitlines(keepends=True)[lo-1:hi])

cache = (W/'work/input_registration_cache/SOURCE_RECORDS.jsonl').read_text().splitlines()
credit_record = D/'HUMAN_DELIGNE_VARIANTS_01_CREDITS.json'
human_approval = D/'APPROVED_DELIGNE_VARIANTS_HUMAN_PLACEMENTS_01.json'
stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
identity = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root'
base_credit = ('Historical human and AI credits are preserved version by version in '
    'HUMAN_DELIGNE_VARIANTS_01_CREDITS.json and its library/integration/paper bindings; '
    'earlier checks remain separate events. Fresh statement-only reconstruction: '
    'GPT-6 Astra (OpenAI), ChatGPT Pro mode; named isolated worker. '
    'Source-aware root comparison and finite controls: same model and mode, /root. ')

if args.which == 'projectivity':
    stem = 'DELIGNE_FORMAL_PROJECTIVITY_ISOLATED'
    comp_receipt = I/(stem+'_SOURCE_AWARE_RECEIPT.json')
    assert sha(comp_receipt) == '869d3a2f96cb94e6d214a273d1afa4a88876e8f3d2a62f6a7353ea95cc718222'
    packet = readj(comp_receipt)
    artifacts = packet['artifacts'] + packet['all_six_independent_artifacts_unchanged'] + packet['source_and_metadata_capture_manifest']
    for a in artifacts: verify(a, True)
    bindings_path = I/(stem+'_SOURCE_AWARE_BINDINGS.json')
    bindings = readj(bindings_path)
    target = bindings['target']
    verify(target['whole_file'])
    target_path = Path(target['whole_file']['path'])
    for key in ['proposition_statement', 'proposition_proof', 'continuous_ext_statement', 'continuous_ext_proof']:
        a = target[key]; data = block(target_path, *a['lines'])
        if key.endswith('_statement'): data = data.strip()
        assert hashlib.sha256(data).hexdigest() == a['sha256'], key
    all_cache = []
    for variant in bindings['variants']:
        for a in variant['known_raw_variants']:
            original = json.loads(cache[a['registration_cache_line']-1])
            assert original['row_id'] == variant['row_id']
            assert th(original['raw_text']) == a['raw_text_sha256']
            all_cache.append(a['registration_cache_line'])
    aliases = []
    for variant, expected_whole, stmt, prooflines in [
        (bindings['variants'][0], 'a2e9a6c5a2084531409d15677ed2964fe63a21e3faf7c38a754b9267366c8e8b', [199,201], [202,217]),
        (bindings['variants'][1], '834f8b2ba46f0400531243073b47b5805ffe4636307cc33a4aec548929c33112', [195,197], [198,213])]:
        original = json.loads(cache[variant['known_raw_variants'][0]['registration_cache_line']-1])
        for rel in original['imported_assertions']['source_paths']:
            p = W/'inputs/TOME_I_A'/rel
            assert sha(p) == expected_whole
            assert hashlib.sha256(block(p,*stmt).strip()).hexdigest() == target['proposition_statement']['sha256']
            assert hashlib.sha256(block(p,*prooflines)).hexdigest() == target['proposition_proof']['sha256']
            aliases.append({'path':str(p), 'sha256':sha(p), 'statement_lines':stmt, 'proof_lines':prooflines})
    proof = I/(stem+'_FINAL_PROOF_V2.md')
    initial = I/(stem+'_INITIAL_ATTEMPT.md')
    comparison = I/(stem+'_SOURCE_AWARE_COMPARISON.md')
    controls = D/'FORMAL_PROJECTIVITY_CONTROLS.json'
    control_code = R/'code/check_formal_projectivity_controls.py'
    rows = [a['row_id'] for a in bindings['variants'][:3]]
    scope = (r'For a local map of Noetherian local rings \((A,\mathfrak m)\to(B,\mathfrak n)\) and finite '
        r'\(B\)-module \(M\) with its \(\mathfrak n\)-adic topology, formal projectivity over the '
        r'\(\mathfrak m\)-adic base, tested against discrete modules killed by open base ideals, '
        r'is equivalent to \(A\)-flatness. For each prescribed \(q\ge r\ge1\), an open '
        r'\(A\)-submodule \(W\) satisfies \(\mathfrak m^qM\subseteq W\subseteq\mathfrak n^rM\), '
        r'with \(M/W\) free over \(A/\mathfrak m^q\), possibly of infinite rank. '
        r'No completeness of \(A\), finiteness of \(M\) over \(A\), or flatness of \(B\) is assumed.')
    review = r'''# Root review of formal projectivity and prescribed strict quotients

The root read the full initial attempt, the full final V2, all three independent
freeze receipts, the full authorized comparison, bindings and exposure account,
and the target's complete proposition and proof. The initial and both finals
precede the first target exposure. V2 only clarifies the zero-rank case before
that exposure. The full proof at its stated scope is accepted.

## Mathematical reasons

The independent proof first lifts through a minimal free cover over
\(A/\mathfrak m^q\); the nilpotence argument is valid for arbitrary-rank modules.
Surjectivity supplies an open kernel inside \(\mathfrak n^rM\). Conversely,
for a finitely generated ideal \(I\subset A\), Artin--Rees bounds
\(I\cap\mathfrak m^q\). The kernel of \(I\otimes_A M\to M\) is then in
every \(\mathfrak n^r(I\otimes_A M)\). This module is finite over \(B\), so
Krull intersection gives zero. The finite-ideal criterion proves flatness.

Flatness produces strict quotients after reduction to an Artinian base. An
adapted basis of a finite flag in the residue vector space, followed through
the Artin--Rees bounds and the nilpotent maximal-ideal filtration, gives an open
free direct summand. The quotient is free even when its rank is infinite.
The prescribed \(q\) is never enlarged. The condition \(q\ge r\) supplies
\(\mathfrak m^qM\subseteq\mathfrak n^rM\). Strict quotients then lift every
continuous map in the required discrete test category.

The source target uses continuous Ext, pro-Tor, and the local flatness criterion
for the equivalence; its strict-quotient flag is the independent flag with its
index direction reversed. The target's continuous-Ext lemma was read as a
source-aware dependency. It is not classified as independently reconstructed,
nor separately adjudicated here. Stacks 0EGU is used as a pro-isomorphism, not
as a termwise homology isomorphism.

## Human readings and scope

The root directly opened and read the complete statements and proofs of Stacks
0523, 0EGU, 00MK and 051F, respectively
https://stacks.math.columbia.edu/tag/0523,
https://stacks.math.columbia.edu/tag/0EGU,
https://stacks.math.columbia.edu/tag/00MK,
https://stacks.math.columbia.edu/tag/051F.
The earlier root EGA 19.2 and Deligne human-source review remains recorded in
the approved Deligne provenance packet. The worker's fresh image collation is
credited to that worker, not claimed again as a root visual reading.
The Stacks README declares revision d3e53496bbd24b82a1d87ce513c913923ebbebb2;
the earlier inherited short revision is corrected additively.

The original older volume statements assert the equivalence alone. Their
complete cached texts were read and are specializations of this proof. The
strict bounds are additional current content. The dossier row ending in
C-SA23-ega-060 remains held: its older 4000-character record is truncated.
The full current variant does not reconstruct the missing suffix. Physical
alias statement and proof bytes are reverified; their mathematical content is
identical to the complete current block read by the root. No absent older
physical proof is claimed as newly read.

## Controls and boundaries

The root wrote and ran the definition-based control program. Its 672 finite
monomial cases verify the fixed bounds, openness and free-quotient basis.
A dual-number free module gives the expected identity lifts; its residue
module gives none and is nonflat. The reversed-bound example fails, and an
open base submodule need not be a target submodule. These computations test
mechanisms and adverse cases; they do not certify the infinite theorem.

Three exact inventory occurrences are approved. This is one completed
independent main proof group, three occurrences. It is additional verification
of inherited asserted theorems and is not strict progress-review movement.
No whole chapter is admitted or printed by this decision.
'''
    reasons = [
        'The standalone strict-projectivity proposition is covered at its full fixed-q scope by the independently frozen proof; exact source bytes and its distinct credit record are retained, pending chapter admission.',
        'The prepared first-version strict-projectivity proposition has the same checked statement and proof bytes; its historical occurrence is separately retained and awaits chapter admission.',
        'The older volume equivalence and the stronger linked current strict-quotient statement are both covered at their own quantifiers; older proof access is not invented, and chapter placement remains pending.']
    relations = [
        'Exact standalone statement and complete proof physically rehashed and matched to the current block read in full.',
        'Exact prepared-v1 statement and complete proof physically rehashed and matched; inherited version-specific metadata preserved.',
        'Two complete older raw statements assert only the equivalence; the complete current paper variant adds prescribed strict bounds. Each is separately bound.']
    credit = base_credit + ('Human equivalence assertion: Pierre Deligne, letter to Grothendieck, 17 October 1966, scan 065. '
        'Definitions and background: Grothendieck with Dieudonne, EGA IV, chapter zero, 19.2. '
        'Human proof components: Stacks Tags 0523, 0EGU, 00MK, 051F. '
        'Isolated worker /root/deligne_formal_projectivity_isolated. Full current strict strengthening retains tier (d).')
    extra = {'independent_initial_freeze_utc':'2026-12-10T06:56:06.017807Z',
        'independent_final_freeze_utc':'2026-12-10T07:01:28.458528Z',
        'first_target_exposure_utc':'2026-12-10T07:03:35.947065Z',
        'held_row':'E:DOSSIER_EGA_SGA:C-SA23-ega-060',
        'held_row_adjudicated':False,'alias_physical_bindings':aliases,
        'root_live_source_refs':['turn175131064view0','turn175131064view1','turn175131064view2','turn175131064view3'],
        'source_aware_auxiliary_lemma_separately_adjudicated':False}
    cluster = 'DELIGNE_FORMAL_PROJECTIVITY_AND_PRESCRIBED_STRICT_QUOTIENTS'
else:
    stem = 'FORMAL_SMOOTH_DESCENT_ISOLATED'
    comp_receipt = I/(stem+'_COMPARISON_FREEZE.json')
    assert sha(comp_receipt) == '054585166ca74c9bdb74d77af400f741b9f4f10dbfc538cdad2203d889709ca5'
    packet = readj(comp_receipt)
    artifacts = packet['unchanged_original_freezes'] + packet['new_read_only_artifacts'] + packet['outside_series_capture_inventory']
    for a in artifacts: verify(a, True)
    bindings_path = I/(stem+'_VARIANT_BINDINGS.json')
    bindings = readj(bindings_path)
    all_cache = []
    for a in bindings['rows']:
        p = W/a['source']; assert sha(p) == a['whole_file_sha256']
        assert hashlib.sha256(block(p,*a['environment_lines'])).hexdigest() == a['environment_sha256']
        assert hashlib.sha256(block(p,*a['environment_lines']).strip()).hexdigest() == a['registered_raw_text_sha256']
        assert hashlib.sha256(block(p,*a['proof_lines'])).hexdigest() == a['proof_sha256']
        original = json.loads(cache[a['source_record_cache_line']-1])
        assert original['row_id'] == a['row_id']
        assert th(original['raw_text']) == a['registered_raw_text_sha256']
        all_cache.append(a['source_record_cache_line'])
    for a in bindings['additional_alias_files_rehashed']: verify(a)
    proof = I/(stem+'_FINAL.md')
    initial = I/(stem+'_INITIAL.md')
    comparison = I/(stem+'_COMPARISON.md')
    v2 = I/(stem+'_FINAL_V2.md')
    raw = proof.read_bytes()
    assert raw.count(b'\x0b') == 1 and raw[3240:3246] == b'\x0barphi'
    assert v2.read_bytes() == raw[:3240]+b'\\v'+raw[3241:]
    controls = D/'FORMAL_SMOOTH_DESCENT_CONTROLS.json'
    control_code = R/'code/check_formal_smooth_descent_controls.py'
    rows = [a['row_id'] for a in bindings['rows']]
    scope = (r'For a continuous map of linearly topologized rings \(A\to B\), with the specified induced '
        r'topologies on \(A^{\prime}\) and \(B^{\prime}=B\otimes_A A^{\prime}\), formal smoothness of '
        r'\(B^{\prime}/A^{\prime}\) descends either when the unit has an \(A\)-linear retraction, without '
        r'flatness, or when \(A^{\prime}/A\) is faithfully flat and a cofinal family of compatible '
        r'open pairs \((J,K)\) has \(B/K\) finitely presented over \(A/J\). The first case includes '
        r'finite projective faithfully flat changes; the second includes finite-type quotients over '
        r'Noetherian quotient bases. Coefficient square-zero ideals need not be finitely generated.')
    review = r'''# Root review of descent of formal smoothness

The root read both complete independent proofs before this comparison, their
freeze receipts, the complete later comparison and exposure account, the exact
three variant bindings, and the full target statement, ambient topology and
proof. The initial and mathematical final were frozen before all source access.
The full statement is accepted in both alternatives with their stated topology.

## Mathematical reasons

An \(A\)-linear retraction \(r:A'\to A\) need not be multiplicative. For a
square-zero test \(E\to E/L\), the induced \(E\)-linear map
\(R:E\otimes_A A'\to E\) is multiplicative on the subring containing the
lifted image. Its error terms lie in the image of \(L\otimes_A A'\), whose
square is zero. Their projections lie in \(L\), again with square zero.
This proves the composition is an algebra map without any flatness assumption.
The open kernel of the supplied lift supplies continuity. Finite projectivity
and faithful flatness make the unit unimodular, giving the required retraction.

In the second alternative, choose a compatible cofinal pair below both the
prescribed-map kernel and the lifted-map kernel, and below the base ideal
annihilating the test algebra. The finite presentation gives a finite matrix
\(L^d\to L^b\). The discrepancy class in its cokernel dies after faithful
flat base change and therefore was zero. No finiteness of \(L\) is used.
Factoring the obtained solution through \(B/K\) makes it continuous. The
Noetherian finite-type example is the ordinary finite-presentation implication.

The target uses the equivalent decomposition \(A'=A\oplus\ker r\) in the
first branch and the same correction matrix in the second. The comparison
finds no changed quantifier or missing continuity step.

## Human scope and actual readings

The root directly read the full live statements and proofs at
https://stacks.math.columbia.edu/tag/07EH and
https://stacks.math.columbia.edu/tag/06CM. The former gives the adic retraction
mechanism; the latter proves unrestricted discrete faithfully flat descent.
Neither is silently substituted for the arbitrary linear-topology claim.
The earlier approved root EGA 19.4.6 and Deligne-source readings remain in the
Deligne provenance packet. The worker's original-image EGA and complete
Brezuleanu 3.2 proof readings are credited to that worker, with their recorded
limits. Root does not claim a new visual reading of those scans here.
Brezuleanu's Noetherian adic theorem and the present cofinal finite-presentation
theorem retain their different assumptions. Deligne's finite-module suggestion
is not relabelled as an identical algebra-presentation statement.

The pinned source bytes are verified. The inherited short Stacks revision
string is corrected by the directly read top-level README declaration
d3e53496bbd24b82a1d87ce513c913923ebbebb2; this is an additive metadata correction.

## Controls and presentation correction

The root wrote and ran finite controls. A nonmultiplicative projection from
\(\mathbf F_4\) works on all 64 products in the square-zero image locus.
A split nonflat change from \(\mathbf Z/4\) to
\(\mathbf Z/4\times\mathbf F_2\) passes all 1024 corresponding products.
Removing square-zero gives an explicit failure. Polynomial correction tests
include a solvable smooth equation and an obstruction that persists under
faithful field extension. A nonfaithful projection erases a genuine obstruction.
These finite calculations do not certify all topological lifting problems.

The original final has one serialized U+000B in place of the intended initial
backslash-v of a varphi command. Its frozen bytes remain untouched. The later
V2 replaces only that byte by the two intended literal bytes, at offset 3240.
This exact byte identity was verified. V2 is a post-source presentation copy;
the independent mathematical final remains the original artifact.

All three PAPER occurrences have identical complete mathematical blocks, with
distinct historical identities retained. No E occurrence was inferred. This
is one completed independent main proof group with three occurrences, not
strict progress-review movement on an inherited undecided question. Nothing
is printed or admitted as a chapter by this approval.
'''
    reasons = [
        'The standalone descent proposition is verified in both alternatives with the precise linear topologies, by the independently frozen proof and exact target comparison; full-chapter admission remains pending.',
        'The current stage-two descent occurrence is verified at its full cofinal finite-presentation scope and its separate retraction scope; the original mathematical freeze and later typographical copy are distinguished.',
        'The prepared first-version descent proposition has the same verified complete mathematical block; its separate historical metadata and occurrence remain intact while chapter placement is pending.']
    relations = [
        'Standalone proposition and complete proof physically rehashed against the fully read target; no E or truncated historical row inferred.',
        'Current proposition, ambient topology, complete proof and inherited source aliases all bound by their actual hashes.',
        'Prepared-v1 proposition and complete proof byte-identical to the current checked blocks; historical occurrence preserved.']
    credit = base_credit + ('Human sources: Grothendieck with Dieudonne, EGA IV, chapter zero, Corollary 19.4.6; '
        'Pierre Deligne, letter to Grothendieck, 17 October 1966, scan 065; '
        'Stacks Tags 07EH and 06CM; A. Brezuleanu, Smoothness and regularity, '
        'Compositio Mathematica 24 (1972), Proposition 3.2(2), pp. 8–9. '
        'Isolated worker /root/formal_smooth_descent_isolated. Whole modern formulation retains tier (d).')
    extra = {'independent_initial_freeze_utc':'2026-12-10T07:03:45.956318Z',
        'independent_final_freeze_utc':'2026-12-10T07:05:53.726793Z',
        'first_target_exposure_boundary_utc':['2026-12-10T07:07:58Z','2026-12-10T07:08:37.541641Z'],
        'presentation_copy':str(v2.relative_to(R)), 'presentation_copy_sha256':sha(v2),
        'presentation_copy_is_post_source':True, 'presentation_change_only':True,
        'root_live_source_refs':['turn166938633view0','turn166938633view1']}
    correction = I/(stem+'_STACKS_METADATA_CORRECTION.md')
    assert sha(correction) == '9c54db3b33829b9b0e8ade2af85febb4ab93e91eb773eb96ddc88919fffe6d45'
    extra.update(stacks_metadata_correction=str(correction.relative_to(R)),
                 stacks_metadata_correction_sha256=sha(correction))
    cluster = 'FORMAL_SMOOTHNESS_DESCENT_LINEAR_TOPOLOGIES'

assert controls.exists() and control_code.exists()
result = {'which':args.which,'frozen_artifacts_verified':len(artifacts),
          'exact_cache_bindings_verified':len(all_cache),'eligible_rows':rows}
if args.verify_only:
    print(json.dumps(result, indent=2)); raise SystemExit

review_path = I/(stem+'_ROOT_COMPARISON.md')
review_hash = freeze(review_path, review+'\nRoot review recorded at '+stamp+'.\n')
receipt_path = I/(stem+'_ROOT_COMPARISON_RECEIPT.json')
receipt = {'checked_at':stamp,'who':identity,'mathematical_verdict':'proved at exact complete assigned scope',
    'independent_initial_record':str(initial.relative_to(R)), 'independent_initial_sha256':sha(initial),
    'proof_record':str(proof.relative_to(R)),'proof_sha256':sha(proof),
    'comparison_record':str(review_path.relative_to(R)),'comparison_sha256':review_hash,
    'worker_comparison':str(comparison.relative_to(R)), 'worker_comparison_sha256':sha(comparison),
    'worker_comparison_receipt':str(comp_receipt.relative_to(R)),'worker_comparison_receipt_sha256':sha(comp_receipt),
    'bindings_record':str(bindings_path.relative_to(R)),'bindings_sha256':sha(bindings_path),
    'control_record':str(controls.relative_to(R)),'control_sha256':sha(controls),
    'control_program':str(control_code.relative_to(R)),'control_program_sha256':sha(control_code),
    'human_placement_approval':str(human_approval.relative_to(R)),'human_placement_approval_sha256':sha(human_approval),
    'historical_credit_record':str(credit_record.relative_to(R)),'historical_credit_sha256':sha(credit_record),
    'exact_rows':rows,'complete_independent_main_groups':1,'registered_occurrences':len(rows),
    'root_read_scope':'As stated in full root comparison; integrity reads are distinguished from semantic and visual source readings.',
    'root_source_aware':True,'formal_certificate':False,'human_expert_review':'none recorded',
    'printed_admission':False,'strict_progress_review_movement':False,
    'strict_progress_reason':'Additional checks of inherited asserted theorems; no inherited open-row decision or smaller main gate.',
    **result, **extra}
receipt_hash = freeze(receipt_path,receipt)
approved=[]
for rid,rel,why in zip(rows,relations,reasons):
    approved.append({'row_id':rid,'cluster':cluster,'mathematical_status':'proved','checked_scope':scope,
        'relation_to_input':rel,'proof_record':str(proof.relative_to(R)),'proof_sha256':sha(proof),
        'comparison_record':str(review_path.relative_to(R)),'comparison_sha256':review_hash,
        'credited_to':credit,'human_source_placement':'Exact variants retain the already approved Deligne human-source placements; current assembled assertion tier (d).',
        'remaining_admission_work':'Whole-volume human provenance and complete chapter text/admission remain pending; not printed.',
        'individual_reason':why})
approval_path = D/('APPROVED_'+stem+'.json')
approval_hash = freeze(approval_path,{'root_review_completed':True,'root_approved_at':stamp,'root_reader':identity,
    'root_receipt':str(receipt_path.relative_to(R)),'root_receipt_sha256':receipt_hash,
    'approved_rows':approved,'strict_progress_review_movement':False})
print(json.dumps({**result,'approved_at':stamp,'root_receipt':str(receipt_path),
    'root_receipt_sha256':receipt_hash,'approval':str(approval_path),'approval_sha256':approval_hash},indent=2))
