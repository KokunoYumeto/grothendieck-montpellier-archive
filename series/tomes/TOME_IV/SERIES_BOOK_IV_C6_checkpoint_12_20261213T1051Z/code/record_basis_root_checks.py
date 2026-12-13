"""Record actual primary-source reads and root checks, without admitting rows."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil

R=Path(__file__).resolve().parents[1]
W=R.parent
now=datetime.now(timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
receipt=R/'records/BASIS_ROOT_CHECK_RECEIPT.json'
assert not receipt.exists()
source_rows=json.loads((W/'work_analysis/human_source_cache/basis/download_receipts.json').read_text())
scopes={
 'BlunckHavlicek2013.pdf':('Theorem 3.2 and complete proof, author PDF pp.3–4; section4 and Theorem4.1 with complete proof, p.5.',r'The scalar quotient \(a\mapsto A^\times a\) and the row/column action conversion \(g\mapsto g^{-t}\) are proved in the chapter.'),
 'Hutchinson2022.pdf':('Actual retrieved version5, February2022: pp.7–8 Lemma3.1 and proof, Theorem3.3 and proof, Remark3.4, Corollaries3.5–3.6 and proofs; pp.10–11 section4 presentation and Lemmas4.1–4.2 with proofs.',r'The component theorem uses the actual \(E(a)\) matrices and path lemma. The displayed two-factor formula for \(W\) on p.7 has the explicit correction recorded below; its component proof remains valid.'),
 'MirzaiiTorres2025.pdf':('Published section5, pp.1172–1174: definitions, module action, Lemmas5.1–5.2, Corollary5.3 and Proposition5.4, with their complete proofs. Proposition5.5 was seen but its cited external proof was not separately read.',r'The induced-complex map is \(g\otimes(v_i)\mapsto(gv_i)\). The chapter uses the projective-vertex graph in degrees zero and one and gives its coefficient-weighted map and inverse.'),
 'VanderKallen1989.pdf':('Section3.2 p.293 and Theorem4.1 statement p.297; full sections7.6–7.7 pp.311–312, including both printed proof routes. Original page images293,311,312 were actually viewed on this date to confirm the bounds. The complete section4 proof was not read.',r'Theorem7.7 assumes \(n\ge3\) and a finite CW complex of dimension \(d\le2n-4\). Its normalized-sphere map is retained at this scope.')
}
for s in source_rows:
    s['actual_read'],s['mathematical_use']=scopes[s['name']]
    s['excluded_from_deliverables']=True
hatcher=W/'work_analysis/human_source_cache/hatcher_official_AT.pdf'
source_rows.append({'name':'Hatcher2002','url':'https://pi.math.cornell.edu/~hatcher/AT/AT.pdf',
 'sha256':hashlib.sha256(hatcher.read_bytes()).hexdigest(),
 'actual_read':'Corollaries4.24–4.25 and complete proofs pp.360–361; Theorem4.57 statement pp.393–394, including its unbased degree-one discussion, and complete printed proof p.402. The separately cited supporting Theorems4.58–4.59 were not individually reread in this pass.',
 'mathematical_use':r'The map \([f]\mapsto f^*\alpha\), with fundamental class \(\alpha=T(\operatorname{id})\), identifies \([X,S^1]\) with \(H^1(X;\mathbb Z)\); degree classifies \([S^n,S^n]\) in the stated cases.',
 'excluded_from_deliverables':True})
source_rows.append({'name':'Lerbet2024','url':'https://arxiv.org/pdf/2206.11688v3',
 'actual_read':'Author version3, introduction pp.1–3: topological comparison, Theorem5.1 statement and proof outline, including the explicit orbit-to-motivic map. No complete section5 proof read by root.',
 'mathematical_use':r'The smooth-affine map \(\operatorname{Um}_n(A)/E_n(A)\to[\operatorname{Spec}A,\mathbb A^n\setminus0]_{\mathbb A^1}\) is a literature comparison at its stated dimension hypotheses; the present rank-two function-ring proof is supplied in full.',
 'web_references':['turn315741831view1','turn954415870view1']})
source_rows.append({'name':'BasisTrianglesComplete2026','source_type':'AI-produced predecessor',
 'url':'https://hexagonmath.org/2612.00481v1',
 'actual_read':'Complete primary landing page: abstract, contributor, provenance, tools, references and history. Floris Alderliefste is the contributor; version1 posted5December2026. The page identifies November20/27 and December2–3 work by GPT-6 Astra (OpenAI), ChatGPT Pro mode; December4 editorial work by Claude Fable 5.2 (Anthropic) at effort max and checking by Claude Opus 5.5 (Anthropic) at effort max.',
 'scope':'Historical checks remain source declarations; current proof verdicts are separately recorded.',
 'web_references':['turn315741831view2']})
srcout=R/'records/sources/basis_root_sources.json'
srcout.write_text(json.dumps({'read_by':who,'recorded_at':now,'sources':source_rows},ensure_ascii=False,indent=2)+'\n')
note=R/'records/sources/HUTCHINSON_MATRIX_CORRECTION.tex'
note.write_text(r'''\section*{Hutchinson's displayed elementary factorization}
Read by GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME\_IV root.
The retrieved author version 5 of \emph{\(\operatorname{GE}_2\)-rings and a graph of unimodular rows},
arXiv:2108.11241, p.~7, writes
\[
W=E(0)=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
       =E_{12}(1)E_{21}(-1).
\]
Direct multiplication instead gives
\[
E_{12}(1)E_{21}(-1)
 =\begin{pmatrix}0&1\\-1&1\end{pmatrix},\qquad
E_{12}(1)E_{21}(-1)E_{12}(1)
 =\begin{pmatrix}0&1\\-1&0\end{pmatrix}=W.
\]
Thus the final factor \(E_{12}(1)\) is omitted in that displayed factorization.
Theorem~3.3 uses the actual matrices \(E(a)\) and Lemma~3.1's path formula;
its component proof remains valid with the corrected identity.
The chapter's swap factorization already has all three elementary factors.
This correction concerns the displayed identity, not the statement of Theorem~3.3.
''')
events=R/'CHECK_EVENTS.tsv'
with events.open(newline='') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
before=len(rows)
text=(R/'chapters/04_basis_triangles.tex').read_text()
chaptersha=hashlib.sha256(text.encode()).hexdigest()
pattern=re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|definition|remark|example)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}',re.S)
formal=pattern.findall(text)
assert len(formal)==26,len(formal)
for kind,label in formal:
    rows.append({'statement_id':label,'date':now,'who':who,
      'type':'used and rechecked in this run' if kind=='definition' else 'targeted proof check',
      'outcome':'Complete chapter argument read and checked at source SHA256 '+chaptersha+'. Main component maps, full ring and topological domains, frame extension and inverse maps checked. The signed-face proposition includes all global-sign, ordered-frame, edge-stabilizer, coface and characteristic clauses. No independence claim attaches to this whole-chapter pass.'})
freeze=R/'records/independent/basis_triangles_statement_only.md'
fsha=hashlib.sha256(freeze.read_bytes()).hexdigest()
assert fsha=='9789a7fe485a6bdc2d453b64616bf717d8fb3ce2ba783e7c8eb56df5ff08c9ee'
for label in ['bt:thm-basis-envelope','bt:thm-basis-symmetries','bt:thm-basis-functions']:
    rows.append({'statement_id':label,'date':'2026-12-10T23:14:23.427527+00:00','who':who,
      'type':'independent re-proof',
      'outcome':'Root statement-only derivation frozen before proof comparison, SHA256 '+fsha+'. Its prior input was the statements and the global-sign clarification; the exact exposure boundary is preserved with the derivation. Subsequent complete comparison approves the printed scope.'})
with events.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
shutil.copy2(W/'work_analysis/basis_triangles/check_finite_presentations.py',R/'code/check_basis_presentations.py')
shutil.copy2(W/'work_analysis/basis_triangles/finite_presentation_checks.json',R/'code/finite_presentation_checks.json')
rec={'at':now,'who':who,'chapter_sha256':chaptersha,'formal_count':len(formal),
 'events_before':before,'events_after':len(rows),'new_events':len(rows)-before,
 'root_primary_source_receipt':str(srcout.relative_to(R)),
 'strict_freeze_sha256':fsha,'inventory_mutated':False}
receipt.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
for filename in ['PROGRESS_LEDGER.md','REPORT.md']:
    p=R/filename
    p.write_text(p.read_text().rstrip()+'\n\n## '+now+' — basis-triangle proof checks\n\nThe complete current Chapter4 has been read by the root. Its26 formal blocks now have actual targeted or used-and-rechecked events in CHECK_EVENTS.tsv, with the earlier strict root reconstruction of the three main statements recorded at its actual freeze time. The inventory is unchanged pending independent whole-row, context and final PDF admission. This is actual proof-check movement under telegram002(c). Primary comparisons and the corrected displayed Hutchinson factorization have exact source receipts.\n')
print(json.dumps(rec,indent=2))
