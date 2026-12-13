#!/usr/bin/env python3
"""Freeze the exact four root-reviewed scopes, including the corrected false bound."""
from pathlib import Path
import csv,datetime,hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'records';I=D/'independent'
out=D/'APPROVED_SA12_VERTICAL_FIBRATIONS_01.json';assert not out.exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
proof=I/'SA12_VERTICAL_FIBRATIONS_ROOT_REVIEW.md'
comparison=I/'SA12_VERTICAL_FIBRATIONS_REFEREE_POWER_SERIES_WORKER.md'
refreceipt=I/'SA12_VERTICAL_FIBRATIONS_REFEREE_POWER_SERIES_WORKER.receipt.json'
assert refreceipt.exists(), 'Wait for the actual final referee freeze'
assert sha(proof)=='40402d57fa5c96551e33526941b6415f81afd6ef38929f6e705c187003388250'
credit=D/'HUMAN_SA12_SUPPLEMENT_01_CREDITS.json'
old={x['eid']:x for x in json.loads(credit.read_text())}
specs=[
('vertical-fibration-exact','proved',r'For a smooth connected proper surface over an algebraically closed field, a proper curve fibration smooth with geometrically connected fibers over \(B^\circ\), and an open containing that good family and a smooth point above every missing base point: the sequence \(\pi_1(X_{\bar\eta})\to\pi_1(U)\to\pi_1(B)\to1\) is exact and \(\pi_1(U)\) has at most \(2g+2h\) generators.',
 'Exact stated scope retained. Proper homotopy is used only on the proper good family; retained sections remove missing inertia.'),
('vertical-fibration-multiplicity','proved',r'For the stated normal proper surface and flat geometrically reduced connected good curve family, an open containing the good family and meeting every fiber has finitely generated \(\pi_1\). Each full base-inertia image has order dividing the gcd of retained fiber multiplicities. Gcd one gives the exact sequence; a smooth generic fiber and multiplicity gcds prime to the characteristic give the stated bound \(2g+2h+r\).',
 'All qualitative and separately hypothesized numerical clauses retained. No prime-to-characteristic multiplicity restriction is imposed on qualitative finite generation. The inertia calculation is made on normalized base curves.'),
('surface-map-to-curve','proved',r'For a normal connected proper surface over an algebraically closed field admitting a nonconstant morphism to a proper curve, deleting any finite closed set leaves a scheme with finitely generated \(\pi_1\).',
 'Exact scope retained. Stein factorization and the curve-base field criterion give a geometrically integral generic fiber; no generic smoothness is inferred.'),
('vertical-fibration-models','false as stated, with the counterexample and the corrected statement',r'The normal birational-model paragraph, its surjection on \(\pi_1\), and numerical bounds are proved. The possibly nonnormal finite-normalization paragraph proves qualitative finite generation only. Its literal unchanged numerical-bound transfer is false: \(S=C\times\mathbf P^1\) for a nodal rational cubic has a connected étale double cover, although \(\widetilde S=\mathbf P^1\times\mathbf P^1\) satisfies the source bound zero. Corrected statement separates normal numerical descent from nonnormal qualitative finite generation.',
 'Literal unchanged-bound interpretation of the original same-conclusion wording is refuted; the true qualitative statement is preserved and proved. Historical wording and its variant hashes remain unchanged. No stronger counterexample to finite generation is claimed.')]
rows=[]
for suffix,status,scope,relation in specs:
    eid='E:RESEARCH_SA12:D:'+suffix;c=old[eid]['original_library_credit']
    inherited=f"{c['model']}; {c['run']}; source date {c['date']}. Full inherited human credits, original library/integration credit objects and {len(c.get('checks',[]))} original library check events remain in records/HUMAN_SA12_SUPPLEMENT_01_CREDITS.json at eid {eid}, the input-credit crosswalk and records/INPUT_CHECKS.tsv; none is replaced by this review."
    human='Alexander Grothendieck, SGA 1 IX.4.12 and IX.5.1–5.2; SGA 1 X.1.1–1.4 and X.2.6; Michèle Raynaud after Grothendieck notes, SGA 1 XIII.2.12; Kentaro Mitsui, Homotopy exact sequences and orbifolds (2015), Definition 4.9, Lemma 4.14 and Proposition 4.15; The Stacks Project Authors, exact tags and reader boundaries in the approved SA12 source map and referee receipt. Broader Grothendieck archive placement for the finite-puncture clause is retained at its exact prior locator.'
    rows.append({'row_id':eid,'cluster':'SA12-VERTICAL-'+suffix.upper(),'mathematical_status':status,'checked_scope':scope,
     'relation_to_input':relation,'proof_record':str(proof.relative_to(R)),'proof_sha256':sha(proof),
     'comparison_record':str(comparison.relative_to(R)),'comparison_sha256':sha(comparison),
     'credited_to':inherited+' Human inputs: '+human+' Current source-aware review: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root, with source comparison and numerical-scope diagnosis by /root/sources and adversarial referee/explicit affine verification by /root/power_series_isolated. This referee task began after its unrelated characteristic-zero reproof freeze.',
     'human_source_placement':'Individually approved placement in records/APPROVED_SA12_SUPPLEMENT_HUMAN_PLACEMENTS_01.json; exact human access tiers and limits remain in records/HUMAN_ENTRY_CENSUS.tsv. No AI source is human provenance.',
     'remaining_admission_work':'Whole-volume human provenance and chapter admission remain pending. This is source-aware mathematical review, not a new statement-only reconstruction. The numerical correction must be explicit in any eventual printed model-descent statement.',
     'individual_reason':relation+' Full proof, counterexample where applicable, source limits and adversarial comparison are bound by this batch receipt.'})
obj={'root_review_completed':True,'reviewed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'root':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'review_scope':'Complete root proof and complete source-aware referee report read; exact four target proof blocks previously read. Referee human-source readings remain attributed to that worker, not silently claimed as root readings.',
 'referee_receipt':str(refreceipt.relative_to(R)),'referee_receipt_sha256':sha(refreceipt),
 'preserved_credit_bundle':str(credit.relative_to(R)),'preserved_credit_bundle_sha256':sha(credit),
 'approved_rows':rows,'human_placement_changes':0,'printed_admission':False,
 'strict_progress_review_movement':False,
 'movement_reason':'All four source claims were inherited as proved. The numerical defect and corrected scope are recorded honestly but are not counted as movement of a previously open mathematical question.',
 'formal_certificate':'none','human_expert_review':'none recorded'}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'approved_rows':len(rows),'receipt_sha256':sha(out),'comparison_sha256':sha(comparison)}))
