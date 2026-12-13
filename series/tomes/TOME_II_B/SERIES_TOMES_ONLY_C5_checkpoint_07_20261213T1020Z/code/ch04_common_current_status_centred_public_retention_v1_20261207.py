#!/usr/bin/env python3
"""Retain reviewed centred public revisions and report the actual common state."""
import csv
import datetime as dt
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import stat

BASE=Path('/workspace/scratch/5bf771930fc0')
ROOT=BASE/'TOME_II_B'
PUBLIC=BASE/'offline_exact_20261207/centred_surface_parameter_complete_reproof'
AUDIT=BASE/'offline_exact_20261207/centred_public_scope_audit'
REC=ROOT/'records/CH04_COMMON_CURRENT_STATUS_AND_CENTRED_PUBLIC_REVIEW_V1_20261207'
DOCS=['REPORT.md','TOME_PLAN.md','DECISIVE_STEPS.md','OPEN_DECISIONS.md',
      'records/HOW_THE_RUN_WORKED.md','TOME_II_B_checkpoint_27_out.md']


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def fp(path,mode=False):
    h=hashlib.sha256();n=0
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):
            h.update(b);n+=len(b)
    result={'bytes':n,'sha256':h.hexdigest()}
    if mode:result['mode']=stat.S_IMODE(path.stat().st_mode)
    return result


def require(path,row):
    assert fp(path)=={k:row[k] for k in ('bytes','sha256')},str(path)


def write(path,data):
    with path.open('x') as f:
        json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')


def check_packet(path,manifest_sha,expected_count):
    assert fp(path/'FROZEN_MANIFEST.json')['sha256']==manifest_sha
    manifest=json.loads((path/'FROZEN_MANIFEST.json').read_bytes())
    for row in manifest['files']:require(path/row['file'],row)
    for line in (path/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ',1)
        assert fp(path/name)['sha256']==digest
    files=sorted(p for p in path.iterdir() if p.is_file())
    assert len(files)==expected_count and all(stat.S_IMODE(p.stat().st_mode)==0o444 for p in files)
    return files


def main():
    assert not REC.exists()
    started=now()
    checker_path=ROOT/'records/CH04_COMMON_MARKINGS_FINAL_MECHANICAL_CHECK_V1_20261207/ACTUAL_CHECKER_RECEIPT.json'
    require(checker_path,{'bytes':7310,'sha256':'fa8b974b10fd0db8750e33e2d7b8c4c2a78ca78a0ec47bb3e7eff14d41f6ff15'})
    checker=json.loads(checker_path.read_bytes())
    assert checker['exit_code']==0 and checker['last_stdout_line']=='complete' and checker['all_protected_files_unchanged']
    for name,row in checker['protected_files_before_and_after'].items():
        assert fp(ROOT/name,True)==row
    v1=PUBLIC/'postfreeze_public_v1';v2=PUBLIC/'postfreeze_public_v2'
    groups=[('public_v1',v1,check_packet(v1,'02d57f24dd6b6dea2495f09c569696539095618998be1afa32338ad44e15b0c6',14)),
            ('public_v2',v2,check_packet(v2,'bd382bbde6927f6fcecce4d97be875191a08cd9fb6a2c4352062044612ca1ee6',10)),
            ('exposed_scope_audit',AUDIT,check_packet(AUDIT,'04b1812c1023658d685ed0e1f8ea794f19b5a4e098e121275de9e3cc806650c9',6))]
    require(AUDIT/'ACTUAL_FROZEN_MODE_READBACK_V1.json',{'bytes':1408,'sha256':'9387823c13a23f68a9b7492f8578a72747a1fda1bb335d85bc35363fde193901'})
    for row in json.loads((AUDIT/'ACTUAL_FROZEN_MODE_READBACK_V1.json').read_bytes())['actual_files']:
        require(AUDIT/row['file'],row)
        assert stat.S_IMODE((AUDIT/row['file']).stat().st_mode)==row['actual_frozen_mode']==0o444
    before_tex=(v1/'centred_surface_public_fragment.tex').read_text()
    after_tex=(v2/'centred_surface_public_fragment.tex').read_text()
    diff=''.join(difflib.unified_diff(before_tex.splitlines(keepends=True),after_tex.splitlines(keepends=True),
                  fromfile='postfreeze_public_v1/centred_surface_public_fragment.tex',
                  tofile='postfreeze_public_v2/centred_surface_public_fragment.tex'))
    assert diff==(v2/'public_v1_to_v2.diff').read_text()
    assert fp(v2/'centred_surface_public_fragment.tex')=={'bytes':16728,'sha256':'7bbd066850ddd2ce54916953c9616af3112252be09ff4c4c09cad4687c23d3e7'}
    assert (v1/'centred_surface_references.bib').read_bytes()==(v2/'centred_surface_references.bib').read_bytes()
    for row in json.loads((AUDIT/'SOURCE_BINDINGS.json').read_bytes())['files']:
        require(BASE/row['file'],row)
    first_acceptance=ROOT/'records/CH04_CENTRED_SURFACE_PARAMETER_COMPLETE_ROOT_REVIEW_V1_20261207/ROOT_MATHEMATICAL_ACCEPTANCE_V1.json'
    require(first_acceptance,{'bytes':9462,'sha256':'36ca508eff770d0733eb333d947871e8f6c98c59adbdb6fe014b62b5f275713d'})
    counts={}
    csv.field_size_limit(16*1024*1024)
    for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv']:
        with (ROOT/name).open(newline='') as f:counts[name]=sum(1 for _ in csv.DictReader(f,delimiter='\t'))
    assert counts=={'INVENTORY.tsv':9786,'CHECK_EVENTS.tsv':18962,'LITERATURE.tsv':241,'LIBRARY_LINKS.tsv':155}
    REC.mkdir()
    retained=[]
    for title,source,files in groups:
        target=REC/title;target.mkdir()
        for src in files:
            dst=target/src.name;shutil.copyfile(src,dst);dst.chmod(0o444);require(dst,fp(src))
            retained.append({'path':str(dst.relative_to(ROOT)),**fp(dst,True)})
    review={
        'status':'CENTRED_PUBLIC_V2_MATHEMATICAL_BINDING_ACCEPTED_INSTALLATION_PENDING',
        'actual_root_review_recorded_utc':now(),
        'first_complete_independent_acceptance':{'path':str(first_acceptance.relative_to(ROOT)),**fp(first_acceptance)},
        'root_read_scope':'Root read all372 V1 public lines in two bounded windows, the complete comparison/binding audit, bibliography, public exposure ledger and receipt, static findings and manifest. Root read the complete exposed scope audit and its ledger, then the complete six-hunk V2 diff, amendment record/metadata, exposure ledger and static findings. Exact diff regeneration binds V2 to those fully read unchanged portions.',
        'not_claimed_new_reading':'The incidental wrong-line inherited proof excerpt is retained as exposure evidence, not newly read as a prerequisite. Audit source bindings were byte-checked; no independent root reproof of every prerequisite is claimed by this public review.',
        'mathematical_disposition':'The centred-nef proof is accepted at the exact printed prerequisite scope after three local formulation corrections. Its full residual-sector, finite algebraic-root and primitive-signature arguments are complete.',
        'accepted_corrections':[
            'Multiplicativity and trace preservation belong to the ambient inclusion; its orthogonal algebraic projector is linear, not multiplicative on arbitrary full-cohomology products.',
            'Finite parameter fields are embedded in algebraically closed Q_ell coefficients before choosing their designated complex comparison.',
            'The separate conditional conclusion is for each coefficient prime covered by its ambient premise; the accepted abelian input supplies all primes ell different from p.',
        ],
        'independent_credit_scope':'The first complete derivation was frozen before comparison and remains unchanged. V1, the additional audit and V2 are exposed work; earlier incomplete parameter proofs keep their narrower recorded scope.',
        'distinct_methods':'The cubic normalization is explicitly identified with H²(H+a); the inherited proof already retains full residual complements. Other graph and square methods are not claimed independently reconstructed by the separate all-ample corollary.',
        'primary_reference':'Prendergast-Smith2012 Theorem4.3p256 and §1p244, opened primary text; nef positivity is a closure inference. Root prior opening and the two later worker openings remain separately attributed; no screenshot pixels or local PDF hash are invented.',
        'current_candidate':{'path':str((REC/'public_v2/centred_surface_public_fragment.tex').relative_to(ROOT)),**fp(v2/'centred_surface_public_fragment.tex')},
        'retained_files':retained,
        'canonical_public_text_installed':False,'centred_inventory_row_promoted':False,
        'new_check_events_added':False,'chapter4_admitted':False,
        'remaining_public_gates':['exact source/library link placement','actual dual build and visuals','current statement/aux binding','scoped master application and readback'],
    }
    write(REC/'ROOT_CENTRED_PUBLIC_V2_REVIEW.json',review)
    before={}
    for name in DOCS:
        before[name]=fp(ROOT/name)
        dst=REC/'documentation_before'/name;dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ROOT/name,dst);require(dst,before[name])
    stamp=now()
    current=f'''## Current common-marking publication and centred-nef proof state — {stamp}

We have printed and accepted the common polarized real-model criterion IDX-07607 (results library465.13) and the convexity/rank-one result IDX-07599 (465.15), together with the separate CM-centre lemma and rank-two common-model obstruction. Their statement-first derivations, later exposed complementary-Lagrangian method, fixed-filtration convexity argument, precise Tate/Milne inputs and finite controls remain separately attributed. We retain all earlier selected-axis, surface-sieve and pointed-fibration results and their distinct methods. Chapters1–3 retain their recorded admissions; Chapter4 remains the sole active forward chapter and is not admitted.

The accepted common-marking dual build completed at03:34:12.599679 UTC. The main and reader PDFs have560 and565 physical pages, respectively. Three full passes in each edition produced stable auxiliaries; neither edition has a horizontal overflow above2pt, a vertical overflow, a missing character or an unresolved reference. We actually inspected thirty selected physical pages in each edition, including the complete new section and affected bibliography; the main and reader inspectors and exact PDF identities are recorded separately. This does not claim inspection of every page in the book.

The five-master application completed at03:54:54.545649 UTC. The independent V2 consumer passed30,795 checks at03:58:14.867827 UTC. It preserves all8,436 original source identities and their order, all untouched raw rows, complete historical event/amendment prefixes, prior checks and the protected findings. The current totals are9,786 inventory rows,18,962 check events,241 literature rows and155 backlinks. These155 distinct full link identities legitimately represent139 distinct source EIDs, because some sources have several printed labels. The V1 consumer's incorrect EID-uniqueness assertion and failed execution remain retained; the narrow V2 correction leaves every old153 identity and auxiliary-file comparison intact. The unchanged supplied checker returned complete at03:59:26.225973 UTC, with all eleven protected master/PDF/auxiliary identities and modes unchanged. That is mechanical acceptance only; the tome remains INCOMPLETE.

For IDX-07871, the complete separate statement-only centred-nef derivation was frozen at03:26:20 UTC and accepted after full root reading at03:31:18.371849 UTC. It supplies the exact one-line exterior quotient, every residual middle-cohomology tensor sector, the finite algebraic-root argument on actual rational cycle spaces, and the continuous primitive projector. The earlier packet's implicit comparison step remains recorded at its original narrower scope. The later public draft and additional exposed audit led to three local repairs: the ambient inclusion is multiplicative but its projector is linear; finite comparison takes place after algebraically closing the coefficient field; and conditional prime quantifiers follow the ambient hypothesis. We have read and accepted the corrected V2 public candidate at mathematical binding scope. It is retained for the next public integration; IDX-07871 is not yet promoted, and no new check event points to an unprinted label.

Actual review38 recorded mathematical movement and a zero consecutive nonmovement count. The subsequently accepted complete centred parameter reproof closes another required proof gate; publication and packaging do not count as additional mathematical movement. The next nominal review is04:15 UTC. The arbitrary-later-boundary quaternionic theorem was already accepted at18:17:55 UTC on the preceding execution date and remains closed at that scope. Other Chapter4 structural, Tate, family and distinct-method obligations, all later chapters, and the final full readings remain required.

We have ingested telegrams001–004; the last actual folder listing showed no later message. Checkpoint27 is not yet a verified or durably saved ZIP. Its new compact historical representation has now passed all seven actual recovery/replay phases, including complete compact EOF, all3,538 original members, original raw-TAR identity and byte-for-byte original compressed EOF. Root retained and accepted those actual results at03:50:24 UTC. This admits the exact representation for the new production sources; current encoding size, complete archive verification and cold replay remain separate unperformed gates. We claim no final archive fit or unmeasured growth reserve.

'''
    old=(ROOT/'REPORT.md').read_text();assert old.splitlines()[0]=='INCOMPLETE'
    (ROOT/'REPORT.md').write_text('INCOMPLETE\n\n'+current+old[len('INCOMPLETE\n'):].lstrip('\n'))
    head,tail=(ROOT/'TOME_PLAN.md').read_text().split('\n',1)
    (ROOT/'TOME_PLAN.md').write_text(head+'\n\n'+current+tail.lstrip('\n'))
    with (ROOT/'DECISIVE_STEPS.md').open('a') as f:
        f.write(f'''\n\n## Complete centred-nef parameter mechanism and common-model publication — {stamp}

We close the independent centred-nef gate using the actual quotient H²(H+a), its single invariant negative line and all orthogonal residual middle spaces. The moving divisor is physically positive at each interior algebraic parameter. Rational actual Lefschetz determinants are nonzero at the product marking, so any real zero is algebraic; a comparison over one finite number field contradicts full-sector injectivity. Perfect actual trace duality and the explicit primitive projector then transport the product signature to the rational ample endpoint. This is a complete proof at the supplied accepted prerequisites, with its independent first freeze preserved. The later public audit corrects a false projector-multiplicativity sentence, specifies algebraically closed coefficients and matches the prime quantifier to the ambient premise. These corrections are exposed and do not extend earlier independent credit.

The common-model parity criterion, both rank-one normalizations and the rank-two obstruction are now actually printed and reconciled with the masters. The convexity argument uses one fixed graded module and the Kashiwara–Kawai common-filtration criterion. The nonsupersingular CM-centre deduction uses the exact Tate1966/Milne2008 inputs. Separate proof, finite-control and presentation evidence remains explicit; Chapter4 is unadmitted.
''')
    with (ROOT/'OPEN_DECISIONS.md').open('a') as f:
        f.write(f'''\n\n## Exact backlink identity and coefficient-scope corrections — {stamp}

We identify a backlink by its complete (source EID, library number, tome, printed label) tuple. One source may have several necessary printed statements. The common-marking consumer now preserves the exact inherited EID multiset plus its two specified additions, as well as all full identities/order and actual auxiliary placements. Its first overstrict EID-uniqueness failure is retained, and no master reapplication was required.

We keep the centred public V1, exposed scope audit and corrected V2 separately, with actual byte/mode checks. Its projector and coefficient-field statements use exactly the printed prerequisites. The accepted complete independent proof remains distinct from those later exposed repairs and from the older incomplete first-freeze argument. Its public installation follows the current checkpoint's coherent common-marking state; no unprinted target is promoted for convenience.
''')
    with (ROOT/'records/HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write(f'''\n\n## Common markings and the complete centred parameter proof — {stamp}

We completed the common-marking public layout, actual three-pass dual build and separate thirty-page visual scopes before the scoped master transaction. The first independent consumer rejected a false uniqueness assumption about source EIDs, although its preservation of every historical full link identity had already passed. A separately reviewed narrow successor required full-tuple uniqueness and exact inherited EID multiplicities, then passed30,795 checks. The unchanged supplied checker subsequently returned complete, with every protected byte and mode unchanged. These remain presentation and mechanical checks, not new mathematical proofs.

For centred surface markings we preserved the root's first partial and later exposed completion, the earlier worker's structural first freeze with its implicit coefficient-comparison limitation, and a new complete statement-only first freeze. The latter already contained the algebraic-root and primitive-projector argument before comparison. Root read it fully and accepted its exact prerequisites. The subsequent public binding audit found three local formulation issues; a separate V2 fixes them while preserving every first-freeze byte. Both public revisions, all exposure ledgers and the additional audit are retained. The candidate is not yet installed in the book.
''')
    outgoing=f'''# TOME II B — checkpoint27 outgoing message

Prepared at{stamp}. This records the actual content intended for the next checkpoint. It does not claim a future archive freeze, full archive verification or durable save. The tome remains INCOMPLETE; Chapters1–3 retain their recorded admissions and Chapter4 is the sole active forward chapter, still unadmitted.

We have ingested telegrams001–004. Telegram004's witness corrections and the three source supplements IDX-05510/05531/05532 are integrated. The latest actual folder listing contained no later message.

Since checkpoint26 we have completed and printed the all-ample selected-axis applications IDX-07291/07292, the supplements, the surface results IDX-07912/07310/07311/07309, and now the common-model/convexity results IDX-07607/07599. Their exact original statements and inherited checks remain. The pointed-fibration result retains both the product-hypersurface argument and the repaired section-preserving finite-extension route. The common-model section includes the CM-centre deduction and rank-two obstruction as separate statements with exact credit and scope.

The current accepted PDFs have560/565 physical pages. Both have three stable full passes, no overflow above2pt, missing character or unresolved reference. The current visual gate records thirty selected pages per edition, with every new section page and affected bibliography included. Current metadata has9,786 inventory rows,18,962 check events,241 literature rows and155 distinct full backlink identities. All8,436 original source IDs/order and complete histories remain. The independent postapplication consumer passed30,795 checks; the unchanged checker returned complete at03:59:26 UTC. These mechanical gates do not admit the whole chapter.

The complete statement-only centred-nef proof for IDX-07871 was accepted at03:31:18 UTC. It keeps all residual cohomology sectors and excludes every real determinant root by a finite algebraic comparison before transporting primitive inertia. The corrected public V2, its exposed audit and all previous freezes are retained, but its installation and source-row promotion remain pending. The separate graph, ordinary-lift and unrestricted-square method obligations retain their own scopes. The already accepted arbitrary-later-boundary quaternionic theorem is not reopened as an unresolved gate.

Review38 recorded mathematical movement and a zero consecutive nonmovement count. The later complete independent parameter reproof closes a required mathematical gate; build, metadata and archive work are not counted as further movement. The next nominal review is04:15 UTC. Remaining Chapter4 structural/Tate/family obligations and all later chapters continue. Helpful additional source material remains an exact source/page for historical CAN50, the missing Question1–2 continuation at cote071, or a decisive proof/counterexample for the recorded very-general surface-index and universal-zero-cycle gates. These requests do not suspend work.

Checkpoint27 remains unsaved at this preparation time. Its immutable compact CP24 representation has now passed complete fresh reconstruction, original member/raw-TAR validation, and byte-for-byte reproduction of the original compressed stream through EOF. The exact actual acceptance is retained. The new production encoding, actual archive size, full independent verification and cold replay remain required before saving; no unmeasured size margin is claimed. All prior failed attempts remain recorded with their actual limitations.
'''
    (ROOT/'TOME_II_B_checkpoint_27_out.md').write_text(outgoing)
    assert (ROOT/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
    for name,row in checker['protected_files_before_and_after'].items():assert fp(ROOT/name,True)==row
    receipt={'status':'CENTRED_PUBLIC_REVISIONS_RETAINED_AND_CURRENT_DOCUMENTATION_UPDATED',
             'actual_started_utc':started,'actual_completed_utc':now(),'retained_public_and_audit_files':len(retained),
             'public_review':fp(REC/'ROOT_CENTRED_PUBLIC_V2_REVIEW.json'),
             'documentation_before':before,'documentation_after':{n:fp(ROOT/n) for n in DOCS},
             'protected_masters_pdfs_auxiliaries_unchanged':True,'public_tex_or_bibliography_installed':False,
             'chapter4_admitted':False,'checkpoint27_saved':False}
    write(REC/'ACTUAL_RETENTION_AND_DOCUMENTATION_RECEIPT_V1.json',receipt)
    print(json.dumps({'status':receipt['status'],'actual_completed_utc':receipt['actual_completed_utc'],
                      'retained_files':len(retained),'review':fp(REC/'ROOT_CENTRED_PUBLIC_V2_REVIEW.json'),
                      'receipt':fp(REC/'ACTUAL_RETENTION_AND_DOCUMENTATION_RECEIPT_V1.json')},indent=2))


if __name__=='__main__':main()
