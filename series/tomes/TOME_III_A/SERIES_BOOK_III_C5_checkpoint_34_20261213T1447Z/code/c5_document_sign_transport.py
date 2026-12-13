"""Add the primary-source convention comparison; preserve all frozen proofs."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, shutil

A=Path(__file__).resolve().parents[1]
R=A/'records/C5_root/sign_convention_resolution_01'
R.mkdir(exist_ok=False)
NOW=datetime.now(timezone.utc).isoformat()
IDENTITY='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
def sha(p):
    with Path(p).open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def table(p):
    with p.open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def save_table(p,fields,rows):
    out=io.StringIO(newline='');w=csv.DictWriter(out,fieldnames=fields,delimiter='\t')
    w.writeheader();w.writerows(rows);p.write_text(out.getvalue())
files=['chapters/01b_structural_quotients.tex','TOME_references.bib','LITERATURE.tsv',
       'PROVENANCE.tsv','CHECK_EVENTS.tsv','REPORT.md','NOTATION.md','NEW_FINDINGS.md','DECISIVE_STEPS.md']
before={}
for n in files:
    p=A/n;before[n]=sha(p);shutil.copyfile(p,R/('before_'+p.name))
assert sha(A/'chapters/01_arithmetic_quotient.tex')=='5d0d641b83cad04150d83bec660ae8499a4357c4b853e59fa96d344caeb37fcc'
p=A/files[0];s=p.read_text()
anchor='We identify $G_{\\mathbb Q}$ with its image when evaluating $\\rho_2$.\n'
assert s.count(anchor)==1
addition=r'''
More precisely, we use the embedding of Nakamura and Schneps in
\cite[(2.1) and the following convention paragraph, p.~7]{NS2000}.
They relate its word to Ihara's convention by
\[
 f^{\mathrm{NS}}_\sigma(x,y)
       =f^{\mathrm{Ih}}_\sigma(x^{-1},y^{-1}).
\]
The automorphism inverting both free generators preserves $\mathcal W_2$
and changes $\ell_2$ to $-\ell_2$: on the ordered basis
$x^2,y,xyx^{-1}$ the transported coordinate has values $0,-1,0$.
Moreover $x^{-1}yx$ and $xyx^{-1}$ have the same class in
$\mathcal W_2^{\mathrm{ab}}$, since they are conjugate by $x^{-2}$.
Thus the coordinate map in Furusho's inverse-conjugate Schreier basis
is the same map, while the word to which it is applied must be
transported. Furusho's negative-exponent Kummer normalization and his
comparison $\rho_2=-\Psi_2^{(0)}$
\cite[\S2.2 and its footnote, p.~100; conventions on pp.~98, 101]{C5AFurusho2003}
are therefore compatible with the positive exponent below. The two
Galois words are not identified without the displayed transport.
'''
p.write_text(s.replace(anchor,anchor+addition))
p=A/'TOME_references.bib';s=p.read_text();assert 'C5AFurusho2003' not in s
p.write_text(s+r'''

@article{C5AFurusho2003,
  author = {Furusho, Hidekazu},
  title = {Geometric and Arithmetic Subgroups of the Grothendieck--Teichm{\"u}ller Group},
  journal = {Mathematical Research Letters},
  volume = {10},
  pages = {97--108},
  year = {2003},
  url = {https://www.math.nagoya-u.ac.jp/~furusho/paper/GTA-mrl.pdf},
  note = {The coordinate and sign comparison is in Section 2.2, p. 100; conventions are on pp. 98 and 101}
}
''')
p=A/'LITERATURE.tsv';fields,rows=table(p)
assert not any(r['identifier']=='C5AFurusho2003' for r in rows)
rows.append(dict(zip(fields,[
 'C5AFurusho2003','Furusho, Hidekazu',
 'Geometric and Arithmetic Subgroups of the Grothendieck--Teichmüller Group','2003',
 'Chapter 1, arithmetic embedding and the sign comparison before Theorem 1.8',
 'Primary convention comparison; the positive arithmetic normalization itself is obtained from Nakamura--Schneps equation (2.4) and Lemma 2.3. No new arithmetic theorem or human erratum is inferred.',
 'Root actually read the complete text of printed pp. 97, 98, 100, 101 and viewed pp. 98, 100, 101 in this continuation; source-map and obstruction-worker scopes have separate receipts. Original Ihara papers not opened for this comparison.',
 'Section 2.2 and footnote, p. 100; pp. 98 and 101. PDF SHA256 c47accf0da1808237ba329b3ee6dffa1d98b522b9418451b2eb55937064f4673',
 'https://www.math.nagoya-u.ac.jp/~furusho/paper/GTA-mrl.pdf'])))
save_table(p,fields,rows)
p=A/'PROVENANCE.tsv';fields,rows=table(p)
rows.append(dict(zip(fields,[
 'thm:aq-arithmetic-affine-quotient','uses','Nakamura; Schneps; Furusho',
 'Nakamura and Schneps (2000), On a Subgroup of the Grothendieck--Teichmüller Group Acting on the Tower of Profinite Teichmüller Modular Groups; Furusho (2003), Geometric and Arithmetic Subgroups of the Grothendieck--Teichmüller Group',
 'Nakamura--Schneps author pp. 7, 9--10: (2.1), convention paragraph, (2.4), Lemma 2.3; Furusho pp. 98, 100--101: Section 2.2 and footnote',
 'The present comparison is by '+IDENTITY+'. It documents the transport f_NS=f_Ihara(x^-1,y^-1); no frozen proof, positive Kummer formula or theorem conclusion was changed. No additional independent reconstruction, mathematical novelty or human error is claimed.',
 'Root full text reads NS pp. 7,9,10 and Furusho pp.97,98,100,101; actual images NS7,9,10 and Furusho98,100,101. These are bounded readings, not whole-paper or original-Ihara reads.',
 IDENTITY,NOW])))
assert all(r['role'] in {'rests_on','question','completes','uses','idea','new'} for r in rows)
save_table(p,fields,rows)
p=A/'CHECK_EVENTS.tsv';fields,rows=table(p)
eid='C5-A-'+hashlib.sha256((NOW+':NS-Furusho-convention').encode()).hexdigest()[:20]
rows.append(dict(zip(fields,['thm:aq-arithmetic-affine-quotient',NOW,IDENTITY,
 'targeted proof check','PASS',
 'Exact primary-source sign/word-convention comparison: positive Kummer sign retained under the explicitly named NS embedding. Coordinate transport proved on the Schreier basis. Source-aware review, no new independent procedure; no PDF visual acceptance inferred.',
 'records/C5_root/sign_convention_resolution_01/RESOLUTION.json',eid])))
save_table(p,fields,rows)
with (A/'REPORT.md').open('a') as f:
    f.write('\n\n## Primary convention comparison — '+NOW+'\n\n'
    'Nakamura--Schneps author p.7 explicitly transport Ihara’s word by inverting both free generators. Root read that complete page and pp.9–10, then viewed all three; Furusho pp.97,98,100,101 were read as text and pp.98,100,101 as images. The coordinate map is the same on the two Schreier bases, but the word transport negates its value. Thus the positive-root formula already used in the structural proof is retained. The source now names that embedding and explains the comparison. This is not a new human erratum, a reversal of the canonical sign, or a repair of a failed theorem. The earlier conditional sign concern and all sealed proofs remain in their historical files. Original Ihara papers were not read for this comparison. The previously noted NS p.6 product-order typography is a separate issue.\n\n'
    'The canonical source has nine numbered results with ten proved inventory occurrences, including the introductory joint alias. The attempt8 candidates have 27 pages each and no actual page views; the last promoted PDFs remain the fully viewed 18-page attempt5 editions until a new explicit promotion receipt. This supplement triggers a new build rather than attributing visual acceptance to a changed source.\n')
with (A/'NOTATION.md').open('a') as f:
    f.write(r'''

## Structural-section notation supplement

These names are local to the structural section and distinguish its arithmetic groups from the finite-cover symbols used earlier.

| Symbol | Meaning |
|---|---|
| \(\mathcal U\) | \(\widehat{\mathbb Z}^{\times}\). |
| \(\mathcal W_d\) | Kernel of \(F\to\mathbb Z/d\), with \(x\mapsto1,y\mapsto0\). |
| \(\ell_d\) | The coordinate of \(y\) in the basis \(x^d,x^jyx^{-j}\). |
| \(\rho_d(g)\) | \(\ell_d(f_g)\), with the NS arithmetic word convention explicitly fixed. |
| \(H_{\mathbb Q}\) | The closed image of \(G_{\mathbb Q}\) in the NS tangential embedding. |
| \(N_{\mathrm{ar}}\) | \(\ker\lambda\cap\ker\rho_2\). |
| \(K_2\), \(K_{\mathrm{ar}}\) | \(\mathbb Q(\mu_\infty,2^{1/\infty})\), and its absolute Galois group inside \(H_{\mathbb Q}\). |
| \(A_{\mathrm{ar}}\) | The affine pairs \((u,t)\) with \(t\bmod2=\epsilon_8(u)\), product \((uv,t+us)\). |
| \(C_{\mathrm{ar}}\) | \(\overline{\langle[G,N_{\mathrm{ar}}],K_{\mathrm{ar}}\rangle}\). |
| \(B_{\mathrm{rel}}\) | \(N_{\mathrm{ar}}/C_{\mathrm{ar}}\); its triviality remains undecided. |
| \(\epsilon_8(u)\) | \((u_2^2-1)/8\bmod2\), the quadratic character of \(\sqrt2\). |
'''.replace('\\\\','\\'))
with (A/'NEW_FINDINGS.md').open('a') as f:
    f.write('\n\n## Structural source integration and convention check — '+NOW+'\n\n'
    'The complete cyclic-cover coordinate law, the full-group parity statement, the exact arithmetic affine quotient, and the marked abelian decomposition are integrated as four new numbered results. Their full statements, proof anchors and fixed results-library links are in the canonical source. Three detailed received entries and one introductory joint occurrence are bound to these results; one explicit parity auxiliary was added. This is nine distinct numbered results and ten proved inventory occurrences, not ten distinct theorems. The residual quotient remains undecided. The NS/Furusho word-convention comparison retains the positive arithmetic sign and is now explicit. No novelty or human certification is claimed. PDF promotion remains a separate gate.\n')
with (A/'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n\n## Structural section — '+NOW+'\n\n'
    'The first coordinate in each cyclic-cover Schreier basis is a crossed homomorphism by direct substitution of the basis. A concrete order32 quotient forces rho2 mod2. The radical degree over Q(mu_infinity), together with marked Kronecker--Weber, gives the exact affine arithmetic image. Compact quotient arguments then identify the marked abelian decomposition and its relative character kernel; they do not prove that kernel zero. The arithmetic sign uses NS equation(2.4)/Lemma2.3 in its p.7 word convention, with the explicit inversion transport to the Furusho/Ihara convention.\n')
record={'recorded_at_utc':NOW,'identity':IDENTITY,
 'decision':'Positive Kummer sign retained. Explicit NS/Ihara word transport inserted; no theorem or frozen proof changed.',
 'primary_sources':[
  {'path':'/workspace/scratch/6473b117b331/inputs/external/C5_a_f61_human/NakamuraSchneps2000.pdf','sha256':'da18ef2d6bb3446815d4f5283a5398530f3a83834483f86d106eca703f7f4694','text_pages':[7,9,10],'actual_image_pages':[7,9,10]},
  {'path':'/workspace/library-files/SERIES_BOOK_III_C5_auxiliary/tome_a_human_interfaces/Furusho2003_GeometricArithmeticSubgroups.pdf','sha256':'c47accf0da1808237ba329b3ee6dffa1d98b522b9418451b2eb55937064f4673','text_pages':[97,98,100,101],'actual_image_pages':[98,100,101]}],
 'web_refs':['turn946575898view0','turn946575898view1'],
 'review_receipt':'records/C5_workers/a_source_map/structural_sign_conventions/REVIEW.json',
 'review_receipt_sha256':'b584cf262654f23bcdd7acce18e62fbd20f7de0f98197c5f90777756519ae397',
 'old_first_section_unchanged':True,'frozen_proofs_unchanged':True,
 'human_erratum_claim':False,'original_Ihara_read':False,'additional_independent_procedure':False,
 'before':before,'after':{n:sha(A/n) for n in files},'new_check_event':eid,
 'source_note':'Actual bounded reads and views occurred during the CP12 write pause; this receipt is created afterwards and does not backdate access logging.',
 'pdf_acceptance':'Not inferred: rebuild and actual image inspection are separate.'}
for item in record['primary_sources']:assert sha(item['path'])==item['sha256']
(R/'RESOLUTION.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'receipt':str(R/'RESOLUTION.json'),'sha256':sha(R/'RESOLUTION.json'),'at_utc':NOW,'source_sha256':sha(A/files[0])},indent=2))
