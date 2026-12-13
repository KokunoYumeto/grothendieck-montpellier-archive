#!/usr/bin/env python3
"""Seal the exposed coordinator comparison before guarded admission."""
from pathlib import Path
import hashlib,json,datetime
B=Path(__file__).resolve().parents[1]
R=B/'records/C3_158_COORD'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
assert not (R/'FINAL_REVIEW.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
records={
 'brackets':'records/C3_158_BRACKETS_INDEPENDENT/LITERATURE_SEARCH.md',
 'orbit':'records/C3_158_ORBIT_INDEPENDENT/GATE5_NEAREST_PRIMARY_WORK.md',
 'pl':'records/C3_158_KERNEL_INDEPENDENT/GATE5_PRIMARY_COMPARISON.md',
 'ep':'records/C3_158_EP_INDEPENDENT/LITERATURE.tex',
 'source':'records/C3_158_SOURCE_REVIEW/source_worker/SOURCE_FINDINGS.tsv'}
literature={}
def lit(key,family,scope,identifier,authors,title,date,how):
 literature[key]=dict(reading_record=records[family],scope=scope,identifier=identifier,authors=authors,title=title,date=date,how_used=how)
lit('BieriStrebel2016','pl','Section 3.2 pp. 15--16; Corollaries A5.3 and A5.5 pp. 22--23 of version 3','arXiv:1411.2868v3','Robert Bieri; Ralph Strebel','On Groups of PL-homeomorphisms of the Real Line','2016','Endpoint characters for groups; comparison only for the proper-embedding monoid, whose comma equivalence is separately proved.')
lit('BrinSquier1985','pl','p. 493, following (2.14)','Inventiones Mathematicae 79 (1985), 485--498','Matthew G. Brin; Craig C. Squier','Groups of piecewise linear homeomorphisms of the real line','1985','Classical endpoint-slope abelianization; it does not supply the noninvertible equalizing embeddings.')
lit('Schwede2008HomotopyGroups','ep','Lemma 5.2, pp. 1339--1340','doi:10.2140/gt.2008.12.1313','Stefan Schwede; proof explicitly credited to Neil Strickland','On the homotopy groups of symmetric spectra','2008','Countable injection contraction, with Strickland explicitly credited; extension to arbitrary infinite cardinality and right ideals proved in full.')
lit('MargolisSaliolaSteinberg2015','ep','Theorem 6.15 and Corollary 6.18, pp. 3073--3074','doi:10.4171/JEMS/579','Stuart Margolis; Franco Saliola; Benjamin Steinberg','Combinatorial topology and the global dimension of algebras arising in combinatorics','2015','Action-category poset reduction under the precise right PP hypotheses; direct realization construction kept separate.')
lit('Konieczny2010Centralizers','ep','Proposition 2.2, Theorem 2.3 and Remark 2.4, pp. 307--308','doi:10.1017/S0004972710000304','Janusz Konieczny','Centralizers in the semigroup of injective transformations on an infinite set','2010','Human minimal-ideal classification with left-to-right composition explicitly converted.')
lit('EastGouldMillerQuinnGregsonRuskuc2024','ep','pp. 8--9 of the 34-page article; institutional cover sheet distinguished','doi:10.1112/jlms.12944','James East; Victoria Gould; Craig Miller; Thomas Quinn-Gregson; Nik Ruskuc','On the diameter of semigroups of transformations and partitions','2024','Baer--Levi and dual minimal-ideal descriptions, at their classical algebraic scope.')
lit('Armstrong1965OrbitC3','orbit','Introduction p. 639 and Theorem 3 p. 646; reproduced on thesis PDF leaves 5--12','doi:10.1017/S0305004100038974','M. A. Armstrong','On the fundamental group of an orbit space','1965','Comparison with orbit-space quotients by stabilizers. No unverified equivariant triangulation is assumed for an arbitrary nerve.')
lit('Steinberg2024OrbitC3','orbit','Version 3, Section 3.3 and Proposition 3.3, pp. 9--10','arXiv:2306.16379v3','Benjamin Steinberg','Topology and monoid representations I: Foundations','2024-04-02','Exact action-category convention and regular-action contraction, distinguished from the full period classification.')
lit('GraySteinberg2017OrbitC3','orbit','Version 1, Section 5.2 pp. 19--20 and Corollary 6.7 p. 23','arXiv:1706.04387v1','Robert D. Gray; Benjamin Steinberg','Topological finiteness properties of monoids. Part 1: Foundations','2017-06-14','Free equivariant models, with opposite arrow convention explicitly stated; bounded comparison.')
lit('Montpellier158Working','source','PDF leaves/scans 18, 20--38 and 59; archive footers one less','https://grothendieck.umontpellier.fr/158.pdf; SHA256 2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733','Alexandre Grothendieck','Working manuscript, Montpellier cote 158','undated; consulted 2026-12-12','Primary statements, six atomic findings, cancelled scopes and later corrected hypotheses. The selected crops and exact version receipts are retained; the full primary PDF is external.')
lit('Wehrung2018HomotopyGroupoids','brackets','Definition 6.1 and Propositions 6.2--6.3, printed p. 15','arXiv:1712.02787v2','Friedrich Wehrung','Gcd-monoids arising from homotopy groupoids','2018-05-16','The full-simplex specialization gives the pair-group free basis; no exhaustive novelty claim.')
lit('Witzel2019OreCategories','brackets','Section 1.3, Theorem 1.6, printed pp. 4--5 of the inspected arXiv text','arXiv:1710.02992; doi:10.2140/agt.2019.19.1477','Stefan Witzel','Classifying spaces from Ore categories with Garside families','2019','The cancellative fraction theorem is a stronger-hypothesis comparison, not a proof of the chosen-bracket kernel statement.')
files=[p for p in R.iterdir() if p.name in ['HEAD.tex','BRACKETS_SECTION.tex','ORBIT_SECTION.tex','PL_SECTION.tex','EP_SECTION.tex','EXTRA_PL.bib','EXTRA_EP.bib','EXTRA_ORBIT.bib','EXTRA_BRACKETS.bib','COORDINATOR_REVIEW.md','CENTRAL_PROOF_CHECKS.json']]
relative=[
 'records/C3_158_BRACKETS_INDEPENDENT/FIRST.tex',
 'records/C3_158_BRACKETS_INDEPENDENT/COMPARISON.md',
 'records/C3_158_BRACKETS_INDEPENDENT/CHOICE_CONTROL_PARAGRAPH.tex',
 'records/C3_158_BRACKETS_INDEPENDENT/CLOSEST_WORK_PARAGRAPH.tex',
 'records/C3_158_BRACKETS_INDEPENDENT/CHECKSUM_RECEIPT.md',
 'records/C3_158_ORBIT_INDEPENDENT/independent_derivation_v1.md',
 'records/C3_158_ORBIT_INDEPENDENT/orbit_companion.tex',
 'records/C3_158_ORBIT_INDEPENDENT/UNIFORM_PERIOD_AUDIT.md',
 'records/C3_158_ORBIT_INDEPENDENT/POSTSEAL_COMPARISON.md',
 'records/C3_158_ORBIT_INDEPENDENT/SOURCE_DEPENDENCIES.md',
 'records/C3_158_ORBIT_INDEPENDENT/integration_seal.json',
 'records/C3_158_KERNEL_INDEPENDENT/FIRST_DERIVATION.tex',
 'records/C3_158_KERNEL_INDEPENDENT/PL_KERNEL_COMPANION.tex',
 'records/C3_158_KERNEL_INDEPENDENT/COMPARATIVE_VERDICT.md',
 'records/C3_158_EP_INDEPENDENT/FIRST.tex',
 'records/C3_158_EP_INDEPENDENT/ADDITIONAL_CHECK.tex',
 'records/C3_158_EP_INDEPENDENT/COMPARISON.tex',
 'records/C3_158_EP_INDEPENDENT/FINAL_SEAL.json',
 'records/C3_158_SOURCE_REVIEW/source_worker/SOURCE_FINDINGS_APPENDIX.tex',
 'records/C3_158_SOURCE_REVIEW/source_worker/CHECK_EVENTS_candidate.tsv',
 'code/c3_admit_158.py']+list(records.values())
files+=list(dict.fromkeys(B/p for p in relative))
assert all(p.is_file() for p in files)
seals={
 'brackets':dict(path=relative[0],sha256='4a4b3a42862ea5d7701c29d82899e18c61ffbef4d872390e28192638557b5932',sealed_utc='2026-12-12T07:23:48.323387+00:00'),
 'orbit':dict(path='records/C3_158_ORBIT_INDEPENDENT/independent_derivation_v1.md',sha256='75079d983c4e00ac85705acfca53f7cdcd6221ed0aad52563a9a54cf68fe839e',sealed_utc='2026-12-12T06:50:06+00:00'),
 'rational_pl':dict(path='records/C3_158_KERNEL_INDEPENDENT/FIRST_DERIVATION.tex',sha256='9603e4323ef0bc947727b2daa4194aaec0ab70576fec522fe6612f1580a651c7',sealed_utc='2026-12-12T06:55:35.827441+00:00'),
 'transformations':dict(path='records/C3_158_EP_INDEPENDENT/FIRST.tex',sha256='aa2d3b7e06db9c7db0246d3d4751ce5b6da40d73f9e674e761f993fd0685ad52',sealed_utc='2026-12-12T07:00:01.784446+00:00')}
for v in seals.values():assert sha(B/v['path'])==v['sha256']
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
event=dict(statement_id='thm:bracket158-kernel',date=now,who=ATTR+'; coordinator',type='targeted proof check',outcome=r'Checked the complete fresh bracket proof and post-seal comparison. The four-arrow control has \(\beta(a,a)=1\) or \(s\) before the quotient, and its identity relator kills \(s\). The manuscript already states the return condition; this is not a new source finding. Wehrung and Witzel comparison scopes are explicitly bounded.',original_statement_id='B-03941')
result=dict(ready=True,at_utc=now,attribution=ATTR,coordinator_exposure='Exposed to inherited C2 proofs before current preparation; independent workers have their separate immutable first seals and precise exposure declarations.',checked_files={p.relative_to(B).as_posix():sha(p) for p in files},first_proof_seals=seals,check_events=[event],previous_central_events='Twenty-one actual proof checks were already entered at 07:30:27.441910 UTC; CENTRAL_PROOF_CHECKS.json preserves their exact content. They are not appended again.',literature=literature,limits='No human expert review or formal-assistant certificate. Uniform periods and auxiliary factors retain their post-seal statuses. Primary-source comparison does not imply exhaustive literature coverage.')
(R/'FINAL_REVIEW.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(at_utc=now,checked_files=len(result['checked_files']),first_seals=len(seals),literature=len(literature)),indent=2))
