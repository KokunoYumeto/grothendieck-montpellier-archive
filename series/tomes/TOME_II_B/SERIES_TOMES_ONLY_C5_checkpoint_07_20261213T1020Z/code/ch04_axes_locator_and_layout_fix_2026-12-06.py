"""Correct the blow-up locator and four measured line overflows, retaining all prior bytes."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,io,json,shutil
R=Path(__file__).resolve().parents[1]
out=R/'records/CH04_AXES_LOCATOR_AND_LAYOUT_FIX_2026-12-06.json';assert not out.exists()
B=R/'records/history/ch04_axes_before_locator_layout_fix_20261206';B.mkdir()
files=['chapters/04_axes_geometry.tex','chapters/04_axes_monodromy.tex','chapters/04_axes_transfer.tex','TOME_references.bib','LITERATURE.tsv','records/BUILD_REPORT.json','records/derivations/ch04_codim2_trace_production_candidate_2026-12-06.tex']
files += [n+'.'+e for n in ['TOME','TOME_WITH_HIS_TEXT'] for e in ['pdf','aux','log','bbl']]
def sha(b):return hashlib.sha256(b).hexdigest()
before={}
for rel in files:
 p=R/rel;d=B/rel;d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d);before[rel]=sha(p.read_bytes())
edits={
 'chapters/04_axes_geometry.tex':[
  ('\\item Use the common rational lowering to make every coefficient\n independent of $\\ell$, and bound the remaining matrix uniformly.',
   '\\item Rational lowering gives coefficients independent of $\\ell$\n and a uniform bound for the remaining matrix.'),
  ("\\citep[Expos\\'e~VII, Theorem~7.1 and Corollary~7.2,\npp.~318--320]{CH04-SGA5VII}.",
   "\\citep[Expos\\'e~VII, Theorem~8.1, Corollary~8.3 and\nProposition~8.5(b), pp.~327--332]{CH04-SGA5VII}.")],
 'chapters/04_axes_monodromy.tex':[
  ('not justify discarding the all-distinct terms in a fourth-moment\ncalculation. Equation~\\eqref{eq:ch04-axes-exact-fourth-moment}\nuses the four-value statement proved above.',
   'not remove the terms with four distinct indices. The four-value\nstatement above is what justifies\n\\eqref{eq:ch04-axes-exact-fourth-moment}.'),
  ('Take a common bound on $t$ for the geometric construction, the\nGram form, the residual rank, the coherent interpolation, and\nfour-value separation.',
   'Choose one lower bound for $t$ that meets the geometric, Gram,\nresidual-rank, coherent-interpolation and four-value conditions.')],
 'chapters/04_axes_transfer.tex':[
  ('If an $F$-defined cycle has zero intersection\nwith every $F$-defined complementary cycle,\ntest it against the norm of any geometric',
   'Suppose that a cycle over $F$ pairs trivially\nwith every complementary cycle over $F$.\nTest it against the norm of any geometric')],
 'records/derivations/ch04_codim2_trace_production_candidate_2026-12-06.tex':[
  ("above, cited to \\citet[Expos\\'e~VII, Theorem~7.1 and\nCorollary~7.2, pp.~318--320]{CH04-SGA5VII}.",
   "above, cited to \\citet[proof of Proposition~2.7(ii),\npp.~107--108]{CH04-Saito1979}.")]
}
for rel,pairs in edits.items():
 p=R/rel;s=p.read_text()
 for a,b in pairs:assert s.count(a)==1,(rel,a);s=s.replace(a,b,1)
 p.write_text(s)
bib=R/'TOME_references.bib';s=bib.read_text()
old='The same blow-up maps are used to identify the residual vanishing local system of the prescribed axes.'
new='For the cohomological blow-up maps, verified: Theorem 8.1, pp.327--328, Corollary 8.3, p.328, and Proposition 8.5(b), pp.330--332, with the local proofs. The preceding 7.1--7.2 locators supply weak Lefschetz.'
assert s.count(old)==1;s=s.replace(old,new,1);bib.write_text(s)
lit=R/'LITERATURE.tsv'
with lit.open(newline='') as f:rd=csv.DictReader(f,delimiter='\t');cols=rd.fieldnames;rows=list(rd)
for row in rows:
 if row['identifier']=='CH04-SGA5VII':
  assert old in row['how_used'];row['how_used']=row['how_used'].replace(old,new)
  row['verification']+=' Root correction on 6 December 2026: the S7 blow-up citation previously pointed to weak-Lefschetz 7.1--7.2; the exact supplied French primary sections 8.1--8.5 and local proofs were then opened. The earlier reading claim remains bounded to its actual locators; no earlier blow-up-source verification is retroactively inferred.'
buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=cols,delimiter='\t',lineterminator='\r\n');w.writeheader();w.writerows(rows);lit.write_bytes(buf.getvalue().encode())
source=R.parent/'source/latex_sources/SGA5_FR/current/s5.tex'
receipt={'utc':datetime.now(timezone.utc).isoformat(),'actor':'root, GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; no human verification','before':before,'after':{rel:sha((R/rel).read_bytes()) for rel in edits}|{'TOME_references.bib':sha(bib.read_bytes()),'LITERATURE.tsv':sha(lit.read_bytes())},'primary':{'path':str(source),'sha256':sha(source.read_bytes()),'actual_text_read':['10765--10855: Corollary7.2 statement and local proof, plus part of Lemma7.2.1','11010--11335: full Theorem8.1, Lemma8.2, Corollary8.3, Lemmas8.4.1/8.4.3, Proposition8.5 and their local proofs; opening8.6 also returned'],'facsimile':False},'source_defect':'7.1--7.2 are weak Lefschetz, not the cohomological blow-up decomposition. The S7 proof now cites 8.1,8.3,8.5(b). The codim2 candidate uses the already reviewed Saito Chow formula.','mathematical_change':'none; exact source locator and prose line breaks only','layout_before':json.loads((B/'records/BUILD_REPORT.json').read_text()),'layout_after':'pending rebuild and rendered review','frozen_ledgers':'unchanged; this later correction is explicit','chapter4_admitted':False}
out.write_text(json.dumps(receipt,indent=2)+'\n')
with (R/'records/HOW_THE_RUN_WORKED.md').open('a') as f:f.write('\n## Exact blow-up source correction, 6 December 2026\n\nDuring the actual-codimension-two source binding, root reopened SGA5 VII7.2 and recognized that the selected-axis paragraph had cited the weak-Lefschetz pages for the blow-up decomposition. Root then read VII8.1--8.5 and their local proofs in the supplied French LaTeX and corrected the pointer to 8.1,8.3,8.5(b), pp327--332. The formulas and argument were unchanged. The earlier frozen source ledgers remain intact; their exact original reading is not relabelled as a verification of the different blow-up section. The codim2 Chow-family candidate cites the already verified Saito Prop2.7(ii) pp107--108. The correction precedes visual acceptance and S7 master placement.\n')
print(json.dumps({'utc':receipt['utc'],'receipt_sha256':sha(out.read_bytes()),'source_locator_correction':True,'measured_paragraphs_rephrased':4},indent=2))
