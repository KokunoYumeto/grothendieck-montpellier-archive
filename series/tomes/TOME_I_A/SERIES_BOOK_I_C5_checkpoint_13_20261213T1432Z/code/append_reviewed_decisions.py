#!/usr/bin/env python3
"""Append this specifically reviewed batch; never auto-certify other rows.

The root read the recorded reconstructions/comparisons and accepted these scopes.
This is a ledger operation, not a proof verifier. No printed entry is manufactured.
"""
from pathlib import Path
import csv,datetime,hashlib,json
R=Path(__file__).resolve().parents[1]; D=R/'records'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; worker'
def read(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def write(p,fs,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fs,delimiter='\t'); w.writeheader(); w.writerows(rows)
fs,old=read(D/'ADJUDICATIONS.tsv'); prior={x['row_id']:x for x in old}; new=[]
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
def add(rid,cluster,status,scope,relation,proof,review,credit,human,pending):
 if rid in prior: return
 x=dict(row_id=rid,cluster=cluster,mathematical_status=status,checked_scope=scope,relation_to_input=relation,proof_record=proof,comparison_record=review,credited_to=credit,human_source_placement=human,remaining_admission_work=pending,who=WHO,human_expert_review='none recorded',formal_certificate='none',printed_label='not printed',recorded_at=stamp,event_id='CURRENT:'+hashlib.sha256(rid.encode()).hexdigest()[:16],proof_sha256=hashlib.sha256((R/proof).read_bytes()).hexdigest(),comparison_sha256=hashlib.sha256((R/review).read_bytes()).hexdigest())
 new.append(x)
for name,sha in {'EGA_LIFTING_REPROOF.md':'6c56f81e2eb02e4800f47f10395504a8e41ebc597aeb7b1f4033a47af1ef94be','DIVIDED_POWERS_ROOT_REPROOF.md':'6a4f46cb463e8723ff62583c1979bddaa26e2af1d15d673200e5d614513782bb','NETWORKS_SOURCES_REPROOF.md':'345ce86a1ba7f20107a816bcb869146a53f9dbc87b61a46606020935fbeeda87','INTEGER_TENSOR_ROOT_REPROOF.md':'57d0e578ce33dc1e7d962bb91355c4fef6a6c64446374917e1e4d44e18002049'}.items():
 assert hashlib.sha256((D/'independent'/name).read_bytes()).hexdigest()==sha,name
# The reviewer reconciled these sixteen exact statements and the relevant version region.
_,ega=read(D/'independent/EGA_LIFTING_ENTRY_VERDICTS.tsv')
for x in ega:
 status=x['editorial_status_recommendation']
 if x['source_label']=='SA23-D-4': status='known, cited'
 add(x['row_id'],'EGA lifting: '+x['scope_checked'],status,x['scope_checked']+'; exact hypotheses and version boundaries in EGA_LIFTING_COMPARISON.md.',x['comparison_kind']+'; '+x['source_statement_locator'],'records/independent/EGA_LIFTING_REPROOF.md','records/independent/EGA_LIFTING_COMPARISON.md',x['attribution']+'; current proof verification by '+WHO,'EGA 0_IV 19.3.12 pp.85–86; IV4 erratum8 p.347; Deligne cote23 scan060; Bergman Definition1/Lemma3 pp.750–752, at the exact respective scopes in the comparison.','The '+x['scope_checked']+' has its current verdict. Chapter placement, final wording and whole-volume source admission remain pending; original check events remain separate.')
# Eight current network-paper entries; no decision on the older beeb... source.
network={
 'theorem-network-reconstruction':r'For locally Noetherian sources, or reduced sources with locally Noetherian topology, specialization-compatible local-ring networks arise uniquely from morphisms exactly when locally contained in a finite union of target affine opens.',
 'theorem-network-source':r'For sources with locally Noetherian topology, affine-line realization on every open, section reconstruction from the local-ring diagram, and arbitrary-target reconstruction under the finite-affine-image condition are equivalent; the specified finite-prime detection condition suffices.',
 'lemma-network-automatic-continuity':r'A specialization-compatible network from a source with locally Noetherian topology whose image is locally contained in finitely many target affine opens has continuous point map.',
 'lemma-network-affine-target':r'On a locally Noetherian source, or a reduced source with locally Noetherian topology, an affine-target network reconstructs a unique scheme morphism by compatible germ reconstruction.',
 'proposition-network-faithfulness':r'Two scheme morphisms with identical point maps and identical maps on every local ring are equal.',
 'theorem-network-failure':r'The explicitly glued infinitely many extra origins give a specialization-compatible local-ring network with noncontinuous point map, showing that the finite-affine-image hypothesis cannot be omitted.',
 'theorem-network-uniqueness-failure':r'The displayed doubled-origin maps show that equality only at generic points does not determine a morphism; the separate local-map example preserves the distinction between point maps and local-ring maps.',
 'example-network-skyscrapers':r'The direct-sum square-zero skyscraper construction has locally Noetherian underlying topology and compatible local nilpotent germs not arising from a global section; reducedness cannot simply be omitted.'}
for label,scope in network.items():
 add('PAPER:48599e97114e:'+label,'network: '+label,'proved',scope,'Current statement individually compared in NETWORK_ENTRY_CHECKS.tsv; root targeted review of the frozen reconstruction and source comparison recorded.','records/independent/NETWORKS_SOURCES_REPROOF.md','records/independent/NETWORKS_SOURCE_COMPARISON.md','ours: preceding network manuscript, GPT-6 Astra (OpenAI), ChatGPT Pro mode; current reconstruction and targeted checks','Ferrand Proposition3, cote42 scans002–007, Hua §32 and the exact Stacks passages listed in NETWORKS_SOURCE_COMPARISON.md; no blanket attribution of all arbitrary-target results.','The current '+label+' is checked; older source variants and final chapter admission remain separate obligations.')
# Absolute topos comparison and its seven separately inspected current dependencies.
pd={
 'theorem-pd-absolute-topos':r'For a Quillen-quasiregular ideal in a ring object of any Grothendieck topos, the canonical graded divided-power comparison is an isomorphism, and every graded weight is flat over the quotient ring.',
 'proposition-pd-foundations':r'The absolute envelope quotient, degree-one identification and canonical surjective graded comparison hold for every ring-object ideal, with the finite PD-monomial construction specified in the source.',
 'theorem-pd-ordinary-known':r'For an ordinary Quillen-quasiregular ideal, the canonical map from the divided-power algebra on the conormal module to the PD-associated graded is an isomorphism.',
 'lemma-pd-inverse-tor':r'Geometric inverse image, with its inverse-image coefficient ring, preserves flatness, Tor and the canonical exterior-to-Tor map including the specified degree-one map and graded multiplication.',
 'lemma-pd-inverse-envelope':r'Geometric inverse image preserves the absolute PD envelope, the free graded PD algebra, the PD filtration and the canonical graded comparison.',
 'lemma-pd-boolean-interpretation':r'The pointed-sheaf Boolean-name equivalence used in the proof identifies rings, modules, tensor products, flatness on all Boolean parts, Tor, PD envelopes and their canonical comparison, using set-sized names and locally finite expressions.',
 'proposition-pd-graded-flatness':r'Every weight of the divided-power algebra on a flat module is flat in an arbitrary Grothendieck topos; under absolute comparison the same holds for every PD-graded piece.'}
for label,scope in pd.items():
 known=label=='theorem-pd-ordinary-known'
 add('PAPER:193766ed5452:'+label,'divided powers: '+label,'known, cited' if known else 'proved',scope,'Current statement and complete source proof audited in PD_ABSOLUTE_ENTRY_CHECKS.tsv; no automatic transfer to historical paper variants.','records/independent/PD_ABSOLUTE_TOPOS_SOURCES_REVIEW.md','records/independent/PD_ABSOLUTE_TOPOS_SOURCES_REVIEW.md','Mao Proposition3.98 and Quillen Theorem10.3' if known else 'Classical PD constructions and the preceding AI topos proof, with exact human inputs and current source-aware verification by '+WHO,'Mao §3.5/Proposition3.98, Quillen Definition8.4/Theorem10.3, Barr Theorem4.1, and the exact Boolean and Stacks inputs in PD_ABSOLUTE_TOPOS_SOURCES_REVIEW.md.','The '+label+' scope is source-aware checked, not a fresh blinded proof. Printed proof, final attribution and volume-wide admission remain pending.')
add('E:VOL_III_D_SCHEMES_papers:theorem-pd-absolute-topos','absolute PD comparison','proved',pd['theorem-pd-absolute-topos'],'Exact indexed proposition read; its statement agrees with the current proposition.','records/independent/PD_ABSOLUTE_TOPOS_SOURCES_REVIEW.md','records/independent/PD_ABSOLUTE_TOPOS_SOURCES_REVIEW.md','Mao and Quillen for the ordinary theorem; preceding AI proof for the arbitrary-topos transfer, checked in this run','The precise human inputs and corrected Barr bibliographic identity are recorded in the topos review.','The arbitrary-topos canonical-map statement and flatness are checked; the volume provenance gate and printed admission remain pending.')
finite=r'For an F_p-algebra with a Koszul-regular ideal generated by r elements, let N=r(p-1). Injectivity of the relative PD graded map in degrees 1 through N is equivalent to agreement of all prescribed base operations in the absolute envelope and to an isomorphism of PD pairs. The same holds in any Grothendieck topos with locally at most r such generators.'
sharp=r'For every prime p and 1<=d_i<p, the square-zero coefficient family T=F_p[e,z]/(e,z)^2, w=product x_i^{d_i}, H=w(e,z), has a PD structure nilpotent in weight p+1 and relative graded quotient Gamma_T(x_i)/(zw). Its exact residue-pattern coefficients lose injectivity first in weight sum d_i; choosing every d_i=p-1 proves optimality of r(p-1), even with the stated Noetherian, flat-base and ordinary-regular hypotheses.'
for label,scope in [('theorem-pd-finite-detection',finite),('theorem-pd-sharpness',sharp)]:
 for prefix in ['E:VOL_III_D_SCHEMES_papers:','PAPER:193766ed5452:']:
  add(prefix+label,'PD finite compatibility' if label.endswith('detection') else 'PD sharpness','proved',scope,'Exact indexed and current statements read. Ordinary reconstruction and independent review, together with the separately checked arbitrary-topos absolute comparison, cover the full statement.','records/independent/DIVIDED_POWERS_ROOT_REPROOF.md','records/independent/DIVIDED_POWERS_INVENTORY_REVIEW.md','ours: preceding divided-powers manuscript, GPT-6 Astra (OpenAI), ChatGPT Pro mode; current independent reconstruction and source-aware checks','Mao, Quillen and classical PD identities at the exact locators inspected in the two PD reviews; Boolean localization handled by PD_ABSOLUTE_TOPOS_SOURCES_REVIEW.md.','Full '+label+' scope is checked. The canonical finite-piece proof and the topos dependency will be integrated only after final source placement; other relative-envelope assertions are not silently certified.')
# Two tensor statements, current paper plus the reconciled required-index versions.
for label,scope in [('theorem-relative-flat-overring',r'For an injective ring epimorphism R→S embedding into an R-flat algebra, a flat relative polynomial module B has S tensor_R B ≅ S[X]; the specified product-injection condition gives the unique compatible biring.'),('thm-epi-integer-valued',r'For an injective ring epimorphism R→S and a flat relative polynomial module B, either Mittag–Leffler B or finite generation of every degree-bounded evaluation module gives the coefficient isomorphism, all finite-arity tensor comparisons and the unique compatible ordinary-composition plethory; the Noetherian-base and projective-module special cases follow.')]:
 for prefix in ['E:VOL_III_D_SCHEMES_papers:','PAPER:6ba9f71f11ac:']:
  add(prefix+label,'relative integer polynomials: '+label,'proved',scope,'Exact indexed and current statements read. For thm-epi-integer-valued, the indexed Noetherian version follows from the checked finite-evaluation version; the older proof is not relabelled freshly checked.','records/independent/INTEGER_TENSOR_ROOT_REPROOF.md','records/independent/INTEGER_TENSOR_SOURCE_REVIEW.md','Hua Theorem35.6 for the stated free epimorphism co-operation case; Elliott for the domain biring/plethory criteria; preceding AI manuscript for the broader proof, checked in this run','Hua hexagon:2611.00125v3 §35 pp.172–178, especially Theorem35.6; Elliott 2010 Theorem4/Proposition13; Borger–Wieland §1.1–1.8; Stacks059M/04VN.','The '+label+' theorem is checked at the recorded scope. The general scalar step is source-aware verification; only the explicitly frozen parts are independent reconstruction. Full provenance admission and typeset proof remain pending.')
fi,inventory=read(R/'INVENTORY.tsv'); lookup={x['row_id']:x for x in inventory}
for d in new:
 assert d['row_id'] in lookup,d['row_id']
 x=lookup[d['row_id']]; assert not x['statement'] and x['printed_label']=='not printed'
 assert not x['status'],(x['row_id'],x['status'])
 x.update(status=d['mathematical_status'],credited_to=d['credited_to'],reason=d['remaining_admission_work'])
 x['checks']+=' Current run: '+d['event_id']+' in records/ADJUDICATIONS.tsv; scope, sources, exposure and hashes recorded there.'
write(R/'INVENTORY.tsv',fi,inventory)
fw,states=read(D/'WORK_STATE.tsv'); changes={x['row_id']:x for x in new}
for x in states:
 if x['row_id'] in changes:
  d=changes[x['row_id']]; x.update(workflow_state='mathematical verdict recorded; chapter admission pending',mathematical_status=d['mathematical_status'],current_run_mathematical_check=d['event_id'])
write(D/'WORK_STATE.tsv',fw,states); write(D/'ADJUDICATIONS.tsv',fs,old+new)
a=old+new; summary={'recorded_at':stamp,'inventory_rows_with_verdict':len(a),'proved':sum(x['mathematical_status']=='proved' for x in a),'known_cited':sum(x['mathematical_status']=='known, cited' for x in a),'distinct_scope_clusters':len({x['cluster'] for x in a}),'printed_rows':0,'admitted_chapters':0,'human_provenance_census':'pending','human_expert_review':'none recorded','new_rows_in_this_batch':len(new),'count_note':'Row and cluster counts are accounting units, not a claim of that many distinct new theorems.'}
(D/'ADJUDICATION_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
