#!/usr/bin/env python3
"""Record opened Moretti inputs without copying source originals into the book."""
from pathlib import Path
import csv, hashlib, json
from datetime import datetime, timezone

base = Path(__file__).resolve().parents[2]
book = base / 'TOME_II_B'
sources = [
 ('MORETTI-2026-V1', 'tmp_sources/ch03_moretti2610.17536v1_source/hyperelliptic-K3-MMP_12.tex', 'https://arxiv.org/src/2610.17536v1', 'Introduction110-190, mathematical sections198-740; selected bibliography; duplicate older text after981 excluded', 'A-C known geometry; F very-general families; D/E integral comparison. Main source opened after own integral save, except the disclosed introductory method sketch.'),
 ('MORETTI-2026-PDF', 'tmp_sources/ch03_moretti2610.17536v1.pdf', 'https://arxiv.org/pdf/2610.17536v1', 'Pinned version companion; actual mathematical reading used supplied author TeX', 'PDF retained outside deliverable; no whole-PDF visual audit claimed.'),
 ('HUYBRECHTS-RATIONAL-CURVES', 'tmp_sources/ch03_huybrechts_K3Global.pdf', 'https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf', 'Author draft printed259-263: Chapter13 Theorem1.1 statement/proof and Corollaries1.4-1.5', 'Rational-curve generation, primitive Picard-rank-one divisor consequence. Published book2016; draft pagination recorded.'),
 ('BV-POINT-CLASS', 'tmp_sources/beauville_voisin2004_primary_bivariant.pdf', 'https://doi.org/10.1090/S1056-3911-04-00341-8', 'Published417-419: Theorem1(a)-(c), Section2.1 common canonical point/product proof, Remark2.4', 'Only common canonical point and divisor antecedent used in the own integral proof; no circular use of small diagonal.'),
 ('SERRE-HILBERT', 'tmp_sources/ch03_serre_topics_galois.pdf', 'https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf', 'Second edition cover/copyright; printed19-27 full: definitions3.1.1-3.1.2, Props3.3.1/3.3.5 with proofs, Th3.4.1 and displayed proof routes', 'Exact degree-two completion after source comparison; classical cited number-theory inputs not independently reproved.'),
 ('BAYER-MACRI-MMP', 'tmp_sources/ch03_bayer_macri1301.6968v4.pdf', 'https://arxiv.org/pdf/1301.6968v4', 'Th1.5 p5; Th5.7 p21; Th12.3/12.4 p48 and proof12.4 p49; Prop13.1(a) p51 and partial(b,c); Lem13.3 p52; incidental examples55-57', 'Selected exact antecedents only. Not a complete audit of all MMP proofs. v4 correction of Section13 normalization disclosed.'),
 ('SAWON-FIBRATION', 'tmp_sources/ch03_sawonmath0509224v3.pdf', 'https://arxiv.org/pdf/math/0509224v3', 'Authorp3 Theorem2 statement; p6 Mukai setup; pp14-15 and17 proof portions; p16 not read', 'Selected fibration antecedent, including g,n>=2. No full local proof reading claimed.'),
]
rows=[]
for ident, rel, url, scope, boundary in sources:
    p=base/rel
    rows.append(dict(source_id=ident, source_original_outside_deliverable=rel, sha256=hashlib.sha256(p.read_bytes()).hexdigest(), url=url, opened_scope=scope, boundary=boundary))
receipt={'recorded_at_utc':datetime.now(timezone.utc).isoformat(), 'worker':'/root/proof_structure', 'sources':rows, 'chronology':'Own integral first-save receipt predates the integral source reading. Exact-degree-two completion is explicitly post-source. See derivations/ch03_moretti_incidence_source_comparison.md.'}
(book/'records/CH03_MORETTI_PRIMARY_RECEIPTS.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (book/'records/CH03_MORETTI_LITERATURE_PROPOSED.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t');w.writerow(['source_id','citation','statement','locator','reading_scope','status','boundary'])
    w.writerow(['CH03-PRI-MORETTI','CH03-Moretti2026','Rational incidence C and hyperelliptic connection A for complex projective rho1 K3; B exact quadratic points after finite number-field extension; F very-general primitive families; E nonreduced constant-cycle image','TheoremsA-C, CorollaryE, PropositionF; sections2-4; pinned v1','Main mathematical author TeX110-740 read, with chronology and exact-degree completion recorded','verified exact known-source scope; own formal integral conclusion proved fully','No arbitrary-point/fixed-genus strengthening ofA; no motive retraction; exact-degree2 completion is post-source.'])
    w.writerow(['CH03-PRI-HUYBRECHTS-RATIONAL','CH03-HuybrechtsK32016','Primitive ample Picard generator on a complex rho1 K3 has an integral rational-curve representative','Chapter13 Theorem1.1/Corollary1.5, draft259-263','Statements and local proof opened','verified classic antecedent; primitive consequence proved','Author draft pagination; no use of full small diagonal.'])
    w.writerow(['CH03-PRI-SERRE-HILBERT','CH03-SerreGalois2007','Hilbert irreducibility on a rational number-field variety yields dense irreducible fibres of a generically integral finite cover','Propositions3.3.1/3.3.5 and Theorem3.4.1, pp23-27','Printed19-27 opened, local arguments included','verified classic input','Used for exact quadratic degree; no bound on preliminary finite extension.'])
print(json.dumps({'receipt':'records/CH03_MORETTI_PRIMARY_RECEIPTS.json','sources':len(rows)}))
