#!/usr/bin/env python3
"""Prepare the concrete Chapter3 packet. Never mutate masters or apply it.

Use --out outside the tome for a provisional review. --final additionally
requires actual current build/layout receipts and writes exclusive new files.
The separate apply program remains unexecuted until explicit root approval.
"""
from __future__ import annotations
import argparse, collections, csv, hashlib, io, json, re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PREFIX='CH03_SCOPED_APPLICATION_'
BASE='records/CH03_CONSOLIDATED_'
MASTER=['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl']
ALLOWED={'place','printed_label','status','checks','credited_to','reason'}
SETTINGS='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override; no human review'
ANNEX='records/CH03_INDEX_TRANSFER_METHODS_EXPOSED_REVIEW_2026-12-05_RECEIPT.json'
OPEN_LABELS={'thm:ch03-surface-integral-degree','cor:ch03-surface-pg-zero-albanese','thm:ch03-surface-chow-relation','cor:ch03-surface-tate-consequences'}
RESTORE={'IDX-07923':'thm:special-bivariant-equivalence','ADD-952c685b03622ba6':'def:special-bivariant-system'}
SECONDARY={'IDX-02218':['prop:ch03-contraction-matrix','lem:ch03-modified-diagonal','prop:ch03-pairing-presentation','eq:ch03-orthogonal-determinant'],'IDX-05404':['prop:ch03-contraction-matrix'],'IDX-03059':['prop:ch03-contraction-matrix'],'IDX-03060':['prop:ch03-contraction-matrix']}

def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def load(n):return json.loads((ROOT/n).read_text())
def tab(n):
    with (ROOT/n).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def records(raw):
    s=raw.decode();lines=s.splitlines(keepends=True);r=csv.reader(io.StringIO(s,newline=''),delimiter='\t');fields=next(r);last=r.line_num;head=''.join(lines[:last]).encode();rows=[];chunks=[]
    for data in r:
        assert len(data)==len(fields);rows.append(dict(zip(fields,data)));chunks.append(''.join(lines[last:r.line_num]).encode());last=r.line_num
    assert head+b''.join(chunks)==raw
    return fields,rows,head,chunks
def encode(row,fields):
    s=io.StringIO(newline='');csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n').writerow(row);return s.getvalue().encode()
def tsv(rows,fields=None):
    fields=fields or list(dict.fromkeys(k for x in rows for k in x));s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);return s.getvalue().encode()
def receipt_hashes(paths):
    return {p:sha((ROOT/p).read_bytes()) for p in paths}
def checks_add(s,eventids,extra=None):
    try:x=json.loads(s)
    except ValueError:x={'retained_previous_checks':s}
    if not isinstance(x,dict):x={'retained_previous_checks':s}
    old=list(x.get('current_run_events',[]));x['current_run_events']=old+[e for e in eventids if e not in old]
    if extra:x.update(extra)
    return canonical(x)
def input_graph(start='TOME.tex'):
    out=[]
    def rec(n):
        p=ROOT/n
        if p in out:return
        out.append(p)
        for n in re.findall(r'\\(?:input|include)\{([^}]+)\}',re.sub(r'(?m)^\s*%.*$','',p.read_text())):
            q=ROOT/(n if n.endswith('.tex') else n+'.tex')
            if q.exists():rec(q.relative_to(ROOT))
    rec(start);return out

def make_events(known_receipts):
    specs=[
      ('ks-supplement','Full saturation/form/amplification declarations','/root/blind_ks_final','saved auxiliary derivation and primary comparison','Both complete saturation proofs, full multiplicities, real-even/odd and CM cases, and arbitrary-form Hodge-module transport are retained; actual initial cycle existence is not proved.',['records/CH03_BLIND_KS_SUPPLEMENT_CHECK.json']),
      ('ks-root','Full saturation/form declarations','/root','exposed root comparison','Root comparison is exposure-aware: the earlier worker derivation/high-level volume notice preceded it. It is not a new strict blind proof.',['records/CH03_BLIND_KS_SUPPLEMENT_ROOT_COMPARISON.json']),
      ('ks-controls','Full saturation finite mechanisms','/root/blind_ks_final; root rerun','exact finite controls; same-program root rerun','16positive/11negative finite mechanism controls; root reruns the same code. Neither result is an all-dimensional proof or an independent second program.',['records/CH03_BLIND_KS_NEW_METHOD_CONTROLS.json','records/CH03_BLIND_KS_NEW_METHOD_CONTROLS_ROOT_RERUN.json']),
      ('geometry','Cover, constancy, Hilbert-Baire and full-target transport','/root/blind_ks_final','saved geometric addendum and integration comparison','Five original geometric proofs and the sixth prescribed-target deduction are retained; actual very-general input in each polarized component remains a premise. Parent pure-projector steering and production exposure are disclosed.',['records/CH03_BLIND_KS_COVER_SPREAD_ADDENDUM.json','records/CH03_BLIND_KS_GEOMETRIC_INTEGRATION.json','records/CH03_BLIND_KS_GEOMETRIC_INTEGRATION_EXPOSURE.json']),
      ('geometry-root','Cover and global full-class specialization','/root','exposed root reading','Complete914-line addendum read; no strict blind label for the exposed root review.',['records/CH03_KS_COVER_SPREAD_ROOT_REVIEW.json']),
      ('ks-primary','Exact Clifford/Zarhin/Rizov/Varesco prerequisites','Original readers named in each receipt','bounded primary reading import','Each exact source/edition/statement and reading limit is retained. Exercises and similarity-only scope are not promoted to full general proofs.',['records/CH03_BLIND_KS_PRIMARY_IMPORTS.json','records/CH03_BLIND_KS_CLIFFORD_PRIMARY_LOCATORS.json','records/CH03_KS_ADDITIONAL_ROOT_PRIMARY_READINGS.json']),
      ('trace','prop:ch03-balanced-trace-counterexample','/root and exposed comparison worker','exposed bounded counterexample check','The quintic construction disproves the general selected-point inference from balanced trace. pg=4; no pg=0 counterexample or entire-paper verdict.',['records/CH03_GULETSKII_CASE1_ROOT_COMPARISON.json','records/derivations/ch03_bloch_second_blind_guletskii_case1_final_manifest.json']),
      ('positivity','prop:ch03-ks-geometric-cover, holomorphic positivity step','/root','bounded primary opening and short classical deduction','Exact Demailly norm/volume/closedness input;371 Gram entries and2 negatives. No general Hodge–Riemann theorem attributed to these passages and no blind reset.',['records/CH03_HOLOMORPHIC_POSITIVITY_PRIMARY_ROOT.json','records/CH03_HOLOMORPHIC_POSITIVITY_EXACT_CONTROLS.json']),
      ('marked-output','Marked two-output recursion and formal coefficient','/root; local independent auxiliary author','separate local derivation followed by exposed comparison','The stipulated structural-projection/named-class two-output recursion is locally closed. No general output-map or arbitrary-bundle extension and no main-theorem reproof.',['records/CH03_MARKED_UNIVERSALITY_ROOT_COMPARISON.json']),
      ('obstruction','Actual determinant/fixed/relative obstruction morphisms','/root; local auxiliary author','separate local reconstruction and bounded primary applicability audit','The actual family maps, arbitrary-base rank-one factorization, fixed morphism and compatible relative triangle are accepted at the recorded finite-presentation/base-flat scope, not as a global theorem proof.',['records/CH03_BLIND_SURFACE_OBSTRUCTION_ROOT_READ.json','records/CH03_BLIND_SURFACE_PRIMARY_AUDIT_ROOT_READ.json']),
      ('family-methods','Actual family determinant/cofactor/dual-Ext variants','/root/blind_surface_final; exposed root comparison','additional local proof-method integration','Three further methods inserted, zero original mathematical proof lines deleted; no new successful strict main reproof.',['records/CH03_SURFACE_FAMILY_METHOD_INTEGRATION_RECEIPT_2026-12-05.json','records/CH03_ROOT_CONSOLIDATION_ANNEX_REVIEW_POST14.json']),
      ('global-precomparison','Global degree/Albanese proposed argument','/root/blind_surface_final','incomplete precomparison attempt','306-line first freeze stopped at total coefficient nonvanishing. Subsequent exposed success does not retroactively close this independent attempt.',['records/derivations/ch03_surface_global_reduction_precomparison_exposure_receipt_2026-12-05.json']),
      ('global-exposed','Global degree/Albanese proposed argument','/root; exposed global-audit author','exposed candidate comparison','No surviving error identified under the stated local inputs; this is not a successful independent statement-only main-theorem proof.',['records/CH03_SURFACE_GLOBAL_CANDIDATE_ROOT_COMPARISON.json']),
      ('second-unsuccessful','Integral degree/Albanese main statements','/root/blind_bloch_second','unsuccessful strict statement-only attempt import','No proof or counterexample of the two main statements obtained. Exact actor, chronology and primary access are retained from the unmodified receipts.',['records/derivations/ch03_bloch_second_blind_final_manifest.json','records/derivations/ch03_bloch_second_blind_exposure_receipt.json']),
      ('third-unsuccessful','Integral degree/Albanese main statements','/root/blind_surface_third','unsuccessful strict statement-only attempt import','Frozen at21:30:30 before candidate exposure: no proof/counterexample. Homologically trivial identity projector needs nilpotence/vanishing; the fiber-kernel reduction also remains incomplete. These are gaps in this attempt, not identified candidate defects.',['records/derivations/ch03_surface_third_blind_final_hash_receipt_2026-12-05.json']),
      ('third-exposed','Four exact interfaces of the earlier7482bff8 candidate','/root/blind_surface_third','bounded exposed local audit','No concrete failed algebraic inference found in the four inspected interfaces. External length-two middle calculation, newer family-method text and final motive consequences were not audited in this pass. Earlier strict failure unchanged.',['records/derivations/ch03_surface_third_exposed_final_manifest_2026-12-05.json']),
      ('annex-review','139 INDEX,72 TRANSFER,35 METHODS rows','/root/blind_surface_final','exposed documentary scope/identity/exposure review','All distinct available strings, factored reasons and methods read at recorded limits; eight4000-character truncations remain unavailable. This is not a new mathematical reproof.',[ANNEX]),
      ('known-receipt-index','Post14 bounded known-source atom occurrences','Original primary readers/settings in the linked receipts; documentary match by /root/inventory/known_delta_matches','documentary import of existing bounded source receipts, not fresh reading','29 bounded-input component candidates, one source correction and one challenged assertion are kept distinct. Reuse/refinement is not novelty and an opened source key is not a proof of its project application.',known_receipts),
      ('pending-placement','Four OPEN global proposals and15 retained local declarations','/root','scope-preserving source placement and proof-preservation record','All19 mathematical proof bodies retained at the recorded snapshot; four global proposals remain OPEN. This editorial placement is not chapter or main-theorem admission.',['records/CH03_PENDING_SURFACE_ARGUMENT_INTEGRATION.json','records/CH03_PENDING_FINDINGS_AND_DELTA_ROOT_REVIEW.json'])]
    rows=[]
    for suffix,target,who,kind,outcome,paths in specs:
        rows.append({'event_id':'TOME-II-B-CH03-POST14-'+suffix,'statement_id':target,'date':'2026-12-05','who':who+'; '+SETTINGS,'type':kind,'outcome':outcome,'record':';'.join(paths),'provenance':canonical({'actual_receipt_hashes':receipt_hashes(paths),'chronology':'Use actual original times and exposure in each preserved receipt; packet creation is not a first-reading time.','new_primary_reading_by_packet_preparer':False,'new_independent_mathematical_check':False,'human_review':False,'main_global_proposals_remain_open':True}),'source_ids':target})
    return rows

def main():
    if not __debug__:raise RuntimeError('Optimized Python is forbidden: preparation guards must remain enabled.')
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--final',action='store_true');ap.add_argument('--build-report');ap.add_argument('--visual-review');ap.add_argument('--checker-log');ns=ap.parse_args()
    outdir=ns.out.resolve();assert not (outdir/(PREFIX+'MANIFEST.json')).exists(),'never overwrite a prior packet; every additional output is also checked exclusively below'
    raw={n:(ROOT/n).read_bytes() for n in MASTER};baseline={n:sha(b) for n,b in raw.items()}
    f,old,head,chunks=records(raw['INVENTORY.tsv']);oldby={x['row_id']:x for x in old}
    original_am=[json.loads(l) for l in (ROOT/(BASE+'AMENDMENTS_PROPOSED.jsonl')).read_text().splitlines() if l.strip()]
    changes={x['row_id']:{**oldby[x['row_id']],**x['set']} for x in original_am}
    new=tab(BASE+'ADDITIONS_PROPOSED.tsv');newby={x['row_id']:x for x in new}
    reasonrows=tab('records/CH03_POST_CP14_DELTA_MASTER_REASON_APPLICATION_PROPOSALS.tsv')
    for r in reasonrows:
        x=changes.get(r['row_id']) or newby[r['row_id']]
        x['reason']=r['proposed_current_reason'];x['status']=r['proposed_current_status']
    # Exact current labels in sources; final page joins use the separate aux.
    paths=input_graph();sourcehashes={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in paths}
    labels={lab:str(p.relative_to(ROOT)) for p in paths for lab in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
    auxtext=(ROOT/'TOME.aux').read_text();aux={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',auxtext)}
    review=load(ANNEX)
    for r in review['chapter1_label_restorations']:
        rid=r['occurrence_id'];assert sha(oldby[rid]['statement'].encode())==r['statement_sha256'];assert oldby[rid]['source_id']==r['source_id'];assert oldby[rid]['printed_label']==RESTORE[rid]
        assert rid not in changes,'a new explicit restoration, not silent scope mutation, would be required'
    secondary_rows=[]
    for rid,labs in SECONDARY.items():
        assert rid in changes;assert all(l in labels for l in labs)
        note=('Exact witnessed secondary clauses: full ambient Poincare-dual contraction matrix/kernel at prop:ch03-contraction-matrix.'+
              (' The modified-diagonal degree4n clause is at lem:ch03-modified-diagonal; independent dimension relations remain at prop:ch03-pairing-presentation and eq:ch03-orthogonal-determinant.' if rid=='IDX-02218' else '')+
              ' Hua multiplication reduction remains an ungraded antecedent, not a complete realization-kernel theorem. Existing blank-heading, cancellation and truncation limits remain unchanged.')
        changes[rid]['reason']+=' '+note+' Exact exposed clause audit: '+ANNEX+'.'
        secondary_rows.append({'row_id':rid,'statement_sha256':sha(oldby[rid]['statement'].encode()),'primary_label_preserved':changes[rid]['printed_label'],'additional_scope_labels':';'.join(labs),'exact_scope_reason':note,'no_new_proof_event':True})
    atoms=load('records/CH03_POST14_KNOWN_MATCHES_RECEIPT.json')['assembly_annex']
    # Two explicitly reopened locator corrections, retained separately below.
    corrections=[]
    for a in atoms:
        if a['atom_id'] in {'CP14-ATOMIC:demailly-exterior-norm','CP14-ATOMIC:demailly-kahler-volume'}:
            before=a['exact_primary_locator'];a['exact_primary_locator']=('Demailly21June2012 author PDF, ChapterVI equation(5.1), p300: orthonormal exterior coefficient norm.' if 'exterior-norm' in a['atom_id'] else 'Demailly21June2012 author PDF, ChapterVI equation(4.2), p296: dV=omega^n/n!.')
            corrections.append({'atom_id':a['atom_id'],'frozen_locator':before,'correct_current_locator':a['exact_primary_locator'],'basis':'Root reopened exact296–297 and300–301; original26 combined scope was correct, the later component labels were swapped. Frozen matcher receipt retained.'})
    known_receipts=sorted({p for a in atoms for p in a['primary_receipt_paths'].split(';') if p})
    extra_events=make_events(known_receipts);event=lambda s:'TOME-II-B-CH03-POST14-'+s
    # New production declarations, including two unlabelled scope remarks.
    formal=tab('records/CH03_POST_CP14_DELTA_FORMAL_ENVIRONMENTS.tsv');formal_added=[]
    for e in formal:
        unlabel=e['printed_label']=='not separately labelled';label=e['earlier_related_labels'] if unlabel else e['printed_label']
        assert label in labels
        rid='CURR-CH03-'+sha((e['delta_item_id']+'|'+e['statement_sha256']).encode())[:16]
        ev=([event('ks-supplement'),event('ks-root'),event('ks-controls')] if 'saturation' in e['source_file'] else [event('geometry'),event('geometry-root')] if 'geometric' in e['source_file'] else [event('trace')])
        if unlabel:ev=[]
        if label=='prop:ch03-ks-geometric-cover':ev.append(event('positivity'))
        status=e['proposed_mathematical_disposition'].replace('; chapter admission pending','').replace('; no priority certification','; no literature priority claim')
        credited=('Classical representation theory, with the retained complete local calculation; no novelty claim' if ('classical representation' in status or 'known irreducibility' in status) else 'Current project proof; exact other-author inputs separately credited; no novelty/priority certification')
        if unlabel:credited='Explicit scope qualification attached to the preceding result; no separate theorem claim'
        x={'row_id':rid,'source':e['source_file'],'source_id':'CH03-POST14:'+e['delta_item_id']+':'+label,'kind':e['kind'],'statement':e['statement_tex'],'place':'Chapter3: exact post14 declaration or scope qualification','printed_label':label,'status':status,'checks':canonical({'current_run_events':ev,'exact_previous_receipts':json.loads(e['evidence']),'scope':'Grouped actual derivations/reviews imported at their recorded exposure; no extra per-row independent check is claimed.'}),'credited_to':credited,'reason':e['exact_scope']+' '+e['relation_limit']+' Methods: '+e['distinct_methods']+'. '+('This unlabelled remark is located immediately after the referenced result; no separate result label or number is invented.' if unlabel else '')+' Full original statement/evidence: records/CH03_POST_CP14_DELTA_FORMAL_ENVIRONMENTS.tsv#'+e['delta_item_id']+'.'}
        new.append(x);newby[rid]=x;formal_added.append({'delta_item_id':e['delta_item_id'],'new_row_id':rid,'label':label,'scope_remark':unlabel})
    known_rows=[]
    for a in atoms:
        if not a['new_inventory_row_needed']:continue
        targets=a['intended_actual_target_labels'];assert targets and all(l in labels for l in targets)
        status=('false in the stated generality; bounded quintic counterexample printed; no pg=0 counterexample or whole-paper verdict' if a['kind']=='challenged local assertion' else 'known source correction, cited at the exact opened scope' if a['kind']=='source correction' else 'known, cited at the exact bounded opened-primary scope')
        x={'row_id':a['proposed_inventory_destination'],'source':a['primary_receipt_paths'],'source_id':a['atom_id'],'kind':a['kind'],'statement':a['statement_and_hypotheses'],'place':'Chapter3: exact literature atom or corrected source assertion','printed_label':targets[0],'status':status,'checks':canonical({'current_run_events':[event('known-receipt-index')]+([event('trace')] if a['kind']=='challenged local assertion' else []),'recorded_primary_receipts':a['primary_receipt_hashes'],'new_primary_reading':False}),'credited_to':a['credited_to'],'reason':a['statement_and_hypotheses']+' Exact source: '+a['exact_primary_locator']+'. Reading limit: '+a['source_reading_limit']+' '+a['refinement_notice']+' Existing bundle component: '+a.get('matched_bundled_occurrence_destination','')+'. All current use labels: '+';'.join(targets)+'. Exact assembly history: records/CH03_POST14_KNOWN_MATCHES_RECEIPT.json#'+a['atom_id']+'.'}
        new.append(x);newby[x['row_id']]=x;known_rows.append(x)
    # Bounded Knudsen–Mumford input added after the26-scope snapshot.
    km=tab('records/CH03_POST_CP14_DELTA_BIBLIOGRAPHY_STATUS_DELTA.tsv')[0]
    kmrid='LIT-CH03-'+sha(b'CH03-POST14:knudsen-mumford-determinant-comparison')[:16]
    kmrow={'row_id':kmrid,'source':km['receipt'],'source_id':'CH03-POST14:knudsen-mumford-determinant-comparison','kind':'known-result literature atom','statement':'The determinant functor and its comparison/homotopy compatibility on finite complexes at the bounded Knudsen–Mumford1976 Definition1, Theorem1 statement, Lemma1 and Proposition2 scope. The arbitrary-family loop/cofactor extension is a separate current deduction.','place':'Chapter3: bounded determinant-functor prerequisite','printed_label':'lem:ch03-surface-arrow','status':'known, cited at the recorded bounded primary pages; no full determinant-theorem proof audit','checks':canonical({'current_run_events':[event('family-methods')],'exact_primary_receipt':km['receipt'],'new_primary_opening':False}),'credited_to':'Knudsen and Mumford (1976); actual-family extension is current project work','reason':km['proposed_note_field']+' Used in the retained actual-family determinant/cofactor proof methods; it does not establish a global surface theorem. Bibliography key CH03-BlochKnudsenMumford1976 is now integrated.'}
    new.append(kmrow);newby[kmrid]=kmrow
    # The19 old candidate additions are now individually placed, without
    # rewriting their original source statement fields or failed-check history.
    follow=tab('records/CH03_GLOBAL_PENDING_FOLLOWON_FORMAL_PROPOSALS.tsv');global_open_ids=[]
    for e in follow:
        ids=e['exact_prior_inventory_destinations'].split(';');assert len(ids)==1;rid=ids[0];x=newby[rid];label=e['label'];assert label in labels
        x['printed_label']=label;x['place']='Chapter3: Proposed surface argument; verification status stated individually'
        x['status']=e['proposed_mathematical_status'].replace('Locally checked construction','proved local construction').replace('Locally checked marked-output/formal-graph consequence','proved local marked-output/formal-graph consequence').replace('Locally checked at','proved locally at')
        x['reason']='Original exact source statement: '+x['statement']+' Current disposition: '+x['status']+' Scope: '+e['scope_limit']+' All earlier source/check/ownership fields and methods remain in the frozen consolidation and full prior proposal. Proof anchor: '+e['proof_anchor']+'. The final wrapper/layout changes have their own later receipts.'
        events=[event('pending-placement'),event('global-precomparison'),event('global-exposed'),event('second-unsuccessful'),event('third-unsuccessful'),event('third-exposed')]
        if label in {'lem:ch03-surface-arrow','lem:ch03-surface-trace-surjectivity','prop:ch03-surface-quot-theory','lem:ch03-surface-fixed-map','lem:ch03-surface-rank-one-family','lem:ch03-surface-point-obstruction','lem:ch03-surface-relative-pullback','lem:ch03-surface-low-excess'}:events.extend([event('obstruction'),event('family-methods')])
        if label in {'lem:ch03-surface-marked-recursion','prop:ch03-surface-chow-universality'}:events.append(event('marked-output'))
        x['checks']=checks_add(x['checks'],events,{'global_open_status_preserved':label in OPEN_LABELS,'scope':'Local checks and failed/exposed global attempts are distinguished; no failed attempt is converted into a pass.'})
        if label in OPEN_LABELS:global_open_ids.append(rid)
    prior_known={x['proposed_inventory_destination']:x for x in tab(BASE+'KNOWN_INPUTS.tsv')}
    for x in new:
        if x['row_id'] in prior_known and x['printed_label']=='not printed':
            k=prior_known[x['row_id']];targets=k['targets'].split(';');valid=[l for l in targets if l in labels];assert valid,(x['row_id'],targets)
            x['printed_label']=valid[0];x['place']='Chapter3: bounded known input in the retained proposed surface argument'
            x['status']='known, cited at the stated opened-primary scope; its use does not establish the OPEN global assertions'
            x['reason']='Known prerequisite: '+x['statement']+' Exact opened locator: '+k['exact_primary_locator']+'. Reading limit: '+k['reading_limit']+'. Now cited in the source-integrated proposed argument at '+';'.join(valid)+'. The original not-printed proposal and all source-reading limits are retained in the frozen consolidation; no global proof promotion.'
    # Three exact pg-zero IDEA master occurrences mix the proved local6/12
    # calculation with the newly printed OPEN global candidates.
    for x in changes.values():
        if x['source_id']=='B-SK:pg-zero-Quot':
            x['status']='Mixed scope: the stipulated local6/12 coefficient calculation is proved at its stated hypotheses; the integral degree, Albanese, complete global Chow-relation and dependent motivic assertions are OPEN in this tome. The full proposed argument is printed, with local checks and three unsuccessful strict main attempts retained.'
            x['reason']='Recorded idea: '+x['statement']+' '+x['status']+' Local label: prop:ch03-quot-middle-six-twelve; global proposed labels: '+';'.join(sorted(OPEN_LABELS))+'. The general pg=0 motive branch and the additional q=0 Tate/power/Hilbert branch remain distinct. All earlier reason and ownership annotations remain in the application history.'
            x['checks']=checks_add(x['checks'],[event('pending-placement'),event('second-unsuccessful'),event('third-unsuccessful'),event('global-exposed')])
    # Current source witness restrictions from the complete exposed annex.
    for r in review['INDEX_row_findings']:
        rid=r['occurrence_id']
        if rid in changes and r.get('source_witness_characters')==4000:
            changes[rid]['reason']+=' Source-witness limit: this embedded available field ends at exactly4000 characters; its missing continuation has not been reconstructed. Only the witnessed clauses receive the listed destinations.'
    # Root-reviewed current metadata refinements. Frozen proposal strings are
    # preserved in their original files and verbatim in this new delta annex.
    semantic_corrections=[]
    credit_exceptions={
      'lem:ch03-surface-nested':'Ellingsrud, Göttsche and Lehn, arXiv math/9904095v1 (19 April 1999), Lemma1.1 p5, Lemma2.1 p6, Proposition2.2 pp6–7 and exact sequences(3)–(6); the convention/sign correction is separately recorded; published2001 version not claimed opened',
      'rem:ch03-universal-cycle-proof-status':'Voisin (2026), Universally defined cycles I, author preprint p3 (qualification of the2015 Section5 route); Neguț, Oberdieck and Yin (2021), Theorems1.3–1.4, for the separately proved Hilbert-K3 replacement',
      'lem:ch03-ks-vector-multiplicity':'Fulton and Harris (1991), Lemma20.16 and (20.18), p306 (Clifford/spin input); ours (retained determinant-one sign-change multiplicity calculation)',
      'lem:ch03-ks-graded-orthogonal-covariants':'Fulton and Harris (1991), Theorem19.14, related orthogonal-invariant context only; ours (complete graded determinant-one sign/permutation calculation, not an asserted opened proof of that exercise)',
      'lem:ch03-ks-exterior-transitions':'Fulton and Harris (1991), equation(6.2) p77, Theorem6.3(4) p78 with proof pp84–86, and one-box Pieri(6.8)–(6.9) p79 (classical inputs); ours (retained boundary and unique wedge/contraction coefficient calculation)'
    }
    vague_prefixes=('Actual named authors/workers','Current proof workers','Current project proof','Classical representation theory, with the retained','Explicit scope qualification attached')
    mark_old='scheme-level equality-locus lemma proved for separated finite-type schemes with rational marks'
    mark_new='equality-locus lemma proved for separated finite-type schemes over a field with marks given by actual field-rational points'
    extension_note='The finite computation retains its own hypotheses. The separately checked fixed-exterior specialization, pointwise Chow retraction and rational-quadratic extension are at lem:ch03-k3-fixed-exterior-specialization, lem:ch03-pointwise-fourfold-retraction and thm:ch03-super-kummer-rational-extension, each at its printed hypotheses.'
    for x in list(changes.values())+new:
        before={k:x[k] for k in ('status','reason','credited_to')}
        x['status']=x['status'].replace('; proposal only, not admitted','')
        x['reason']=x['reason'].replace('; proposal only, not admitted','')
        if mark_old in x['status'] or mark_old in x['reason']:
            x['status']=x['status'].replace(mark_old,mark_new)
            x['reason']=x['reason'].replace(mark_old,mark_new)
            x['reason']+=' Current F003 scope clarification: compatible markings are actual field-rational points. This scheme equality does not assert a scheme-valued marking for an arbitrary rational degree-one Chow class.'
        label=x['printed_label']
        if label=='lem:ch03-ks-graded-orthogonal-covariants' and x['row_id'].startswith('CURR-CH03-'):
            x['status']='proved graded orthogonal covariant formula for the stated complex special-orthogonal representation of dimension at least3; complete determinant-one sign/permutation proof retained; the related classical source is cited without claiming its exercise proof was opened'
        if label=='lem:ch03-ks-exterior-transitions' and x['row_id'].startswith('CURR-CH03-'):
            x['status']='known irreducibility/Pieri input, cited; proved retained transition coefficient calculation for the stated product of general linear groups with full centers, including boundary degrees and relative dimension one'
        if label in credit_exceptions and x['credited_to'].startswith(vague_prefixes):
            x['credited_to']=credit_exceptions[label]
        elif x['credited_to'].startswith(vague_prefixes):
            x['credited_to']='ours'
        if label=='ex:ch03-incidence-divisor-square':
            x['status']=x['status'].replace('; finite generic correspondence statement only, full family/lattice extension remains pending','; finite generic correspondence computation proved; the distinct fixed-exterior, pointwise and rational-quadratic extensions are separately proved at their own hypotheses')
            x['reason']=x['reason'].replace('full family/lattice extension remains pending','the separate family/rational-quadratic extensions are now proved at their respective printed hypotheses')
            x['reason']+=' '+extension_note
        if x['row_id']==kmrid:
            x['credited_to']='Knudsen and Mumford (1976), Definition1, Theorem1 statement, Lemma1 and Proposition2, pp23–27 at the recorded bounded opening; ours (separate actual-family extension)'
        for field in before:
            if before[field]!=x[field]:
                semantic_corrections.append({'row_id':x['row_id'],'primary_label':label,'field':field,'previous_current_proposal_value':before[field],'correct_current_application_value':x[field],'basis':'Root exact preview review and explicit per-category instructions on2026-12-05; frozen original proposals remain byte-identical; no new mathematical proof event.'})
    assert all(not x['credited_to'].startswith(vague_prefixes) for x in list(changes.values())+new)
    assert all('; proposal only, not admitted' not in x['status'] for x in list(changes.values())+new)
    assert all(mark_old not in x['status'] and mark_old not in x['reason'] for x in list(changes.values())+new)
    baseevents=tab(BASE+'CHECK_EVENTS_PROPOSED.tsv');events=baseevents+extra_events
    ef,er,_,_=records(raw['CHECK_EVENTS.tsv']);eids={x['event_id'] for x in er};newids=[x['event_id'] for x in events]
    assert len(set(newids))==len(newids) and not(eids&set(newids))
    futureids=set(oldby)|{x['row_id'] for x in new};assert len(futureids)==len(old)+len(new)
    assert len({x['row_id'] for x in new})==len(new)
    all_eventids=eids|set(newids)
    for x in list(changes.values())+new:
        assert set(json.loads(x['checks']).get('current_run_events',[]))<=all_eventids,(x['row_id'],'unknown event')
        if x['printed_label']!='not printed':assert x['printed_label'] in labels,(x['row_id'],'unknown source label')
    future=[changes.get(x['row_id'],x) for x in old]+new
    freq=collections.Counter(x['reason'].strip() for x in future);assert '' not in freq and max(freq.values())<=3
    amendments=[]
    for rid,after in changes.items():
        before=oldby[rid];assert all(before[k]==after[k] for k in set(f)-ALLOWED)
        amendments.append({'row_id':rid,'before_record_sha256':sha(canonical(before).encode()),'before_record':before,'set':{k:after[k] for k in ALLOWED if after[k]!=before[k]},'scope_history':['records/CH03_CONSOLIDATED_RECEIPT.json','records/CH03_POST_CP14_DELTA_RECEIPT.json','records/CH03_GLOBAL_PENDING_FOLLOWON_RECEIPT.json',ANNEX],'operation':'proposed exact scoped placement; no execution'})
    # Exact aliases remain separate. Use only a primary label actually reviewed;
    # all additional labels remain in the scope annex.
    lk=lambda x:(x['eid'],x['tome'],x['label'])
    lf,lr,lh,lc=records(raw['LIBRARY_LINKS.tsv']);linkby={lk(x):x for x in lr};links={}
    assert len(linkby)==len(lr),'duplicate full backlink identity'
    for x in tab(BASE+'LIBRARY_BACKLINKS_PROPOSED.tsv'):
        lab=x['primary_proposed_label'];assert lab in labels
        if ns.final:assert lab in aux
        number,page=aux.get(lab,('pending final auxiliary','pending final auxiliary'))
        z={'eid':x['source_eid'],'library_number':x['proposed_backlink_number'],'tome':'TOME_II_B','label':lab,'theorem_number':number,'page':page}
        if lk(z) in links:assert links[lk(z)]==z
        links[lk(z)]=z
    linkrows=list(links.values())
    invbytes=head+b''.join(encode(changes[x['row_id']],f) if x['row_id'] in changes else c for x,c in zip(old,chunks))+b''.join(encode(x,f) for x in new)
    evbytes=raw['CHECK_EVENTS.tsv']+b''.join(encode(x,ef) for x in events)
    linkbytes=lh+b''.join(encode(links[lk(x)],lf) if lk(x) in links and links[lk(x)]!=x else c for x,c in zip(lr,lc))+b''.join(encode(x,lf) for x in linkrows if lk(x) not in linkby)
    buildgates={};ready=False
    if ns.final:
        assert ns.build_report and ns.visual_review
        report=load(ns.build_report);visual=load(ns.visual_review)
        for name in ['TOME','TOME_WITH_HIS_TEXT']:
            for key in ['horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references']:assert not report[name][key],(name,key)
            assert report[name]['auxiliary_bytes_stable'] is True
        # The final combined receipt records actual main/reader views
        # separately and pins their independent receipts and current PDFs.
        assert not visual['blocking_layout_defects']
        assert visual['build_report_sha256']==sha((ROOT/ns.build_report).read_bytes())
        for key,pdf in [('main','TOME.pdf'),('reader','TOME_WITH_HIS_TEXT.pdf')]:
            item=visual[key]
            assert sha((ROOT/pdf).read_bytes())==item['pdf_sha256']
            assert sha((ROOT/item['receipt']).read_bytes())==item['sha256']
            assert item['distinct_inspected_pages']>0
            assert item['physical_pages']==report[pdf[:-4]]['physical_pages']
        assert ns.checker_log==visual['mechanical_checker']['log']
        assert sha((ROOT/ns.checker_log).read_bytes())==visual['mechanical_checker']['sha256']
        assert visual['mechanical_checker']['result']=='complete'
        buildgates={'build_report':ns.build_report,'visual_review':ns.visual_review,'receipt_hashes':receipt_hashes([ns.build_report,ns.visual_review]+([ns.checker_log] if ns.checker_log else []))};ready=True
    for n in ['PREAMBLE.tex','TOME_references.bib','TOME.aux','TOME.bbl','TOME_WITH_HIS_TEXT.aux','TOME_WITH_HIS_TEXT.bbl']:
        if (ROOT/n).exists():sourcehashes[n]=sha((ROOT/n).read_bytes())
    if ns.final:
        for n in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf',ns.build_report,ns.visual_review]:sourcehashes[n]=sha((ROOT/n).read_bytes())
    counts={'baseline_inventory':len(old),'baseline_events':len(er),'frozen_amendments':len(original_am),'final_amendments':len(amendments),'frozen_additions':226,'current_metadata_field_corrections':len(semantic_corrections),'current_metadata_rows_refined':len({r['row_id'] for r in semantic_corrections}),'post14_formal_rows':len(formal_added),'post14_atomic_known_or_challenged_rows':len(known_rows),'later_knudsen_mumford_row':1,'total_additions':len(new),'future_inventory':len(future),'frozen_events':len(baseevents),'later_existing_receipt_imports':len(extra_events),'total_appended_events':len(events),'future_events':len(er)+len(events),'backlink_rows':len(linkrows),'global_open_rows':len(global_open_ids),'not_printed_after_rows':sum(x['printed_label']=='not printed' for x in list(changes.values())+new),'max_reason_reuse':max(freq.values())}
    outdir.mkdir(parents=True,exist_ok=True);payload={};writes={}
    def put(suffix,b):
        p=outdir/(PREFIX+suffix);assert not p.exists();writes[p]=b
        return {'path':str(p.relative_to(ROOT)) if ROOT in p.parents else str(p),'sha256':sha(b)}
    payload['amendments']=put('AMENDMENTS.jsonl',''.join(canonical(x)+'\n' for x in amendments).encode())
    payload['new_rows']=put('NEW_ROWS.tsv',tsv(new,f));payload['new_events']=put('NEW_EVENTS.tsv',tsv(events,ef));payload['library_links']=put('LIBRARY_LINKS.tsv',tsv(linkrows,lf))
    put('SECONDARY_JOINS.tsv',tsv(secondary_rows));put('KNOWN_LOCATOR_CORRECTIONS.tsv',tsv(corrections));put('POST14_FORMAL_DESTINATIONS.tsv',tsv(formal_added))
    put('RESTORED_EXISTING_LABELS.tsv',tsv([{'row_id':rid,'source_id':oldby[rid]['source_id'],'statement_sha256':sha(oldby[rid]['statement'].encode()),'primary_label':lab,'actual_master_mutation':'none; established Chapter1 placement already present and protected','checks_sha256_preserved':sha(oldby[rid]['checks'].encode()),'credit_preserved':oldby[rid]['credited_to'],'exact_review_receipt':ANNEX} for rid,lab in RESTORE.items()]))
    put('KNOWN_COMPONENTS.json',(json.dumps(atoms,ensure_ascii=False,indent=2)+'\n').encode())
    put('CURRENT_METADATA_CORRECTIONS.tsv',tsv(semantic_corrections))
    manifest={'created_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root/inventory; '+SETTINGS,'ready_for_exact_root_approval':ready,'preparation_only':True,'global_proposals_remain_open':True,'global_open_row_ids':global_open_ids,'restored_chapter1_primary_labels':RESTORE,'baseline_hashes':baseline,'protected_source_hashes':sourcehashes,'payloads':payload,'expected_after_hashes':{'INVENTORY.tsv':sha(invbytes),'CHECK_EVENTS.tsv':sha(evbytes),'LIBRARY_LINKS.tsv':sha(linkbytes)},'counts':counts,'supporting_annexes':{str(p.relative_to(ROOT)) if ROOT in p.parents else str(p):sha(b) for p,b in writes.items() if not any(z['path']==(str(p.relative_to(ROOT)) if ROOT in p.parents else str(p)) for z in payload.values())},'preparation_program_sha256':sha(Path(__file__).read_bytes()),'safe_apply_code_review':{'path':'records/CH03_SCOPED_APPLICATION_CODE_AUDIT_2026-12-05_HASH_RECEIPT.json','sha256':sha((ROOT/'records/CH03_SCOPED_APPLICATION_CODE_AUDIT_2026-12-05_HASH_RECEIPT.json').read_bytes())},'safe_apply_program':'code/apply_ch03_scoped_packet.py','safe_apply_program_sha256':sha((ROOT/'code/apply_ch03_scoped_packet.py').read_bytes()),'build_layout_gates':buildgates,'root_mathematical_review_receipts':receipt_hashes(['records/CH03_ROOT_CONSOLIDATION_ANNEX_REVIEW_POST14.json','records/CH03_PENDING_FINDINGS_AND_DELTA_ROOT_REVIEW.json','records/CH03_ROOT_FINAL_ANNEX_AND_THIRD_AUDIT_REVIEW.json','records/CH03_ROOT_FOLLOWON_AND_KNOWN_IDENTITY_REVIEW.json']),'semantic_metadata_corrections':'Exact before/after fields are in CH03_SCOPED_APPLICATION_CURRENT_METADATA_CORRECTIONS.tsv; original statement fields, frozen proposal strings and historical checks remain preserved.','source_ownership':'Every existing source/source_id/kind/statement is immutable; old reasons, checks and SOURCE002 annotations are stored as full before-records in append-only application history.','refinement_limit':'Known atom component rows refine exact source scopes and do not claim new mathematics or new source openings.','application_performed':False,'chapter_admission_performed':False}
    put('MANIFEST.json',(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode())
    assert all(sha((ROOT/n).read_bytes())==h for n,h in baseline.items())
    assert all(sha((ROOT/n).read_bytes())==h for n,h in sourcehashes.items()),'Source/build changed during preparation'
    for p,b in writes.items():
        with p.open('xb') as f0:f0.write(b)
    print(json.dumps({'manifest':str(outdir/(PREFIX+'MANIFEST.json')),'manifest_sha256':sha(writes[outdir/(PREFIX+'MANIFEST.json')]),'ready_for_approval':ready,'counts':counts},indent=2))

if __name__=='__main__':main()
