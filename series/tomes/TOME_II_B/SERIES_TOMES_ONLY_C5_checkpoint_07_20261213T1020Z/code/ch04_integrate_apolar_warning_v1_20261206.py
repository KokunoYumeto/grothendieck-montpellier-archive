"""Preserve frozen worker work, record scoped root acceptance and install the example."""
from pathlib import Path
import datetime, difflib, hashlib, json, shutil

R = Path(__file__).resolve().parents[1]
W = R.parent
S = W / 'offline_exact_20261206/s2'
D = R / 'records/CH04_APOLAR_ROOT_ACCEPTANCE_AND_INTEGRATION_V1_20261206'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def keep(src, dst):
    if dst.exists():
        assert src.read_bytes() == dst.read_bytes(), str(dst)
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    assert sha(src) == sha(dst)
    return {'path': str(dst.relative_to(R)), 'bytes': dst.stat().st_size, 'sha256': sha(dst)}

def main():
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    assert not D.exists()
    D.mkdir()
    census = S / 'ALL_STAGING_MANIFEST_POST_APOLAR_PUBLIC_EXPOSED_V1_20261206.json'
    assert sha(census) == 'db6d85fb6aea6b7c92478cc72c04a0032c9a88dd446c222c336c4731abd5d432'
    data = json.loads(census.read_text())
    retained = []
    for row in data['files']:
        src = S / row['path']
        assert src.stat().st_size == row['bytes'] and sha(src) == row['sha256']
        retained.append(keep(src, R / 'records/THIRD_OUTAGE_RETAINED_20261206/s2' / row['path']))
    retained.append(keep(census, R / 'records/THIRD_OUTAGE_RETAINED_20261206/s2' / census.name))
    assert len(retained) == 491
    runtime = []
    for dirname, target in [
        ('checkpoint25_v25_20261206T1841Z/runtime/replay_v2', 'records/CHECKPOINT25_V25_SIZE_REJECTION_20261206/REPLAY_V2_ACTUAL_RUNTIME'),
        ('quaternionic_public_build_20261206T1945Z/runtime', 'records/CH04_QUATERNIONIC_PUBLIC_BUILD1_ACTUAL_RUNTIME_20261206')]:
        for src in sorted((W / dirname).iterdir()):
            assert src.is_file()
            runtime.append(keep(src, R / target / src.name))
    (D / 'REPLAY_V2_PREFLIGHT_NOTE.md').write_text(
        '# Earlier replay logger preflight\n\n'
        'The first logger invocation for replay_v2 rejected a missing external runtime directory before invoking the replay helper. '
        'Root created that directory and reran the logger. The actual helper then ran from 19:42:32 to 19:43:02 UTC and reproduced '
        'the rejected v25 encoding hash from all 190 exact inputs without creating an encoding. The preflight was not an encoding '
        'attempt and is not reported as a successful checkpoint. The original invocation time was not separately captured.\n')
    source = S / 'post_v1/apolar_public_exposed_v1/public_tex/04_quaternionic_apolar_real_wall_v1.tex'
    assert sha(source) == '50890260374ffbfff0232af6e7ab276df3f1c2d3ed55274daf58f0f30322a24b'
    before = source.read_text()
    after = before
    replacements = [
        (r''' F(X,Y)=X(X+Y)^2(X+2Y)(X+3Y),\qquad
 R=\mathbf Q[x,y]/\operatorname{Ann}(F),
 \quad x=\partial_X,\quad y=\partial_Y,''', r''' \begin{gathered}
 F(X,Y)=X(X+Y)^2(X+2Y)(X+3Y),\\
 R=\mathbf Q[x,y]/\operatorname{Ann}(F),
 \end{gathered}'''),
        ('where the operators act by ordinary differentiation, and give',
         r'where \(x=\partial_X\) and \(y=\partial_Y\) act by ordinary differentiation, and give'),
        (r'''Nevertheless, for
\[
 P_L^k=\ker\bigl(L^{6-2k}:R_{\mathbf R}^k
                 \longrightarrow R_{\mathbf R}^{6-k}\bigr),
 \qquad
 Q_L^k(u,v)=(-1)^k\tau(L^{5-2k}uv),\qquad 0\leq k\leq2,
\]''', r'''For \(0\leq k\leq2\), put
\[
 \begin{gathered}
 P_L^k=\ker\bigl(L^{6-2k}:R_{\mathbf R}^k
                 \longrightarrow R_{\mathbf R}^{6-k}\bigr),\\
 Q_L^k(u,v)=(-1)^k\tau(L^{5-2k}uv).
 \end{gathered}
\]
Then'''),
        ('\\begin{proof}\n\\emph{Mechanism.}',
         '\\emph{Mechanism.} The middle Lefschetz determinant has an irrational\npositive zero. It can change sign while remaining nonzero at every\nrational marking, whereas the degree-one pairing stays nondegenerate.'),
        ('\\end{enumerate}\n\nIf \\(D\\)', '\\end{enumerate}\n\n\\begin{proof}\nIf \\(D\\)'),
        (r'''\(B_2(t)(u,v)=\tau(uvL_t)\), where \(L_t=x+ty\), has matrix
\[
 B_2(t)=(m_{i+j}+tm_{i+j+1})_{i,j=0}^2
 =12\begin{pmatrix}''', r'''\(B_2(t)(u,v)=\tau(uvL_t)\), where \(L_t=x+ty\), has entries
\(m_{i+j}+tm_{i+j+1}\). Thus
\[
 B_2(t)=12\begin{pmatrix}'''),
        (r''' \det B_1(t)&=-144G(t),\\
 G(t)&=26+204t+660t^2+1136t^3
              +1122t^4+612t^5+144t^6.''', r''' \det B_1(t)&=-288(t+1)^2G(t),\\
 G(t)&=72t^4+162t^3+165t^2+76t+13.''')
    ]
    for old, new in replacements:
        assert after.count(old) == 1, old[:110]
        after = after.replace(old, new)
    target = R / 'chapters/04_quaternionic_apolar_real_wall.tex'
    assert not target.exists()
    target.write_text(after)
    (D / 'PUBLIC_CANDIDATE_TO_INSTALLED.diff').write_text(''.join(difflib.unified_diff(
        before.splitlines(True), after.splitlines(True), fromfile='frozen_candidate', tofile='installed_example')))
    wrapper = R / 'chapters/04_standard_conjectures.tex'
    keep(wrapper, D / 'before/chapters/04_standard_conjectures.tex')
    wrapper_before = wrapper.read_text()
    marker = '\\input{chapters/04_quaternionic_boundary}\n'
    assert wrapper_before.count(marker) == 1
    wrapper_after = wrapper_before.replace(marker, marker + '\\input{chapters/04_quaternionic_apolar_real_wall}\n')
    wrapper.write_text(wrapper_after)
    (D / 'WRAPPER.diff').write_text(''.join(difflib.unified_diff(
        wrapper_before.splitlines(True), wrapper_after.splitlines(True), fromfile='before_wrapper', tofile='after_wrapper')))
    acceptance = datetime.datetime.now(datetime.timezone.utc).isoformat()
    proof = S / 'post_v1/apolar_warning_v1/derivations/APOLAR_WARNING_STATEMENT_ONLY_COMPLETE_DERIVATION_V1_20261206.md'
    control = S / 'post_v1/apolar_warning_v1/EXACT_CONTROL_OUTPUT_V1_20261206.json'
    if not control.exists():
        matches = list((S / 'post_v1/apolar_warning_v1').rglob('EXACT_CONTROL_OUTPUT_V1_20261206.json'))
        assert len(matches) == 1
        control = matches[0]
    root_control = R / 'records/CH04_ROOT_APOLAR_DIFFERENTIAL_CROSSCHECK_V1_20261206.json'
    review = f'''# Root acceptance of the apolar real-wall example

Accepted at {acceptance}. GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. TOME_II_B. No human verification.

## Scope and exposure

The accepted assertion is SOURCE001-84bc78ee5ef0d733, SOURCE001:B-LA:apolar-warning, with the complete stronger explicit two-generator example printed at ex:ch04-apolar-real-wall. Its apolar clause contributes to IDEA-3c42befe44a86eb6; geometric supersingular realization and auxiliary negative surface-line applications remain open here. This receipt does not admit Chapter 4 or unrelated quaternionic geometric applications.

Root first wrote the scalar cubic derivation before reading its inherited algebra proof. A later targeted source search exposed Hessian/sign fragments and the derivative moments before root's full algebra review. Root's subsequent work is therefore a targeted exposed check, not a clean statement-only reproof. The separate worker froze the complete 14,910-byte derivation at 19:41:44.390269 UTC before computation and before opening the inherited apolar proof. The later comparison opened the canonical AXES paragraph at 19:46:23.201740 UTC and the two incoming witnesses at 19:46:52 UTC. Those documentary witnesses are not counted as separate mathematical proofs. Root fully read the clean derivation, its exact integer program and self-review, and the later public candidate. The original and the rederived assertions agree; no correction to the inherited apolar mathematics was required.

## Mathematical review

For F=X(X+Y)^2(X+2Y)(X+3Y), ordinary differentiation gives moments (120,168,204,204,144,0). The apolar definition gives perfect trace pairings: a nonzero homogeneous derivative is detected by a complementary monomial derivative. The nonzero degree-two determinant at t=0 proves that the three quadratics are independent, and multiplication proves independence of x,y. Duality then gives Hilbert vector (1,2,3,3,2,1).

The middle determinant is 1728 f(t), f=7t^3-29t^2-51t-23. Its scaled reduction modulo 11 is T^3-T^2-T+3 and its eleven values are 3,2,5,7,3,10,1,4,3,4,2. Thus it has no rational root. The opposite signs f(5)=-128 and f(6)=139 locate a positive irrational root. The degree-one determinant is -288(t+1)^2(72t^4+162t^3+165t^2+76t+13), strictly negative for t>0. Positive scaling and the positive top volume establish every hard Lefschetz map at every positive rational marking.

The degree-one primitive form is the negative of a form of signature (1,1) on the orthogonal complement of its positive radial vector. In degree two, the Lefschetz plane LR^1 has signature (1,1) and is nondegenerate; its orthogonal complement equals ker L^2 by trace duality. Its primitive-line sign is consequently minus the sign of f(t), and f(1)=-96 while f(100)=6704877. Thus all primitive inequalities hold at L1 and the degree-two primitive inequality fails at L100 despite hard Lefschetz at both. The diagonal determinant factorization independently proves volume hyperbolicity. None of these properties realizes this algebra as an actual admissible-product quaternionic exterior quotient.

The separate logarithmic-Hessian proof of the degree-one signature is retained because it differs from the explicit determinant method: the Hessian is negative on the level tangent, positive radially, and those directions are orthogonal by homogeneity. The frozen worker derivation predates its subsequent reading of the same method in the inherited AXES proof. No external author identity or priority claim is assigned to our own source.

## Exact computations and adverse controls

The separate dependency-free integer-polynomial program passed 52 assertions at 19:43:28 UTC. Root then wrote and executed a distinct SymPy 1.14.0 program using ordinary differentiation, actual annihilator kernels, derivative-map ranks and finite-field irreducibility before reading that worker program. Root's 25 assertions passed from 19:49:03.353539 to 19:49:03.832116 UTC. Both recover the same primitive witnesses and exact norms; the L100 primitive norm is -12087553002825768211224. Replacing the derivative moments by raw polynomial coefficients and dropping the degree-one sign both give the required failed predictions. These finite exact calculations check this explicit example; they are not a proof of the unrelated all-weight quaternionic theorem.

## Public editing and outstanding gates

The public proof has a mechanism paragraph and five-step outline before its complete proof. Root reflowed the displays and replaced the expanded positive degree-six determinant factor by the equal factored quartic expression already verified by the distinct symbolic control. The original public candidate, every exact difference, all prior proofs, computations and exposure records are retained. The wrapper now places the example immediately after the quaternionic boundary theorem. Dual compilation, the required image inspection, compiled placement and the scoped master transaction follow separately; no outcome for them is claimed here.
'''
    (D / 'ROOT_ACCEPTANCE_REVIEW.md').write_text(review)
    record = {
        'started_utc': started, 'accepted_and_installed_utc': acceptance,
        'authorship': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B; no human verification',
        'retained_frozen_files': retained, 'retained_actual_runtime': runtime,
        'proof': {'path': str(proof.relative_to(W)), 'sha256': sha(proof)},
        'worker_control': {'path': str(control.relative_to(W)), 'sha256': sha(control)},
        'root_control': {'path': str(root_control.relative_to(R)), 'sha256': sha(root_control)},
        'installed': [{'path': str(p.relative_to(R)), 'bytes': p.stat().st_size, 'sha256': sha(p)} for p in (target, wrapper)],
        'public_root_difference': 'Display reflow, outline-before-proof, motivating mechanism paragraph, exactly equal factored degree-one determinant.',
        'master_mutations': False, 'dual_build': 'pending', 'visual_review': 'pending', 'chapter_admitted': False
    }
    (D / 'ACCEPTANCE_AND_INSTALLATION_RECEIPT.json').write_text(json.dumps(record, indent=2)+'\n')
    notes = {
        'DECISIVE_STEPS.md': f'''\n\n## Apolar irrational real wall — accepted {acceptance}\n\nThe decisive obstruction is the irreducible cubic middle determinant with a positive real root: rational hard Lefschetz does not control real primitive signatures. A nondegenerate Lefschetz plane of signature (1,1) identifies the primitive sign as minus the cubic sign. A separate statement-only same-model proof and two exact programs (52 integer-polynomial and 25 direct symbolic-differentiation assertions) agree. The raw-coefficient and missing-sign adverse controls both reject their wrong predictions. Full review and exact exposure: records/CH04_APOLAR_ROOT_ACCEPTANCE_AND_INTEGRATION_V1_20261206/ROOT_ACCEPTANCE_REVIEW.md. This proves the stated formal apolar example, with no geometric realization claim.\n''',
        'records/HOW_THE_RUN_WORKED.md': f'''\n\n## The apolar rational-testing obstruction — {acceptance}\n\nThe source statement supplied an irreducible middle determinant; root first reconstructed its scalar real-root obstruction. A later targeted search exposed the inherited Hessian method, so root's full algebra check is recorded as exposed. The separate worker derived the entire apolar example from definitions and statement alone before inherited-proof access. Its determinant proof and independent logarithmic-Hessian proof give distinct reasons for the degree-one signature and both remain. Root's separate computation differentiates the defining quintic and computes actual quotient kernels with SymPy; the worker's program instead uses dependency-free integer polynomial arithmetic. Their agreement supports the exact example without extending its scope to the actual exterior quotients. The real irrational wall motivates the five-step public proof.\n''',
        'REPORT.md': f'''\n\n### Apolar example accepted and inserted — {acceptance}\n\nSOURCE001-84bc78ee5ef0d733 is fully proved at its explicit apolar scope; its clause in IDEA-3c42befe44a86eb6 is covered while the geometric applications remain outside this acceptance. The clean separate same-model derivation, later exposed source comparison, two exact programs and both mathematical signature methods are preserved. No error was found in the inherited assertion. The root public edit gives the five-step outline before the proof and the equal factored degree-one determinant. Dual build, image inspection and scoped master placement are pending. All 491 files in the frozen separate-worker census and the actual replay-v2 and quaternionic-build1 runtime records were retained by exact hash. Chapter 4 remains unadmitted and the tome INCOMPLETE.\n'''
    }
    for name, note in notes.items():
        with (R/name).open('a') as f: f.write(note)
    print(json.dumps({'accepted_utc': acceptance, 'receipt':str(D/'ACCEPTANCE_AND_INSTALLATION_RECEIPT.json'), 'frozen_files_verified_and_retained':len(retained), 'runtime_files_retained':len(runtime), 'installed':record['installed']}, indent=2))

if __name__ == '__main__':
    main()
