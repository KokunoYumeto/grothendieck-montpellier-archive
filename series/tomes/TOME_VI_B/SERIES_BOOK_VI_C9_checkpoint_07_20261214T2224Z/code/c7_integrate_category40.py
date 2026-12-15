#!/usr/bin/env python3
"""Record the exact forty-arrow model and the complete original lower13 claim."""
from datetime import datetime, timezone
import json
from c7_record_result import B, record_result

data={r['inventory_id']:r for r in json.loads((B/'work_notes/c7_category40_statements.json').read_text())['entries']}
note='''# Root review of the exact forty-arrow construction

Root read the entire complete statement-first note and its full subsequent
source comparison, both full original JSON proof fields at rows91 and172,
the entire375-line printed chapter, the full254-line new finite checker,
and its verification summary. Root also freshly read the full453-line
checked CP77 chapter and the full286-line constant-minimal-act-compression
chapter, the quotient definition and twelve-pair congruence in CP110,
and all four annulus products with their algebraic verification in the
five-finite-resolutions chapter. This is a source-exposed root check.
No old census, CP77 resolution, old forty-arrow code, or old89-element
comparison certificate was rerun or newly certified.

The monoid law retains the opposite ordinal product. O contains exactly
the identity and the six monotone equal-first-two maps; D is a two-sided
ideal. The raw floor identity and even-translation equivariance prove
the actual normalization map and the action law. The parity and repeated
coordinate arguments exclude both removed states from the retained image.
The exact category therefore has29+1+10 arrows.

The old ideal consists of the literal twelve(x_ij,c_k) elements, with
shape2 by6. Every one acts as the constant state(i,i,i), so the exact
opposite right act meets every hypothesis of the checked compression.
Reversing the four compression products gives P of order17+60=77.
The formula Kar(N;1,e)^op(u,v)=uNv=vPu identifies the Karoubi categories
on objects, arrows and composition. Opposing the exact compression
functor gives the printed F; simplex and barycentric-coordinate reversal
gives the actual realization homeomorphism used in the comparison.

The map Phi keeps all17 old outside elements and sends(s,(j,k)) to the
same annulus class. The12 old minimal elements coincide with precisely
the12 constant-row classes; the remaining60 band representatives are
distinct. The four exhaustive product types, including old products
entering the ideal, prove a unital monoid isomorphism to the exact CP77
model whose full proof was read. The new finite check matches the stated
8410 action,290 convention,5929 isomorphism and1142 functor equations.
This verifies the actual topology through the printed functors and the
checked CP77 theorem, with no rational-profile substitution.

The original C40 proof uses a50-arrow collage and an89-element tagged
monoid with a separate integral quotient comparison. Its displayed
comma contraction has the correct equation r_00 i_0 alpha=alpha.
The current proof supplies a different fully specified comparison for
the identical source model. No error in that original statement or its
displayed categorical maps is identified, and the historical numerical
certificates are outside this review's computational scope.

B652's universal bound follows on the identical category from the proved
global lower16; its exact40 existence clause is now provided by the
complete construction above. Well-ordering supplies the minimum and the
whole original interval[13,40]. The old12-arrow census is not recertified.
The producer corrected missing backslashes before quad/qquad spacing
commands in the new printed draft; root checked the final spacing commands.
The mathematical formulas are unchanged.
The preserved first-save note's wording and hash remain intact.
'''
(B/'work_notes/c7_category40_root_review.md').write_text(note+'\nRecorded '+datetime.now(timezone.utc).isoformat()+'.\n')
records='work_notes/c7_category40_independent.md; work_notes/c7_category40_statements.json; work_notes/c7_category40_root_review.md; code/c7_cp2_category40_independent/verification_summary.json'
credit='Original exact assertions: AI-produced FINMON archive. Complete target-statement-first reconstruction, exact finite verification and later original-source comparison: GPT-6 Astra Pro (OpenAI), /root/frontier. Complete source-exposed root check: GPT-6 Astra Pro (OpenAI), root. No human expert audit or priority claim.'
checks='Complete proof saved06:24:44UTC before both original target proof fields were first opened after06:30:31UTC. Worker then read both original proofs in full. Root read both exact original statements and proofs, the entire new chapter and finite checker, the full checked CP77 and compression proofs, and the exact annulus quotient/product definitions. Fresh computation covers one specified construction and its maps; no historical census or resolution rerun.'
for row_id,label,title,reason in [
 ('B-00659','thm:finmon-cp2-upper40','The exact forty-arrow category','The exact source29-element monoid and ten-state action define40 arrows. Their proper constant minimal ideal permits the actual dual compression, whose displayed unital isomorphism identifies it with the exact checked CP77 monoid. The explicit Karoubi functor and inclusion give the required homotopy equivalence.'),
 ('B-00652','thm:finmon-cp2-lower13','The thirteen-arrow bound with its forty-arrow example','The checked global lower16 implies the original lower13 on the same category, and the full specified40-arrow construction is now proved. Its existence makes the minimum well-defined and proves the entire original interval[13,40], including the source-specific example.')]:
 record_result(row_id=row_id,chapter='chapters/finmon_cp2_category40.tex',label=label,title=title,environment='theorem',after='chapters/finmon_weaker_bounds_and_support',checks=checks,credit=credit,reason=reason,faithfulness='Every clause of '+data[row_id]['source_id']+' retained, including all exact construction formulas or the particular40-arrow example, and identities counted.',records=records,human_names='Daniel Quillen; Saunders Mac Lane; Allen Hatcher; Oren Ben-Bassat, at the exact recorded scopes of the checked prerequisites',human_sources='Quillen1973; MacLaneAct27; Hatcher2002; BenBassatFiniteModel',human_loci='Quillen, Higher algebraic K-theory I, Theorem A and dual formulation pp.93–96; Mac Lane, Homology X Theorem2.1 and Corollary2.2 pp.280–283 and section5 p.290; Hatcher Corollary4.33 pp.367–368; Ben-Bassat AI declaration and annulus Appendix p.18 through the checked CP77 provenance.',human_reading='Adopts the exact primary readings recorded for compression and CP77; root freshly read both complete printed proofs and the quotient/product definitions. No fresh whole-human-source reading or original numerical-certificate audit is claimed.',source_exposure='Both original target proofs closed until after complete save2026-12-14T06:24:44.173919Z; both first read after06:30:31UTC. Earlier full checked CP77 and compression proof exposure is explicitly disclosed, including the shared old monoid and ten-state construction. Root subsequently read the full original and current proofs.',scope=data[row_id]['statement'],events=[('/root/frontier','independent re-proof','Complete exact-statement proof, including actual construction and maps, saved before the original target proof was opened; all prerequisite exposure disclosed.'),('/root/frontier','targeted proof check','Both full original target proofs read after complete derivation; exact source scope agrees; historical census and89-element certificates not recertified.'),('root','targeted proof check','Full original and new proofs, exact CP77/compression prerequisites, annulus definitions and complete finite checker read; all actual maps verified at the scope of the root review.')]+([('/root/frontier','computation or formal certificate','One exact finite construction:8410 action equations,290 convention identities,5929 isomorphism products and1142 functor compositions; full tables/maps retained.')] if row_id=='B-00659' else []),literature_keys=['FinArchiveTwenty','Quillen1973','MacLaneAct27','Hatcher2002','BenBassatFiniteModel'],source_tier_basis='Complete separate exact-statement reconstruction from explicitly read checked prerequisites, followed by full original-proof comparison and root full proof review; finite formulas independently constructed at the stated scope.',original_statement=data[row_id]['statement'])
