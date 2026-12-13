#!/usr/bin/env python3
"""Preserve independent packets and root's exact mathematical acceptance scope."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil

B = Path('/workspace/scratch/5bf771930fc0')
R = B/'TOME_II_B'
S = B/'offline_exact_20261207/real_model_fresh_reproof'
D = R/'records/CH04_REAL_MODEL_AND_LOW_RANK_ROOT_ACCEPTANCE_V1_20261207'

def now(): return dt.datetime.now(dt.timezone.utc).isoformat()
def fp(p):
    raw=p.read_bytes()
    return {'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
def write(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True)
    raw=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
    with p.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
    assert p.read_bytes()==raw
def retain(src,dst):
    manifest=json.loads((src/'PACKET_FREEZE.json').read_bytes())
    dst.mkdir(parents=True,exist_ok=False)
    rows=[]
    for name,digest in manifest['files'].items():
        assert fp(src/name)['sha256']==digest,name
        (dst/name).parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(src/name,dst/name)
        assert fp(src/name)==fp(dst/name)
        rows.append({'path':str((dst/name).relative_to(R)),**fp(dst/name)})
    shutil.copy2(src/'PACKET_FREEZE.json',dst/'PACKET_FREEZE.json')
    assert fp(src/'PACKET_FREEZE.json')==fp(dst/'PACKET_FREEZE.json')
    rows.append({'path':str((dst/'PACKET_FREEZE.json').relative_to(R)),**fp(dst/'PACKET_FREEZE.json')})
    return {'original_frozen_utc':manifest['packet_frozen_utc'],'files':rows}

def main():
    start=now();assert not D.exists()
    D.mkdir()
    a=retain(S,D/'independent_real_model')
    b=retain(S/'rank_one_rank_two_reproof',D/'independent_low_rank')
    controls_path=R/'records/CH04_RANK_ONE_AND_REAL_MODEL_ROOT_CONTROLS_V2_20261207.json'
    controls=json.loads(controls_path.read_bytes())
    assert controls['status']=='PASS' and controls['assertions']==505
    primary={
      'actual_root_recorded_utc':now(),
      'root_actual_opening_and_reading':[
        {'source':'Li, B. (1996). Real operator algebras. RIMS Kokyuroku, 936, 58-69.','url':'https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0936-8.pdf','locator':'Lemma4.1, printed62; Theorem4.2, printed63','method':'Root actually displayed and read both original page images before this continuing segment.','verified_use':'Finite-dimensional real C-star algebras decompose into real, complex and quaternionic matrix factors. The real span of unitaries supplies the finite-dimensional averaging argument.','pdf_sha256':'ea4fa645857bf6fa3726759ed2622486eb2e5478dfeb2f66a754fbeaeef28c57'},
        {'source':'Rosenberg, J. (2015). Structure and applications of real C*-algebras. arXiv:1505.04091v1.','url':'https://arxiv.org/pdf/1505.04091','locator':'Theorem1.3 and Corollary1.4, p2; Theorem1.11, pp6-8; Remark1.13, p8','method':'Root opened the primary paper and read the full relevant extracted pages6-8, as well as the earlier theorem/corollary.','verified_use':'The real/complex/quaternionic representation types and complexification conventions; the marked multiplicity theorem is separately proved here.','pdf_sha256':'ca17518201ba26fad70117324e8dc978d3703f11d63b076b1ede3e0cc754299a'},
        {'source':'Kashiwara, M., & Kawai, T. (1987). The Poincare lemma for variations of polarized Hodge structure. Publications of RIMS, 23(2), 345-407.','doi':'10.2977/PRIMS/1195176545','url':'https://ems.press/content/serial-article-files/42383','locator':'Section1.2, printed351-354; Proposition1.2.2, printed352; proof353-354','method':'After the previous truncated tool result, root redisplayed all four exact local primary-page images in two bounded calls in this continuing segment and actually read the displayed statements and proof. No visual reading is claimed for the truncated result.','verified_use':'For an abelian nilpotent algebra and horizontal flag, the proposition relates a connected open cone with common weight filtration and primitive polarization to a nilpotent-orbit condition on its convex hull. Convexity of the fixed graded polarizing component below is our explicit application, not a quotation of the proposition.','pdf_sha256':'35e9d75fdf495eec111fbf0beb575c55b86171081e0d51fed78d2924ff214d21'},
        {'source':'Cattani, E. (2008). Mixed Lefschetz theorems and Hodge-Riemann bilinear relations. arXiv:0707.1352v2.','url':'https://arxiv.org/pdf/0707.1352v2','locator':'Definition2.3, p4; Remark2.5 and geometric example, p5','method':'Root fully read the exact extracted primary pages in the preceding segment; the existing PDF identity was rechecked.','verified_use':'The fixed real graded Hodge-Lefschetz module, its commuting degree-minus-two operators, and the polarizing-cone convention.','pdf_sha256':'c5e9d6c99828debcc8ce9924a09ee9d5a5f033f07c2aa615ed0646fb26e11b78'}
      ],
      'source_scope':'Primary PDFs and rendered primary pages remain external; the deliverable retains identities, locators, source-reading scope and authored derivations only. Root has not opened the separate Cacic source cited by the worker and does not rely on it for this acceptance.'
    }
    write(D/'ROOT_CLASSICAL_SOURCE_USAGE_REVIEW_V1.json',primary)
    acceptance={
      'status':'ACCEPTED_PURE_LINEAR_AND_LOW_RANK_PROOFS_PUBLIC_BINDING_PENDING',
      'actual_started_utc':start,'actual_root_accepted_utc':now(),
      'authorship':'root; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B; same-model work; no human verification',
      'targets':['IDX-07607','IDX-07599'],
      'preserved_independent_packets':{'real_model':a,'low_rank':b},
      'root_exposure':[
        'The separate root statement-first derivation was written in memory at01:14:50.704UTC before target proofs942-948 and963-969 were read; it honestly retained outstanding gates.',
        'Root then read the inherited target proofs and rank-two example, before the later complete mathematical acceptance recorded here. The present completion is an exposed comparison, not a newly independent first proof.',
        'Root fully read all253 lines of the first frozen independent proof, its post-freeze audit and source ledger; later, all269 lines of the second frozen independent proof and its full post-freeze audit. No omitted proof segment is silently accepted from a summary.',
        'The worker froze the first theorem before inherited proof exposure and separately froze all three low-rank claims before reading the inherited low-rank source. Its later public-draft transition at01:52:13UTC is separately documented.',
        'Root read the entire full marked-generator supplemental program, but does not claim to have fully read every other worker control program. Those originals and their outputs are retained; root authored and executed a distinct505-assertion Fraction-based control program.'
      ],
      'accepted_real_model_statement':'Let A be a finite-dimensional real C-star algebra acting complex-linearly on a finite-dimensional complex symplectic space (V,psi), with psi(av,w)=psi(v,a-dagger w). An A-stable real form on which psi is real, together with a commuting symplectic J, J squared=-1, and psi(v,Jv)>0, exists exactly when every quaternionic simple factor has even multiplicity in its standard complex representation. Real-type multiplicity is automatically even by the alternating pairing; complex-type representations occur in paired equal multiplicities. This is a linear real-model theorem, with no rational/integral descent or geometric lifting claim.',
      'real_model_complete_mechanism':[
        'Decompose the positive real involutive algebra into M_a(R), M_b(C) and M_c(H). Central self-adjoint idempotents give mutually orthogonal symplectic summands. Schur duality puts the real-type pairing into symmetric-standard tensor alternating-multiplicity form, complex type into two perfectly paired standard/dual summands, and quaternionic type into alternating-standard tensor symmetric-multiplicity form.',
        'On a quaternionic isotypic component, a commuting conjugation must be T=(Q tensor B) followed by ordinary conjugation, where Q is real skew with Q squared=-I. The equation T squared=I becomes B bar(B)=-I. Its determinant forces the multiplicity to be even. In odd multiplicity this is already an obstruction to an invariant real form.',
        'For even quaternionic multiplicity, normalize the symmetric multiplicity form to I and choose real skew R with R squared=-I. Then S=Q tensor R is real symmetric with S squared=I; T=S conjugation and J=I tensor R preserve the form and commute with the action. On Fix(T), psi(v,Jv)=v-transpose S v=v-star v>0.',
        'For real type use ordinary conjugation, pairing I tensor Omega and J=-I tensor Omega. For complex type use pairing z-transpose w-prime minus w-transpose z-prime, conjugation T(z,w)=(i bar(w),i bar(z)) and J(z,w)=(iz,-iw). Its fixed vectors are (z,i bar(z)), and psi(v,Jv)=2||z|| squared. The phase i is essential; the phase-free exchange reverses psi.',
        'For a self-adjoint marking operator a, the associated alternating form is of type(1,1) exactly when J commutes with a. Hence a commuting positive real model simultaneously handles all marked generators. The complementary stable Lagrangian construction and compact averaging remain distinct explanatory methods; their exact public signs must be checked in the final candidate.'
      ],
      'accepted_low_rank_statements':[
        'For quaternionic Hermitian S with diagonal blocks A,B and an off-diagonal block of quaternionic rank at most one, a block-unitary change preserving the two factor projectors makes every entry of S real.',
        'For a finite block decomposition, diag(A_i)+t vv-star, with real t of either sign and arbitrary zero components, is simultaneously realified by block-unitaries preserving all factor projectors.',
        'For A=diag(0,1,2), B=diag(3,4,5), and off-diagonal rows (1,1,1),(1,1+i,1+j),(1,1,1), with i squared=-1,j squared=-3 and ij=-ji, the rank is two and the factor projectors together with S generate M_6(H). Thus the standard multiplicity-one module has no invariant real form. Adding4I makes S positive; this obstructs one simultaneous model, not Hodge-standard signs.'
      ],
      'low_rank_complete_mechanism':[
        'The quaternionic Hermitian spectral theorem follows by maximizing the real Rayleigh quotient on the real unit sphere and inducting on the quaternionic orthogonal complement. First diagonalize each Hermitian diagonal block, obtaining real eigenvalues.',
        'Factor a rank-one off-diagonal block as u v-star. Independently multiply each coordinate by its unit phase u_r/|u_r| or v_s/|v_s|, using1 at zero coordinates. These phases commute with the real diagonal blocks and make the vectors real. The same operation treats one rank-one perturbation across any finite collection of blocks and any real coefficient t.',
        'For the rank-two example, its columns are u,u+e i,u+e j, with independent u=(1,1,1)-transpose and e=(0,1,0)-transpose. The corner spectral polynomials recover six diagonal projectors. Five unit-valued edges form a spanning tree and generate every real matrix unit. The remaining edges recover i and j at a corner, hence the four quaternionic basis multiples of every matrix unit and all144 real dimensions.',
        'A commuting antilinear map on the standard complex representation has square a nonpositive scalar, so cannot be a real structure. Strict Hermitian diagonal dominance gives S+4I at least(2-sqrt(2))I. This positive shift preserves the generated algebra and the obstruction. The inherited characteristic-three normalization j squared=-3 is retained explicitly.'
      ],
      'convexity_application_review':'Let C be a connected component of degree-minus-two operators on one fixed graded Hodge-Lefschetz module satisfying hard Lefschetz and primitive polarization. C is an open cone; every N in C has the grading weight filtration. Kashiwara-Kawai Proposition1.2.2(iii) implies(ii) on conv(C). Applying(ii) implies(iii) to the connected open cone conv(C) gives the same weight filtration, since it agrees on C, and primitive polarization throughout. Thus conv(C) lies in the same component, proving C convex. The public application must explicitly identify its one fixed graded module and paths from the reference polarization; it must not infer the existence of a single common degree-one real model.',
      'current_geometric_scope':'The existing checked all-ample theorem supplies the sign conclusion only at its exact selected-abelian and optional ambient-Hodge hypotheses. The original nonsupersingular no-extra-obstruction sentence still requires exact primary support for the classical finite-field CM-center step; the worker is preparing this. No unprinted pending CM-center row is used as an admitted theorem.',
      'root_control_receipt':{'path':str(controls_path.relative_to(R)),**fp(controls_path)},
      'control_scope':'505 exact finite assertions include independent rank-one realifications, the144-dimensional rank-two algebra, the72-dimensional adverse complex specialization, explicit positive real structures, the odd quaternionic obstruction, and the necessary complex phase. They support arithmetic/formula checks and do not replace the universal proofs.',
      'priority_and_publication':'Classical structural inputs are credited. These are separately rederived supplied-project statements; no novelty or priority claim is made. Neither inventory target is promoted by this receipt; public text, exact statement bindings, literature rows, dual builds, visual checks and scoped application remain separate. Chapter4 is not admitted.'
    }
    write(D/'ROOT_MATHEMATICAL_ACCEPTANCE_V1.json',acceptance)
    print(json.dumps({'acceptance':fp(D/'ROOT_MATHEMATICAL_ACCEPTANCE_V1.json'),'retained_real_files':len(a['files']),'retained_low_rank_files':len(b['files']),'recorded_utc':acceptance['actual_root_accepted_utc']},indent=2))

if __name__=='__main__':main()
