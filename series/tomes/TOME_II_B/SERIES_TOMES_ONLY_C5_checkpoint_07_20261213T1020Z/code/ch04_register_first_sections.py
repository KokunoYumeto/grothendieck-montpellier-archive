#!/usr/bin/env python3
"""Register the first checked Chapter 4 draft sections; no chapter admission.

Run once. Master inventory and check-event tables remain unchanged here.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent
stamp = datetime.now(timezone.utc).isoformat()
receipt_path = ROOT / 'records/CH04_FIRST_SECTIONS_REGISTERED.json'
assert not receipt_path.exists()
bib = ROOT / 'TOME_references.bib'
old_bib = bib.read_text()
entries = r'''

@incollection{CH04-FGA212,
 author={Grothendieck, Alexander},
 title={Techniques de construction et th{\'e}or{\`e}mes d'existence en g{\'e}om{\'e}trie alg{\'e}brique. {III}: Pr{\'e}sch{\'e}mas quotients},
 booktitle={S{\'e}minaire Bourbaki, Expos{\'e} 212},
 year={1961},
 pages={99--118},
 note={Verified: supplied FGA LaTeX, February 1961 exposition. Theorems 5.1 and 5.3, Corollaries 5.4--5.5, original-page markers 110--112; Theorem 7.2 and Corollaries 7.3--7.4, markers 115--116. Root and a separate worker opened these bounded passages. No independently inspected printed-page claim or complete foundational proof audit.}
}
@incollection{CH04-SGA4XIV,
 author={Artin, Michael},
 title={Th{\'e}or{\`e}me de finitude pour un morphisme propre; dimension cohomologique des sch{\'e}mas alg{\'e}briques affines},
 booktitle={Th{\'e}orie des topos et cohomologie {\'e}tale des sch{\'e}mas, Tome 3},
 series={Lecture Notes in Mathematics},
 volume={305},
 publisher={Springer},
 year={1973},
 note={Verified: supplied SGA4 LaTeX, Expose XIV, Theorem 3.1 and Corollary 3.2, original-page markers 159--160. Root and a separate worker opened the statement and hypotheses; no full affine-Lefschetz proof audit.}
}
@incollection{CH04-SGA4XVII,
 author={Deligne, Pierre},
 title={Cohomologie {\`a} supports propres},
 booktitle={Th{\'e}orie des topos et cohomologie {\'e}tale des sch{\'e}mas, Tome 3},
 series={Lecture Notes in Mathematics},
 volume={305},
 publisher={Springer},
 year={1973},
 note={Verified: supplied SGA4 LaTeX, Expose XVII, section 5.4.2 and Theorem 5.4.3, original-page markers 367--368. Root and a separate worker opened the compactifiability hypotheses and derived Kunneth statement; no complete Kunneth proof audit.}
}
@incollection{CH04-SGA4XVIII,
 author={Deligne, Pierre},
 title={La formule de dualit{\'e} globale},
 booktitle={Th{\'e}orie des topos et cohomologie {\'e}tale des sch{\'e}mas, Tome 3},
 series={Lecture Notes in Mathematics},
 volume={305},
 publisher={Springer},
 year={1973},
 note={Verified: supplied SGA4 LaTeX, Expose XVIII, Theorem 3.2.5 and formula 3.2.6.2, original-page markers 585--586; the separate worker additionally checked composition 3.1.13 at marker 576. Root opened the positive smooth orientation and lisse perfect-pairing passages. No complete foundational duality proof audit.}
}
'''
keys=['CH04-FGA212','CH04-SGA4XIV','CH04-SGA4XVII','CH04-SGA4XVIII']
assert all('{'+key+',' not in old_bib for key in keys)
backup=ROOT/'records/history/ch04_first_sections_20261205'
backup.mkdir(exist_ok=False)
shutil.copy2(bib,backup/bib.name)
lit=ROOT/'LITERATURE.tsv'
shutil.copy2(lit,backup/lit.name)
milne_old='The 2008 course-note errata were also checked}'
milne_new='The 2008 course-note errata were also checked. Additional bounded Chapter 4 verification: Proposition 8.1 and the degree paragraph p. 12, Theorem 8.2 pp. 13--14, including finite scheme kernels and arbitrary-characteristic multiplication degree}'
assert old_bib.count(milne_old)==1
new_bib=old_bib.replace(milne_old,milne_new)
sga_old='Theorem 2.3.8 and Remarks 2.3.9--2.3.10}'
sga_new='Theorem 2.3.8 and Remarks 2.3.9--2.3.10. Additional Chapter 4 readings: Rapport 1.8, Theorem 4.10 and 4.11, and Applications 1.13. The supplied Cycle 2.3.1 transcription has an inconsistent negative smooth orientation; the cited positive orientation is independently checked in SGA4 XVIII 3.2.5. No error in the original printed SGA4 1/2 edition is asserted}'
assert new_bib.count(sga_old)==1
new_bib=new_bib.replace(sga_old,sga_new)+entries
bib.write_text(new_bib)
with lit.open(newline='') as stream:
    reader=csv.DictReader(stream,delimiter='\t');fields=reader.fieldnames
    rows=list(reader)
assert all(row['identifier'] not in keys for row in rows)
new_rows=[
 ('CH04-FGA212','Grothendieck, Alexander','Preschemas quotients','1961','Exact isogeny inverse denominator','Finite locally free effective quotients, degree/rank and field-valued group quotients; Expose 212, 5.1, 5.3--5.5, 7.2--7.4, pp.110--112 and115--116.'),
 ('CH04-SGA4XIV','Artin, Michael','Dimension cohomologique des schemas algebriques affines','1973','Actual Gysin kernel trace remainder','Affine cohomological dimension; XIV Corollary3.2, original-page markers159--160.'),
 ('CH04-SGA4XVII','Deligne, Pierre','Cohomologie a supports propres','1973','Actual Gysin kernel trace remainder','Compact-support derived Kunneth; XVII 5.4.2 and Theorem5.4.3, markers367--368.'),
 ('CH04-SGA4XVIII','Deligne, Pierre','La formule de dualite globale','1973','Actual Gysin kernel trace remainder','Positive smooth orientation and lisse Poincare duality; XVIII Theorem3.2.5 and formula3.2.6.2, markers585--586.'),
]
with lit.open('a',newline='') as stream:
    writer=csv.DictWriter(stream,delimiter='\t',fieldnames=fields,lineterminator='\n')
    for key,author,title,date,where,how in new_rows:
        writer.writerow(dict(identifier=key,authors=author,title=title,date=date,where_used=where,how_used=how,url='',verification='verified: bounded primary LaTeX passages opened by root and separate worker; exact scopes in CH04_S3_S4_S5_ROOT_COMPARISON.json; no scan downloaded'))

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
source_scopes={
 'source/latex_sources/FGA_FR/current/fr/212.tex': '1--90,540--645,746--797',
 'source/latex_sources/SGA4_FR/current/14/14.tex': '1--54,680--755',
 'source/latex_sources/SGA4_FR/current/17/17.tex': '1--54,4801--4845',
 'source/latex_sources/SGA4_FR/current/18/18.tex': '1--45,5753--5789,5780--5862',
 'source/latex_sources/SGA4HALF_FR/src/sga4.5-2.tex': '30--110,194--242,244--320,991--1050',
 'source/latex_sources/SGA4HALF_FR/src/sga4.5-6.tex': '480--538',
 'source/latex_sources/SGA4HALF_FR/src/sga4.5-4.tex': '888--930; local transcription orientation inconsistency only',
}
comparison={
 'utc':stamp,
 'provenance':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B; no human verification',
 'root_initial_freeze':'records/CH04_ROOT_STATEMENT_FIRST_INITIAL_FREEZE.json',
 'separate_clean_freeze':'records/derivations/ch04_integral_trace_clean_freeze_receipt_2026-12-05.md',
 'separate_clean_proof_sha256':sha(ROOT/'records/derivations/ch04_integral_trace_clean_proof_frozen_2026-12-05.md'),
 'root_read_scope': 'Entire frozen S3/S4/S5 proof, complete source-and-verification receipt, freeze receipt, and all 306 lines of its computation program read; computations rerun and exact JSON equality checked.',
 'root_rerun':'records/CH04_INTEGRAL_TRACE_ROOT_RERUN.json',
 'S3':{'label':'thm:ch04-integral-lefschetz-algebra','comparison':'Current source001 prop-bl-universal, lines175--184, read after root derivation. Its longest-block peeling proof is distinct from the root bottom-threshold projection proof; both are retained. The clean worker boundary-projector formula is equivalent to the latter and is printed as an additional explicit formula.','status':'proof checked at stated integral scope; literature novelty not claimed by this record'},
 'S4':{'label':'prop:ch04-isogeny-inverse-denominator','comparison':'Full prop:bpa-exponent proof, lines486--519, in inherited b_picard_albanese.tex read after root and separate derivations. The descent equivalence agrees; the expanded primary-component rank proof supplies explicit arbitrary-field scheme detail.','status':'proof checked at stated scope; follows classical quotient theory; no novelty claim','unopened_inherited_reference':'Mumford1970 p.169 was not independently opened here and is not used as the new production dependency.'},
 'S5':{'label':'prop:ch04-gysin-trace-remainder','comparison':'Current source001 prop-bl-actual-kernel, full statement and proof, lines2536--2598, read after root and separate derivations. Shift, twist, boundary map, empty case and tensor power match.','status':'proof checked at stated range; no weight or semisimplicity assumption added'},
 'root_primary_local_sources':[{ 'path':path,'sha256':sha(WORK/path),'opened_lines':scope}for path,scope in source_scopes.items()],
 'root_primary_web':{'url':'https://www.jmilne.org/math/xnotes/AVs.pdf','version':'January2,2022','opened':'Title and conventions, Proposition8.1, degree/rank paragraph, Theorem8.2 with local proof, printedpp.12--14','local_full_pdf_copied':False},
 'earlier_citation_recheck':{'place':'chapters/01_correspondences.tex, trace characterization paragraph citing SGA4HalfCycles IV2.3.1--2.3.2','result':'The existing production formula has the correct trace compatibility and no negative smooth orientation. No mathematical change required. Bibliography note now records the supplied-transcription inconsistency without asserting a published-source error.'},
 'incidental_root_exposure': 'A too-broad rg over volume TeX printed snippets from Brauer/local-cycle texts, and a filename-directed read of E_IIIB_05_POINCARE printed formal-group snippets. These were not target S4 sources and are not claimed as checks. Later work on affected clauses must not claim wholly unexposed root reading.',
 'admission':'First sections only. Chapter4 census, source-label mapping, full referee, complete chapter and dual build are still pending. No master status updated by this script.'
}
with (ROOT/'records/CH04_S3_S4_S5_ROOT_COMPARISON.json').open('x') as stream:
    json.dump(comparison,stream,indent=2);stream.write('\n')
for path,text in {
 'REPORT.md':f'\n\n## Chapter 4 first checked sections — {stamp}\n\nThe sole active drafting chapter now contains the integral unit-string algebra (both bottom-projection and longest-block methods), exact isogeny inverse denominator, and actual-Gysin-kernel trace identity. Root and the fresh S3/S4/S5 worker agree at the exact scopes recorded in records/CH04_S3_S4_S5_ROOT_COMPARISON.json. Its finite controls were rerun exactly; a naive tuple/list comparison failure was corrected without modifying the worker output. No Chapter4 admission or complete-census claim is made. The supplied SGA4½ Cycle2.3.1 transcription has a negative smooth orientation inconsistent with its next display and SGA4 XVIII3.2.5; the original printed SGA4½ was not inspected. The earlier Chapter1 trace formula has the correct convention.\n',
 'records/HOW_THE_RUN_WORKED.md':f'\n\n## Chapter 4 first production sections — {stamp}\n\nRoot first derived bottom-threshold string projections from the unit-shift definition; the later inherited proof used longest-block removal, so both methods are retained. A fresh worker independently found the equivalent top-and-bottom projector formula. For isogenies the kernel-pair descent argument fixes the exact exponent, while FGA finite quotients and Milne multiplication degree settle the prime support without reducing to points. For the affine trace identity, root and the fresh worker both began with duality and cancellation; the production proof spells out the boundary shift and twist. All source exposure and finite controls are recorded separately. Root also froze an S6 incidence argument before comparing any project proof, and a route-informed S1 continuation with its earlier exposure explicitly disclosed; neither is silently classified as a new blind proof.\n',
 'DECISIVE_STEPS.md':f'\n\n## Chapter 4 initial exact controls — {stamp}\n\nFor thm:ch04-integral-lefschetz-algebra the decisive step is separation of string lengths by integral boundary projections. Root independently checked n=0..7; the fresh worker checked 207025 basis actions and independent word spans over F2,F3,F5. Weighted sl2 lowering fails the full-algebra control at n=2 mod2. For prop:ch04-isogeny-inverse-denominator the decisive step is scheme-level descent, not pointwise invariance; exact lattice kernels distinguish exponent2 from degree16 and mu_p distinguishes scheme exponentp from point exponent1. For prop:ch04-gysin-trace-remainder the decisive step is the boundary surjection after dualizing the stated injection. Exact point counts and rational trace models reject reversed twist, reversed parity and omitted boundary injection. These finite controls supplement the proofs and do not replace their universal quantifiers.\n'
}.items():
    with (ROOT/path).open('a') as stream:stream.write(text)
assert (ROOT/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
receipt={'utc':stamp,'chapter':4,'admitted':False,'master_tables_modified':False,'new_bibliography_keys':keys,'files':{str(path.relative_to(ROOT)):sha(path) for path in [bib,lit,ROOT/'TOME.tex',*sorted((ROOT/'chapters').glob('04_*.tex'))]}}
with receipt_path.open('x') as stream:json.dump(receipt,stream,indent=2);stream.write('\n')
print(json.dumps(receipt,indent=2))
