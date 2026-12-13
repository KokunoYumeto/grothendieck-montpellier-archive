"""Freeze the first complete root comparison of S6 without production promotion."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

r=Path(__file__).resolve().parents[1];w=r.parent
p=r/'records/CH04_INCIDENCE_ROOT_COMPARISON.json';assert not p.exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat()
sources={
'source/latex_sources/FGA_FR/current/fr/232.tex':'190--334:2.2--2.5 and3.1, originalpp147--149; rigidified actual line bundle and Picard representability',
'source/latex_sources/FGA_FR/current/fr/236.tex':'692--747:3.1--3.2, originalpp236--237; reduced Picard identity component',
'source/latex_sources/FGA_FR/current/fr/e236.tex':'full file read; originalpp303--307; the correction to3.1 is linguistic',
'source/latex_sources/SGA1_EN/01_SGA1_EN_COMPLETE_PUBLISHED_SCOPE_READER.tex':'8460--8508:VIII1.9 closed-subscheme descent;9714--9792:VIII7.7 and7.8 effective quasi-projective descent',
'source/latex_sources/EGA_FR/source/ega4/ega4-8-fr.tex':'1256--1284,1521--1542,2026--2057,2756--2815:IV8.5.2,8.5.5,8.8.2,8.10.5 exact finite-presentation limits',
'source/latex_sources/EGA_FR/source/ega4/ega4-17-fr.tex':'684--710:IV17.7.8 smoothness at a finite stage',
'source/latex_sources/SGA5_FR/current/s5.tex':'10702--10788:VII7.1 full statement and local proof,7.2 through displayed Gysin map; originalpp318--320; remaining end of7.2 still to read'}
result={'utc':now,'model':'TOME_II_B; /root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human verification',
'root_initial_derivation':{'path':'records/derivations/ch04_root_incidence_before_comparison.md','sha256':sha(r/'records/derivations/ch04_root_incidence_before_comparison.md'),'freeze':'records/CH04_ROOT_INCIDENCE_INITIAL_FREEZE.json'},
'fresh_worker':{'initial_sha256':'92f274813f3eb42ae346c829d88f513c4329cbf4d6422e58f863796d7a14d41a','proof_path':'records/derivations/ch04_incidence_clean_proof_2026-12-05.md','proof_sha256':sha(r/'records/derivations/ch04_incidence_clean_proof_2026-12-05.md'),'root_read':'All360 initial lines, all425 final proof lines and full exposure ledger read. Initial fixed-part route was statement-only; later finite-data descent includes explicitly disclosed generic root feedback after the first freeze.'},
'inherited_comparison':{'path':'source_updates/TOME_II_B_in_001/extracted/work/book/b_lefschetz_algebras.tex','sha256':sha(w/'source_updates/TOME_II_B_in_001/extracted/work/book/b_lefschetz_algebras.tex'),'opened':'557--662 after root and worker derivations','result':'The normalized lowering, integral divisor detection, family closure on the blow-up and absorption of the axis match. The new proof makes finite norm multiplicities, the actual field of definition, and the zero-dimensional-axis case explicit. Its smooth-axis scope exceeds the printed Lefschetz-only statement but uses no singular-member hypothesis.'},
'root_adversarial_review':[
'The test embedding is a closed immersion by Saito Definition3.1, not merely pointwise injectivity; projection from the tuple of conjugates retains this property.',
'Over a perfect field, finite separable Weil restriction is a descended product of smooth projective varieties. No purely inseparable Weil-restriction projectivity assertion is used.',
'The image of the normed integral test is a reduced closed abelian subgroup; Galois stability of its geometric image gives ideal-sheaf descent. Picard representability and rigidification turn its embedding into finite line-bundle data.',
'Each smooth parameter-family map factors through the descended closed image after faithful flat base change. Thus the quotient map, not only an abstract abelian variety, descends.',
'For a radicial extension the pullback of a pushed-forward cycle is degree times that cycle. The example x^p-t gives the requisite geometric multiplicityp.',
'The axis identity is only on H^(n-3)(C); it follows by weak Lefschetz, c_*c^*=L^2 and Lambda L^2=L on degree n-3. It is not asserted in Chow.',
'A type(3,3) ample curve on a product of two elliptic curves has genus10, while Pic0 of the surface has dimension2. Thus middle-range injectivity cannot be replaced by an isogeny claim. This is an elementary known-case control, not a new experimental computation.'],
'root_primary_web':{'source':'Saito1979, Nagoya75,95--119, DOI10.1017/S0027763000024855','url':'https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8BE754AE13330E3050F3588FCD123D87/S0027763000024855a.pdf/abelian_varieties_attached_to_cycles_of_intermediate_dimension.pdf','opened':'Earlier root pp95--99,110--114; additional direct reopening Definition3.1 pp108--109,3.5/Theorem3.6 pp110--111,4.1p112. The universal quotient is itself a Picard homomorphism in the exact closed-embedding sense.','retrieval_cache_outside_deliverable_sha256':'9f5a3222ff45d18238a30bd4eaa2645ce20fd193fff84c6c58dbac4d86b63f41','cache_kind':'worker raw web-retrieval text, not a raw-PDF hash'},
'local_primary_sources':[{'path':x,'sha256':sha(w/x),'opened':y}for x,y in sources.items()],
'root_incidental_exposure':'A classical search after the root initial freeze returned a Hexagon2612.00003 incidence-duality snippet. It was not opened, used as proof, or forwarded to the isolated worker.',
'current_verdict':'No mathematical defect identified in the complete S6 argument, including the finite-data descent construction. Exact remaining source-end reading, credit comparison, full chapter placement, per-label inventory mapping and production review remain pending. No new master status or S6 production label is admitted by this receipt.'}
with p.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
with (r/'records/HOW_THE_RUN_WORKED.md').open('a') as f:
 f.write(f'\n## {now} — Incidence fixed-part comparison\n\nRoot and a fresh worker independently found the cycle-family/finite-norm/closure route before seeing the inherited proof. It absorbs the smooth-axis contribution by the cohomological identity a_*=j^*Lambda c_* in degree n-3. Saito supplies the integral test kernel and positive-integer family; these are not assertions about universal regular algebraic representatives. The finite-field-of-definition question was separated from the trace equality. After disclosed generic root feedback, the worker supplied a finite normed test, closed-image descent and a rigidified-line-bundle finite-stage construction. Root read that argument and its stated primary descent inputs; no defect was identified. The stronger smooth-axis scope is retained for later production comparison.\n')
print(json.dumps({'utc':now,'receipt':str(p.relative_to(r)),'sha256':sha(p),'production_promoted':False},indent=2))
