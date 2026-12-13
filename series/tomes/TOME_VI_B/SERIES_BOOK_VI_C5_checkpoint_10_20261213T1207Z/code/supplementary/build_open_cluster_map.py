from pathlib import Path
import re,csv,json
base=Path('/workspace/scratch/09f3b1492ff9');src=base/'source_b';out=base/'work/supplementary'
records=[]
for block in (src/'index/AG_OPEN_RECORDS.md').read_text().split('\n## ')[1:]:
 lines=block.splitlines();eid=lines[0].strip();d={}
 for ln in lines:
  if ln.startswith('- ') and ': ' in ln:
   k,v=ln[2:].split(': ',1);d[k]=v
 records.append((eid,d))
classification={
'E:REVLOC:D.2.4':('direct reversible-localizer classification','The reverse-excision counterexample excludes ordinary weak homotopy equivalences from the reversible class, but cannot turn zero finite stable part into zero stable part. The missing compact-free nonzero stable class and non-RT-fixed witness remain the stated gate.'),
'E:REVLOC:D.3.2':('direct reversible-localizer classification','Failure of reversibility for W_infinity does not construct an intermediate localizer between the two specified reversible endpoints and gives no cardinality bound.'),
'E:DER_LOCALIZERS:A3.decision':('direct reversible-localizer classification','The counterexample does not supply the required compact-free stable part plus non-RT-fixed separator. The reported infinite-loop/H-space reduction needs its fixed definitions and proof, which the summary does not contain.'),
'E:DER_LOCALIZERS:A4.equality':('direct reversible-localizer classification','The W_infinity counterexample says nothing decisive about BC2-nullity for the specified primary sphere-null H-spaces. No equality or inequality follows for the two designated localizers from that counterexample alone.'),
'E:RESIDUE:I.7':('mixed reversible classification and bare-derivator realization','Its reversible classification clause belongs beside the four classification questions; its functorial bare-derivator realization clause is a separate enhancement/coherence problem. Neither is closed by removing a false W_infinity excision claim.'),
'E:GALOIS:G.6':('bare-derivator enhancement and coherence','Needs an actual functorial higher coefficient construction with coherent morphisms and Kan extensions. The reverse-excision correction adds no such construction.'),
'E:GALOIS:B.13':('bare-derivator enhancement and small generation','Needs a bounded generating family/witness theorem for the arbitrary bare derivator. A statement about forward or reverse excision is not an accessibility bound.'),
'E:GALOIS:E.11':('bare-derivator enhancement and coherence','Needs functorial higher coefficients and monodromy; ordinary localization or a repaired gluing statement does not supply coherence.'),
'E:CATHOT:G.17':('finite category homotopy-type classification','A finite acyclic noncontractible category supplies an example, not the requested intrinsic classification of all finite categories/monoids.'),
'E:PATHS:C.10':('pointed path coherence','Outstanding compatibility of all prescribed ind-stage reindexings and pairings has no stated reverse-excision premise in this record.'),
'E:PATHS:E.11':('infinite-fibre strict bifibration existence','Same infinite-fibre existence gate as BISITE B.21 and RESIDUE A.8. A finite gluing counterexample does not construct or exclude the requested infinite-fibre bifibration.'),
'E:PATHS:D.22':('rectification and finite tests','The requested intrinsic finite-shape criterion and removal of accessibility remain separate from the localizer reverse-excision distinction.'),
'E:BISITE:C.10':('higher relative recognition','Requires relative straightening/comma comparison; ordinary category gluing does not provide the higher theorem.'),
'E:BISITE:B.21':('infinite-fibre strict bifibration existence','Same gate as PATHS E.11 and RESIDUE A.8; the failure of one finite endpoint construction cannot be generalized to all infinite fibres.'),
'E:RESIDUE:G.3':('cosheaf recognition','Needs the comparison for all cosheaves, full faithfulness and universal recognition; no closure follows from the reverse-excision example.'),
'E:RESIDUE:E.6':('path localization and pointed coherence','Needs arbitrary-relative-category comparison and prescribed general pointed pairings. The bounded four-object result already reported does not cover that scope.'),
'E:RESIDUE:D.7':('homological fibration classification','The rational/all-functor and unbounded mod-prime boundary-image criteria remain distinct from the cube-axiom issue. Fixed-coefficient homology does satisfy reversible cover gluing, so W_infinity failure does not invalidate this framework.'),
'E:RESIDUE:J.2':('higher relative recognition','Needs compatible relative strictification on the full strict2-base; a correction in ordinary Cat is insufficient.'),
'E:RESIDUE:J.3':('higher relative recognition','Needs higher relative recognition for four universal pullback classes and lax-comma base change; the supplied theorem citations must be checked at those scopes.'),
'E:RESIDUE:A.8':('infinite-fibre strict bifibration existence','Same gate as PATHS E.11 and BISITE B.21; finite-fibre exclusion and general/infinite-fibre existence must stay separate.')}
rows=[]
for eid,d in records:
 group,reason=classification[eid]
 rows.append({'eid':eid,'title':d['title'],'inherited_open_step':d['open step'],'inherited_missing':d['missing'],'cluster':group,'effect_of_reverse_excision_correction':reason,'proposed_state':'Preserve the exact open gate; no closure demonstrated in this source-scope review.','underlying_source_locator':d.get('our statement',''),'primary_human_locator':'No exact human theorem locator established for the modern open question in this review. Historical axiom scope: Les Derivateurs XII ms75–80 and XVI ms16–18.','review_scope':'Read all20 AG open records; inspected full LIBRARY_UNITS statements/empty proof fields for the five directly or partly reversible records. Other classifications concern stated scope only, not a complete dependency audit.'})
with (out/'AG_OPEN_CLUSTER_MAP.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
(out/'AG_OPEN_CLUSTER_MAP.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print('records',len(rows))
