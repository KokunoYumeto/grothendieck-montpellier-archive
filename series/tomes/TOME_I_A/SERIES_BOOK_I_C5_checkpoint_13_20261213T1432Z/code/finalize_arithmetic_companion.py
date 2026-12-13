from pathlib import Path
import csv,json,hashlib,datetime
R=Path(__file__).resolve().parents[1]/'records'
p=R/'HUMAN_ARITHMETIC_ENTRY_MAP.tsv'
old=p.read_bytes(); before=hashlib.sha256(old).hexdigest()
rows=list(csv.DictReader(old.decode().splitlines(),delimiter='\t')); fields=list(rows[0])
if 'external_nonhuman_input' in fields:
 fields[fields.index('external_nonhuman_input')]='external_theorem_input'
 for r in rows:r['external_theorem_input']=r.pop('external_nonhuman_input')
scopes={
'h037-58':r'For \(m\geq3\), \(x\geq m\), a finite abelian extension \(L/\mathbb Q\subset\mathbb Q(\zeta_m)\), a subset \(C\subset\operatorname{Gal}(L/\mathbb Q)\), its inverse image \(D\subset(\mathbb Z/m\mathbb Z)^\times\), and a finite exceptional set \(E\), the count of primes outside \(E\) and not dividing \(m\) has error at most \(|D|B_m(x)+|E|\), where \(B_m\) is exactly Ernvall-Hytönen–Palojärvi Corollary 2 and the logarithmic integral is principal-value normalized. The stated ordinary/supersingular example for \(y^2=x^3+1\) uses the two good-prime classes modulo six.',
'statement-114':r'For a finite abelian extension \(K/\mathbb Q\), \(C\subset\operatorname{Gal}(K/\mathbb Q)\), and \(x\geq2\), the sum of the singleton-class forms of Grenié–Molteni Corollary 1.2, second inequality, bounds the unramified Frobenius count with \(\operatorname{Li}_2(x)=\int_2^xdt/\log t\). The arbitrary-modulus progression specialization includes the deletion term \(\omega(m)\). Exact constants and proof are in HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md, section 2.',
'C-SA13-649':r'A finite field has absolute Galois group \(\widehat{\mathbb Z}\). In characteristic zero, the \(\ell\)-power cyclotomic tower gives the quotient \(\mathbb Z_\ell^\times\) of \(\pi_1(\operatorname{Spec}\mathbb Z[1/\ell])\), and the conductor form of Kronecker–Weber identifies it with the maximal abelian quotient. This does not identify the entire fundamental group of an arbitrary finite-field scheme with \(\widehat{\mathbb Z}\).',
'C-SA13-217':r'If \(X\) is normal and integral and \(U\subset X\) is a nonempty open subscheme, then \(\pi_1(U)\to\pi_1(X)\) is surjective: connected finite étale covers remain connected upon restriction.',
'CL-SA12-254':r'A finite étale cover of positive constant rank \(n\) is \(P/S_{n-1}\), where \(P\) is the \(S_n\)-torsor of ordered distinct \(n\)-tuples. Formation and recognition descend fpqc. The torsor \(P\) need not be connected. The manuscript explicitly attributes this construction and proof to Jean-Pierre Serre.',
'CL-SA12-932':r'A connected Galois category with an exact conservative finite-set fibre functor \(F\) is equivalent to the category of finite continuous sets for \(\operatorname{Aut}(F)\).',
'CL-SA12-935':r'An exact functor of pointed connected Galois categories compatible with the fibre functors induces a continuous homomorphism of profinite automorphism groups in the opposite direction. Without a chosen identification of fibre functors, the homomorphism is determined only up to inner automorphism.',
'CL-SA12-936':r'For a connected finite étale object in the stated ramification Galois category, the input claims that the pulled covering category is its slice, so that its fundamental group is the corresponding open stabilizer. The abstract slice theorem is placed; the identification with the particular pulled ramification category is not yet placed.',
'CL-SA12-937':r'Finite étale covers are invariant under an integral, radicial, surjective morphism. The input additionally asserts equivalence of correctly pulled ramification-model categories under inherited model hypotheses. The first statement is placed; the model comparison remains unplaced.',
'CL-SA12-914':r'For a finite equivariant ramification model with a finite group \(G\), a torsor locus \(V\), and no proper \(G\)-stable clopen subset containing \(V\), the existing geometric quotient-realization functor on equivariant finite étale covers is faithful.',
'CL-SA12-915':r'For a normal locally Noetherian finite ramification model \(Z\), a finite group \(G\), and a dense torsor locus \(V\subset Z\) meeting all components, finite étale restriction and the existing compatible quotient-realization functor are fully faithful.',
'CL-SA12-930':r'Evaluation at a geometric point in the equivariant finite étale model is an exact conservative fibre functor under the stated \(G\)-stable clopen connectedness hypothesis. The pro-model version requires compatible geometric points and the analogous finite-level condition.',
'CL-SA12-945':r'For a connected nonempty scheme \(Z\) with a finite group \(G\) acting, the equivariant finite étale covering group fits into \(1\to\pi_1(Z)\to\pi_1([Z/G])\to G\to1\). Here the middle notation denotes the group of the equivariant covering category. No splitting is asserted.',
'CL-SA12-946':r'A connected finite model \(Z_i\) over a strictly henselian local base is strictly henselian local. Its finite étale covers are constant, its equivariant category is the category of finite \(G_i\)-sets, and its realization is \(Z_i\times^{G_i}E\).',
'CL-SA12-009':r'Historical question: if every smooth algebraic curve over a fixed field \(k\) has finitely many finite étale covers of each degree, does every finite-type \(k\)-scheme have that property? The exact curve convention and a resolution with the same quantifiers require further checking before a mathematical verdict.',
'arithmetic-tame':r'Let \(X_0=\operatorname{Spec}\mathcal O_K\setminus S\), let \(D\) be a finite reduced divisor on \(X_0\), let \(U=X_0\setminus D\), and let \(\pi=\pi_1^t(U/X_0)\). For finite discrete \(\pi\)-modules \(M\) whose orders use only primes invertible on \(X_0\), the comparison \(H^q(\pi,M)\simeq H^q_{\mathrm{et}}(U,M)\) holds for every \(q\geq0\). The input also asserts \(\Pi_2^{t,\mathcal L}=0\); its completion category must be fixed before whole-entry placement.',
'C-SA13-645':r'Finite étale categories descend along the stated affine quasi-compact and quasi-separated limits, giving \(\pi_1(X)\simeq\varprojlim_i\pi_1(X_i)\) for compatible connected systems. The full arithmetic model pro-object is not determined by that limit: finite-field models of \(\overline{\mathbb F}_p\) retain nontrivial germs of \(\ell\)-adic characters.',
'CL-SA12-906':r'Tame covering categories include non-Galois finite covers; normal crossings can be specified étale-locally; and inertia subgroups are determined only up to conjugacy without a chosen geometric point. The surrounding unidentified Murre lemma is not asserted as an input.'
}
for r in rows:
 key=r['eid'].split(':')[-1]
 r['source_statement']=scopes[key];r['checked_statement_scope']=scopes[key]
 if key in ['h037-58','statement-114']:
  r['external_theorem_input']=r'Historical input: stipulated Dirichlet zero-location theorem \(A\). Present accepted external theorem: L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026, file ExtendedRiemannHypothesis.lean. Authorship retained; no local Lean proof replay claimed.'
 r['human_method_and_assembly']=r['human_method_and_assembly'].replace('companion §2','HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md, section 2').replace('companion§3','HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md, section 3').replace('companion §3','HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md, section 3')
# These are scoped editorial replacements, not new source-reading claims.
for r in rows:
 r['tier_reason']=r['tier_reason'].replace('unconditional-under-A',r'using the accepted theorem \(A\)').replace('Supplying A,','Supplying the accepted theorem,').replace('ramification-model','ramification model').replace('K(pi,1)',r'\(K(\pi,1)\)')
 for f in ['human_method_and_assembly','whole_statement_search','statement_faithfulness','tier_reason','unresolved_reason']:
  r[f]=r[f].replace('π₁',r'\(\pi_1\)').replace('π1',r'\(\pi_1\)').replace('Π₂^{t,L}',r'\(\Pi_2^{t,\mathcal L}\)').replace('Π₂',r'\(\Pi_2\)').replace('ℓ',r'\(\ell\)').replace('G-stable',r'\(G\)-stable').replace('G-object',r'\(G\)-object').replace('G-sets',r'\(G\)-sets').replace('n!Zhat',r'\(n!\widehat{\mathbb Z}\)').replace('H²',r'\(H^2\)').replace('F_ℓ',r'\(\mathbb F_\ell\)')
# Fix remaining expression-rich prose explicitly, keeping the source locators unchanged.
by={r['eid'].split(':')[-1]:r for r in rows}
by['CL-SA12-254']['human_method_and_assembly']=r'Serre’s ordered-frame torsor; the \(n!\) geometric fibre count; quotient by a point stabilizer; faithfully flat descent.'
by['CL-SA12-914']['human_method_and_assembly']=r'Clopen equalizer of maps between finite étale covers, followed by descent along the torsor \(V\to U\).'
by['arithmetic-tame']['human_method_and_assembly']=r'Kill each positive-degree constant \(\mathbb F_\ell\) class on a finite pro-\(\ell\) cover; the prime \(\ell\) differs from all residue characteristics on \(D\), so the cover remains tame. Trivialize the finite local system, then apply the tower Cartan–Leray spectral sequence. Full assembly: HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md, section 4.'
by['arithmetic-tame']['unresolved_reason']=r'Define \(\Pi_2^{t,\mathcal L}\) as the precise completion detected by permitted finite quotients and give its Hurewicz comparison. Finite coefficient tests do not detect an arbitrary pro-object in profinite groups. This is not a counterexample to the cohomology comparison.'
by['arithmetic-tame']['tier_reason']=r'Schmidt’s pro-\(\ell\) theorem and Milne’s tower spectral sequence are tier (a); the finite-coefficient comparison is a checked assembly. The final homotopy notation needs its completion category fixed before whole-entry placement.'
by['C-SA13-649']['statement_faithfulness']=r'The archive uses arithmetic-completion terminology; it does not assert an ordinary fundamental-group isomorphism for every scheme. Over a finite field the constant-field/image qualification is retained. The repeated characteristic label in the supplied transcription is explicitly corrected.'
by['C-SA13-645']['human_method_and_assembly']=r'Finite-presentation descent, finite-field Galois theory, and the distinction between a pro-object in profinite groups and its inverse-limit profinite group. The explicit example is in HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md, section 3.'
by['CL-SA12-945']['human_method_and_assembly']=r'The regular finite \(G\)-object and its slice equivalent to finite étale covers of \(Z\), together with SGA 1, Exposé V, Proposition 6.13. Full proof: HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md, section 3.'
with p.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
after=hashlib.sha256(p.read_bytes()).hexdigest()
check=R/'HUMAN_ARITHMETIC_ENTRY_MAP_CHECK.json';j=json.loads(check.read_text())
j['artifacts']['HUMAN_ARITHMETIC_ENTRY_MAP.tsv']=after
j['artifacts']['HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md']=hashlib.sha256((R/'HUMAN_ARITHMETIC_ASSEMBLY_REVIEW.md').read_bytes()).hexdigest()
j['continuation']={'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/arithmetic_continue','previous_map_sha256':before,'current_map_sha256':after,'changes':['supplied previously missing assembly companion','renamed external_nonhuman_input to external_theorem_input and restored explicit named theorem authorship','rewrote statement summaries in LaTeX math notation','retained all 18 required IDs and all prior source-access identities and dates','no inventory or verdict edits'],'human_expert_review':'none','no_final_chapter_admission':True}
check.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(j['continuation'],indent=2,ensure_ascii=False))
