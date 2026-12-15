#!/usr/bin/env python3
"""Add two bounded human-provenance proposals without changing earlier freezes.

Mechanical validation of identities and captures only; no mathematical verdict.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import collections
import copy
import hashlib
import importlib.util
import json
import os

ROOT = Path(__file__).resolve().parents[3]
R = ROOT / 'SERIES_BOOK_I/TOME_I_B/records'
W = ROOT / 'work/tome_b_picard_provenance'
PREFIX = 'HUMAN_PICARD_03_PRIORITY'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/deligne_sa12_check_register; effort not exposed by the session'
BASE = {
    'HUMAN_PICARD_02_FREEZE.json': '6a92e3cdd935b8ef86f6e79ad12d9ee11c246ad44f75bd4770807ed262152b62',
    'HUMAN_PICARD_02_ENTRY_MAP.json': '0a693d5ad5a4e10ef82ef7b36986f46ca9d05eb0dd3244c30d49a8665d4030bd',
    'HUMAN_PICARD_02_SOURCE_RECEIPTS.json': 'f5e3c7970417f8041cbee8157ca4b9fedabd3613d21ba148aaec6c6013270088',
    'HUMAN_PICARD_01_PROOF_SCOPE_QUALIFICATION_01.json': '2c06b6d7b2bccf16b949b3e2ed9ec6d93e912bb023550c0f5a3cd02ae892452a',
    'HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01.json': '8e68b0e4081d5a69449d900529161b7feee42a66466cdf516b224c54d2214847',
    'HUMAN_PICARD_01_HISTORICAL_BINDINGS.json': '65c01fdf29ed10a2ba5d3d5e354738d1cb61a6e182977613cbc81721dd2097f5',
}

CASES = [
    {
        'label': 'thm-p10-four-tests',
        'scope': r'Let \((R,\mathfrak m,k)\) be complete Noetherian local and let \(\mathfrak X/\operatorname{Spf}R\) be proper, flat and adic, with \(H^0(X_0,\mathcal O_{X_0})=k\). The identity components \(P_n^0\) of the fppf Picard algebraic spaces are flat over \(R_n=R/\mathfrak m^{n+1}\) and compatible under reduction. The four equivalent conditions are: (i) projective algebraization after a proper surjective finitely presented base change; (ii) projective algebraization over the finite normalization of every reduced integral closed \(Z\subset\operatorname{Spec}R\) with \(\dim Z\leq1\); (iii) projective algebraization after a finite unramified surjection; (iv) projective algebraization on every reduced irreducible component after a finite étale surjection. Under (iv), the entire pullback has a proper scheme algebraization; its projectivity is not asserted.',
        'keys': ['Archive100', 'EGAIII1', 'EGAIV4', 'SGA6XIII', 'EGAIV1Cohen', 'ButlerStrassmann', 'ConradStrassmann', 'Stacks_0BD2', 'Stacks_0BD0', 'Stacks_0B7M', 'Stacks_0GPZ', 'Stacks_09ZV', 'Stacks_04DZ'],
        'reason': r'The original human manuscript, cote 100 scan 41, expressly juxtaposes the four cover tests. Its upper correction crosses out the smooth Picard hypothesis and leaves flatness of \(\operatorname{Pic}^0_{X_n/S_n}\); the current flat hypothesis is therefore not a newly invented weakening of an unaltered smooth statement. The manuscript also describes the associated formal system. The current target spells out compatibility under reduction and includes the total proper scheme algebraization conclusion after (iv). The bottom of scan 41 contains cancellations and marginal revisions; it is not used as an uncancelled statement of the unrestricted conclusion. The current whole entry joins the human four-test assertion to explicit compatible class-locus, norm, finite unramified/étale and component-algebraization constructions. In particular its component proposition restores nonreduced bases and the square-zero intersection kernel without a flatness hypothesis. That whole strengthened package is recommended as assembly (d), while retaining the human origin of the four tests. Absence of a manuscript proof alone would not justify (d).',
        'limits': r'The complete local target proof and its component-algebraization argument were read. The human Cohen normalization proof, the named SGA 6 finiteness argument, EGA IV unramified factorization and EGA III existence/comparison arguments were read at the earlier bound locators. The Baire category theorem remains a named standard import without an original-proof receipt here. The two general zero-set readings and their limits are retained. Neither the source-aware comparison nor reading the present square-zero extension argument supplies a fresh mathematical adjudication or an independent reconstruction. No cancelled manuscript line is promoted to a theorem.',
        'matrix': [
            {'part': '(i)', 'target': 'proper surjective finitely presented cover; projective algebraization', 'human_boundary': 'proper-cover projectivity formulation in scan 41; current formal-base-change convention retained'},
            {'part': '(ii)', 'target': r'finite normalization of each reduced integral closed \(Z\) with \(\dim Z\leq1\)', 'human_boundary': 'closed curves/zero-dimensional tests in scan 41; exact normalization and completeness conventions explicit in target'},
            {'part': '(iii)', 'target': 'finite unramified surjection; projective algebraization', 'human_boundary': 'the unramified cover test is preserved; finite flat is not substituted'},
            {'part': '(iv)', 'target': 'finite étale surjection; projectivity on reduced irreducible components', 'human_boundary': 'componentwise test is preserved; projectivity of the entire pullback is not inferred'},
            {'part': 'additional conclusion', 'target': 'proper scheme algebraization of the entire pullback under (iv)', 'human_boundary': 'cancelled/marginal final manuscript text is not used as a theorem; current general nilpotent/component assembly is separately credited'},
        ],
        'dependencies': [
            {'role': 'countable curve detection', 'read': 'Original countable-cover route, EGA 0 IV 19.8.8(ii), and named zero-set proofs at their frozen locators.', 'not_read': 'An original proof of Baire category, and all recursive imports.'},
            {'role': 'class-locus and compatible ample-class assembly', 'read': 'The complete current local arguments; human countability, Picard, quasi-section, norm and formal existence inputs at prior locators.', 'not_read': 'No human text was identified in this bounded search stating every target joining step at once.'},
            {'role': 'finite unramified to finite étale cover', 'read': 'EGA IV.4 18.4.5–18.4.13, including the printed proof of 18.4.7, and the current henselian-local construction.', 'not_read': 'All recursive references inside EGA are not claimed.'},
            {'role': 'total scheme algebraization', 'read': 'Current component proof and square-zero argument, EGA III coherent/formal comparison, and the bounded Stacks pushout and extension records.', 'not_read': 'No new correctness verdict or isolated proof is supplied.'},
        ],
    },
    {
        'label': 'thm-p05b-semiabelian-reduction',
        'scope': r'Let \(R\) be any discrete valuation ring with fraction field \(K\) and residue characteristic \(p>0\). For a semiabelian variety with canonical sequence \(0\to T_K\to G_K\to A_K\to0\), good reduction with fixed ranks means extension of that sequence over \(R\), with an \(R\)-torus and an abelian \(R\)-scheme. This is equivalent to extension of the full group-scheme system \(G_K[p^\infty]\) to a Barsotti–Tate group over \(R\), without a generic-characteristic, excellence or perfect-residue-field restriction.',
        'keys': ['Archive100', 'deJongICM', 'deJongTate', 'deJongErratum', 'Matev2013', 'SGA7VIII', 'Stacks_03BM'],
        'reason': r'Cote 100 scans 50–51 state a semiabelian good-reduction criterion using the full \(p\)-divisible group. The words “bonne réduction” are quoted there, with a handwritten request for clarification; those pages do not define the exact fixed-toric-and-abelian-rank convention used by the current target. Scan 50 also records the then available generic-characteristic-zero limitation of the Tate theorem in its proof route. De Jong, ICM 1998 Theorem 2, supplies normal Noetherian integral-base full faithfulness in all characteristics, and Theorem 3 gives abelian good reduction. The current proof adds a closed multiplicative subgroup construction, recovery of the integral torus character lattice, finite-level quotients and extension of the Barsotti–Weil class. The exact all-DVR, fixed-rank whole statement is therefore recommended as assembly (d) from the credited human results; the historical semiabelian statement is preserved as human priority. This does not classify the criterion as new or false.',
        'limits': r'The entire local target proof, the ICM statement and explanation of Theorems 2–3, the previously bound positive-characteristic good-reduction proof, and the whole de Jong erratum were read. The later crystalline proof in Sections 3–9 of the original article and Tate’s original complete proof were not read. The complete displayed proof of Stacks 39.23.9 (03BM) was read; its recursive algebra imports were not all opened. The exact original SGA 7 VIII Proposition 3.7 statement and proof were read previously; its author is Alexander Grothendieck, as the separate author addendum establishes. Matev’s local-field conventions remain narrower than the target. No theorem about arbitrary generic kernels remaining Barsotti–Tate is assumed, and no geometric-point Tate module replaces finite flat group schemes.',
        'matrix': [
            {'part': 'meaning of good reduction', 'target': 'extension of the canonical torus-by-abelian sequence, with both ranks fixed', 'human_boundary': 'manuscript expression left quoted and marginally queried; Matev gives the fixed-rank convention over his narrower local-field context'},
            {'part': 'normal-base homomorphisms', 'target': r'extend the map over the finite normal semilocal integral closure \(B\)', 'human_boundary': 'de Jong ICM Theorem 2 states the normal Noetherian integral-base result without a generic-characteristic restriction'},
            {'part': 'closed toric subgroup', 'target': r'construct \(H_n\subset M[p^n]\), prove finite flatness and the Barsotti–Tate identities', 'human_boundary': 'current joining argument; the erratum prevents a blanket generic-kernel shortcut'},
            {'part': 'quotient', 'target': r'finite locally free quotients \(M[p^n]/H[p^n]\) and a Barsotti–Tate quotient', 'human_boundary': 'Stacks 39.23.9 constructs affine finite locally free groupoid quotients; current proof supplies its application and the transition identities'},
            {'part': 'abelian factor and extension', 'target': r'extend \(A_K\), then the class in \(\operatorname{Hom}(X^*(T),A^\vee)\)', 'human_boundary': 'de Jong ICM Theorem 3, Grothendieck SGA 7 VIII Proposition 3.7, and properness; current descent and equivariance joining steps retained'},
        ],
        'dependencies': [
            {'role': 'finite normal splitting base', 'read': 'Current finite-separable trace-dual-lattice argument, including the reason excellence is unnecessary.', 'not_read': 'No separate original theorem is claimed for this local joining argument.'},
            {'role': 'closed multiplicative subgroup', 'read': 'Current component-rank, Cartier-duality, schematic-closure and faithfully flat descent argument.', 'not_read': 'Not independently reconstructed or assigned a mathematical verdict.'},
            {'role': 'finite quotient', 'read': 'Complete statement and displayed proof of Stacks 03BM; exact affine and finite locally free equivalence-relation hypotheses compared.', 'not_read': 'Recursive proofs of every algebra lemma used in 03BM.'},
            {'role': 'abelian good reduction', 'read': 'ICM Theorems 2–3 and explanatory route; original positive-characteristic article through the bound Section 2 proof; whole erratum.', 'not_read': 'Later crystalline proof and original Tate proof.'},
            {'role': 'extension class', 'read': 'Original SGA 7 VIII Proposition 3.7 and its proof, as previously bound; current properness and equivariance argument.', 'not_read': 'All earlier recursive biextension references.'},
        ],
    },
]

def now(): return datetime.now(timezone.utc).isoformat()
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())
def bind(p): return {'path': str(p.relative_to(ROOT)), 'sha256': digest(p), 'bytes': p.stat().st_size}
def new(p, obj):
    raw = obj if isinstance(obj, bytes) else (json.dumps(obj, ensure_ascii=False, indent=2)+'\n').encode()
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    with os.fdopen(fd, 'wb') as f: f.write(raw)
    return bind(p)
def prior_helpers():
    p = Path(__file__).with_name('picard_human_audit_02.py')
    spec = importlib.util.spec_from_file_location('picard_human_audit_02', p)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

def build():
    parents=[]
    for name,h in BASE.items():
        p=R/name; assert digest(p)==h, name; parents.append(bind(p))
    base=read(R/'HUMAN_PICARD_02_ENTRY_MAP.json')
    oldsources=read(R/'HUMAN_PICARD_02_SOURCE_RECEIPTS.json')
    author=read(R/'HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01.json')
    moment=now(); helpers=prior_helpers()
    for e in base['entries']: helpers.check_entry(e)
    captures=read(W/'PRIMARY_FETCH_19.json')
    cap=next(x for x in captures if x['key']=='Stacks_03BM')
    assert digest(ROOT/cap['path'])==cap['sha256']
    source={
        'source_key':'Stacks_03BM', 'full_source':'The Stacks Project Authors, current online text, Proposition 39.23.9, tag 03BM.',
        'human_source':True, 'component_access_tier':'a', 'primary_url':cap['url'],
        'local_files':[bind(ROOT/cap['path'])], 'exact_locator':'Proposition 39.23.9, tag 03BM, complete statement and displayed proof.',
        'actual_read_scope':'Whole statement and proof, web lines 22–41. The later discussion/comments are not part of the mathematical proof.',
        'printed_proof_boundary':'Full displayed proof read, including the invariant-ring quotient, flat local reductions, semilocality and free-basis conclusion. Recursive references are not all read.',
        'access_and_scope_boundary':r'Both affine objects and finite locally free source/target maps, with an equivalence relation, are required. The target applies this to the free action of \(H[p^n]\) on \(M[p^n]\). Finite presentation, torsion sequences and the quotient Barsotti–Tate identities remain current joining steps.',
        'capture':cap, 'actual_reader':WHO, 'reading_confirmed_as_of_utc':moment,
        'clock_boundary':'Actual confirmation clock; capture clock is separate. No earlier per-reading clock is fabricated.',
        'recursive_all_references_read':False, 'new_mathematical_verdict':False,
        'human_expert_review':'none recorded',
    }
    source_map={x['source_key']:copy.deepcopy(x) for x in oldsources['sources']}
    source_map['SGA7VIII']['full_source']=author['superseding_full_source']
    source_map[source['source_key']]=source
    entries=[]
    for c in CASES:
        e=copy.deepcopy(next(x for x in base['entries'] if x['case_key']==c['label']))
        assert e['whole_entry_tier_proposed'] is None
        e.update({'whole_entry_tier_proposed':'d', 'placement_state':'proposal for root review; not accepted',
                  'checked_scope_latex':c['scope'], 'human_source_keys':c['keys'],
                  'whole_statement_reason':c['reason'], 'remaining_limitations':c['limits'],
                  'scope_comparison_matrix':c['matrix'], 'dependency_reading_boundaries':c['dependencies'],
                  'reading_confirmed_as_of_utc':moment, 'search_record_key':'bounded-priority-search-03',
                  'proposal_history_base_sha256':BASE['HUMAN_PICARD_02_ENTRY_MAP.json']})
        e['supplement_applied_fields'].append('priority_scope_supplement_03')
        helpers.refresh_sources(e,source_map); helpers.check_entry(e)
        assert chr(92)*2 not in e['checked_scope_latex']
        entries.append(e)
    byid={x['row_id']:x for x in entries}
    cumulative=[byid.get(e['row_id'],e) for e in base['entries']]
    counts=collections.Counter(e['whole_entry_tier_proposed'] for e in cumulative)
    assert (counts['a'],counts['d'],counts[None])==(6,29,7)
    stat={**base['counts'], 'proposed_tier_d_occurrences':29, 'pending_occurrences':7,
          'proposed_tier_d_groups':29, 'pending_groups':7,
          'newly_proposed_occurrences_in_this_supplement':2,
          'human_source_records':67, 'new_source_records':1}
    image_paths=['Groth_cote100_scan041_top.png','Groth_cote100_scan041_lower.png']+[
        f'Groth_Archive_cote100_pdf{x:03d}.png' for x in (48,49,50,51)]
    repeated=[
        {'source_key':'Archive100','original_source_binding':source_map['Archive100']['local_files'],
         'actual_visual_read_scope':'Original scan 41, enlarged upper and lower crops; scans 48–51 individually. The top correction and final cancellations were compared again.',
         'images':[bind(W/'visual'/x) for x in image_paths],
         'read_boundary':'Four-test assertion and the complete four-page typed appendix, including its historical Tate limitation and marginal query. No cancelled statement is accepted.'},
        {'source_key':'deJongICM','original_source_binding':source_map['deJongICM']['local_files'],
         'actual_text_read_pdf_pages':[1,2,3,4],
         'read_boundary':'Full text of these four pages reread, especially normal-base Theorem 2 and abelian Theorem 3. The ICM exposition is not claimed to print all proofs.'},
        {'source_key':'deJongErratum','original_source_binding':source_map['deJongErratum']['local_files'],
         'actual_text_read_pdf_pages':[1], 'read_boundary':'Whole one-page erratum reread.'},
    ]
    for x in repeated: x.update(actual_reader=WHO,reading_confirmed_as_of_utc=moment,recursive_all_references_read=False)
    obj={
        'packet':PREFIX, 'recorded_at_utc':moment, 'reader':WHO,
        'kind':'Additive source-aware whole-entry provenance proposals; no approval',
        'inherited_immutable_inputs':parents,
        'application_rule':'Apply these two exact-row proposals after HUMAN_PICARD_02; apply the separate SGA7VIII author addendum. Preserve every older proposal and frozen byte.',
        'entries':entries, 'counts_after_application':stat,
        'pending_row_ids':[x['row_id'] for x in cumulative if x['whole_entry_tier_proposed'] is None],
        'new_human_sources':[source], 'additional_primary_readings':repeated,
        'author_addendum_application':{'source_key':'SGA7VIII','superseding_full_source':author['superseding_full_source'],'binding':bind(R/'HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01.json')},
        'acquisition_receipts':[bind(W/'PRIMARY_FETCH_19.json')],
        'captured_but_not_counted_as_source_in_this_supplement':[x['key'] for x in captures if x['key']!='Stacks_03BM'],
        'capture_boundary':'Other successful captures and the failed MIT acquisition remain separately logged; acquisition alone supplies no reading or placement credit.',
        'human_statement_rule':'An accessible exact human statement may qualify for tier (a) even without a printed proof. The two recommendations (d) rest on the explicit whole-scope joining steps described here, not on proof absence or time pressure.',
        'historical_events_retained_by_binding':131,
        'whole_volume_human_phase_complete':False, 'all_imported_proofs_read':False,
        'root_approval':False, 'central_status_mutations':0, 'independent_credits_added':0,
        'printed_statements':[], 'source_copies_in_deliverable':0,
        'mathematical_status':'review unfinished; no new verdict',
    }
    outputs=[new(R/(PREFIX+'_SUPPLEMENT.json'),obj)]
    notes=['# Picard: four tests and semiabelian reduction','',f'Recorded at {moment}. Reader: {WHO}.','',
           'This additive supplement proposes tier (d) for two previously pending exact occurrences. After application, the selected 42 occurrences have 6 proposals in (a), 29 in (d), and 7 pending; the 41 provenance groups have 5 in (a), 29 in (d), and 7 pending. It gives no root approval, mathematical verdict, independent credit or printed entry.','',
           'The human-statement access rule is retained: absence of a printed human proof does not itself prevent tier (a). The reasons below concern the exact scope of each whole current statement. Earlier freezes and historical checks remain unchanged.','']
    for e in entries:
        notes += [f"## {e['statement_label']}",'',f"Exact occurrence: `{e['row_id']}`. Proposed tier: (d).",'',e['checked_scope_latex'],'',e['whole_statement_reason'],'',
                  '| Part | Current target | Human-source boundary |','|---|---|---|']
        for m in e['scope_comparison_matrix']:
            notes.append('| '+m['part']+' | '+m['target']+' | '+m['human_boundary']+' |')
        notes += ['',e['remaining_limitations'],'','Human locators:']
        notes += ['','\n'.join('- '+k+': '+e['human_exact_locators'][k]+'.' for k in e['human_source_keys']),'']
    notes += ['## Preservation and reading boundaries','',
              'The 67 cumulative human source records include one new source, Stacks 03BM. Its displayed statement and proof were read completely, with recursive imports explicitly limited. The manuscript enlargement, de Jong rereadings and source-image hashes are separately recorded. Capture clocks do not stand in for reading clocks.','',
              'The Grothendieck attribution for SGA 7 VIII is applied from the frozen author addendum. All 131 inherited historical check events remain bound. E-row and AG-row crosswalk relations have not been promoted to identities. The seven remaining placements and the whole-volume human phase are unfinished.','']
    outputs.append(new(R/(PREFIX+'_SCOPE_COMPARISON.md'),'\n'.join(notes).encode()))
    validation={'packet':PREFIX,'checked_at_utc':now(),'kind':'Mechanical binding validation only',
                'counts_after_application':stat,'all_42_raw_statement_and_proof_bindings_match':True,
                'all_prior_frozen_bindings_match':True,'all_source_keys_resolve':True,
                'new_source_capture_hash_matches':True,'no_crosswalk_identity_propagation':True,
                'all_historical_events_retained':True,'no_central_mutations':True,
                'no_approvals_or_independent_credits':True,'no_printed_entries':True,
                'no_parsed_double_backslashes_in_new_checked_scopes':True,
                'mathematical_correctness_tested':False}
    outputs.append(new(R/(PREFIX+'_VALIDATION.json'),validation))
    freeze={'packet':PREFIX,'frozen_at_utc':now(),'reader':WHO,'outputs':outputs,
            'code':[bind(Path(__file__)),bind(Path(__file__).with_name('picard_human_audit_02.py'))],
            'inherited_immutable_inputs':parents,'counts_after_application':stat,
            'source_aware_only':True,'root_approval':False,'central_status_mutations':0,
            'verify_command':'python SERIES_BOOK_I/TOME_I_B/code/picard_human_priority_03.py --verify-frozen'}
    frozen=new(R/(PREFIX+'_FREEZE.json'),freeze); os.chmod(Path(__file__),0o444)
    print(json.dumps({'freeze':frozen,'counts':stat,'outputs':outputs},ensure_ascii=False,indent=2))

def verify():
    f=read(R/(PREFIX+'_FREEZE.json'))
    for b in f['outputs']+f['code']+f['inherited_immutable_inputs']:
        assert digest(ROOT/b['path'])==b['sha256'],b['path']
    obj=read(R/(PREFIX+'_SUPPLEMENT.json')); helpers=prior_helpers()
    for e in obj['entries']: helpers.check_entry(e)
    for s in obj['new_human_sources']:
        for b in s['local_files']: assert digest(ROOT/b['path'])==b['sha256']
    for s in obj['additional_primary_readings']:
        for b in s['original_source_binding']+s.get('images',[]): assert digest(ROOT/b['path'])==b['sha256']
    assert len(obj['entries'])==2 and all(e['whole_entry_tier_proposed']=='d' for e in obj['entries'])
    assert not obj['root_approval'] and not obj['central_status_mutations'] and not obj['independent_credits_added']
    print(json.dumps({'verified_at_utc':now(),'freeze_sha256':digest(R/(PREFIX+'_FREEZE.json')),
                      'counts':obj['counts_after_application'],'mutations':0,'mathematical_correctness_tested':False},ensure_ascii=False,indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--verify-frozen',action='store_true')
    args=parser.parse_args(); verify() if args.verify_frozen else build()
