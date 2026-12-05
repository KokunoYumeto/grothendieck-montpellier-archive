#!/usr/bin/env python3
"""Documentary proposals only: this script does not promote proof statuses.

Exact source identities and historical checks survive. A proposal is not an
acceptance, and partial matches never enter the exact library-link manifest.
"""
import csv, json, pathlib, hashlib, re, collections

BASE = pathlib.Path(__file__).resolve().parents[1]
REC = BASE / 'records'
csv.field_size_limit(10**9)
def tsv(name):
    with (REC/name).open() as f: return list(csv.DictReader(f, delimiter='\t'))
def write_tsv(name, rows, fields=None):
    fields = fields or list(rows[0])
    with (REC/name).open('w') as f:
        w=csv.DictWriter(f, fieldnames=fields, delimiter='\t', extrasaction='ignore'); w.writeheader(); w.writerows(rows)
def write_jsonl(name, rows):
    (REC/name).write_text(''.join(json.dumps(r, ensure_ascii=False, sort_keys=True)+'\n' for r in rows))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
with (BASE/'INVENTORY.tsv').open() as f: inventory=list(csv.DictReader(f,delimiter='\t'))
inv={r['source_id']:r for r in inventory}
source=tsv('INVENTORY_CHAPTER01_SOURCE_MAP.tsv')
labelmap={r['packet_id']:r['printed_labels'].split(';') if r['printed_labels'] else [] for r in tsv('CHAPTER_01_PRINTED_LABELS.tsv')}
chapter=BASE/'chapters/02_divided_powers_transport.tex'
chapter_text=chapter.read_text()
actual_labels=set(re.findall(r'\\label\{([^}]+)\}',chapter_text))
extras=collections.defaultdict(list)
for r in tsv('INVENTORY_CHAPTER01_EXTRA_MAP.tsv'): extras[r['source_id']].append(r['extra_id'])

# These credits are statement-specific; source exposure remains attributed to
# the root/source referee and is never called an inventory-side blind proof.
credits={
 'DP-1':'Stacks Project Tag 07GK, torsion-free uniqueness and ideal-membership criterion',
 'DP-2':'Zero-product classification in Kmail–Kozak–Miller 2502.05956v2 §3; displayed square-zero example rederived',
 'DP-3':'Roby 1963 III.2–4 pp.260–262; Roby 1968 Theorem 6 pp.110–111; CLF free algebra construction',
 'DP-4':'Roby 1963 I.1, IV.1 pp.219–221,265–267; arbitrary modules and every scalar extension',
 'DP-5':'Stacks Project Tags 07GZ and 07H7; CLF 2025 stable quotients and gluing',
 'DP-6':'Stacks Project Tag 07GS, exact p-operation existence and uniqueness criterion',
 'DP-7':'Roby 1963 Appendix I pp.343–345; explicit digit coefficient and negative coefficient-one example',
 'DP-8':'Factorial valuation/Legendre identity; historical Berthelot–Ogus Proposition 3.28 attribution retained separately',
 'DP-10':'Grothendieck manuscript cote 5 finite PD problem; inherited Hua normal-form treatment; current direct rederivations',
 'DP-11':'Grothendieck manuscript cote 5 finite PD initial problem with cutoff category explicitly fixed',
 'DP-12':'Grothendieck manuscript cote 5; inherited Hua r=0 and proposed all-r forms; current all-r coefficient proof',
 'DP-17':'Kmail–Kozak–Miller arXiv:2502.05956v2 §3, zero-product classification',
 'DP-18':'Kmail–Kozak–Miller arXiv:2502.05956v2 Proposition 4.2',
 'DP-19':'Kmail–Kozak–Miller arXiv:2502.05956v2 Lemma 5.2 full formula; following specialized display corrected',
 'DP-20':'Kmail–Kozak–Miller arXiv:2502.05956v2 Theorem 5.4, Lemma 6.1 and Corollary 6.2',
 'DP-21':'Kmail–Kozak–Miller arXiv:2502.05956v2 Lemma 6.1/Corollary 6.2; restricted quotient stated separately',
 'DP-22':'Kmail–Kozak–Miller arXiv:2502.05956v2 Remark 6.4, counterexample to PD-indecomposable factorization',
 'DP-23':'Stacks Project Tag 07GN for canonical PD input; exact weights and least cutoff refine same-eid SA17 integrated form',
 'TR-1':'EGA IV4 §§16.7–16.8, especially Proposition 16.8.4 p.41; Stacks §10.133',
 'TR-2':'EGA IV4 §16.11.2–3, higher coefficients and iterativity',
 'TR-3':'Grothendieck 1968 Appendix p.357; rational smooth connection/stratification equivalence',
 'TR-7':'Grothendieck 1968 Appendix p.357; Berthelot–Ogus Theorem 2.15 p.2.20; exact arbitrary-module source gate remains with root',
 'TR-5':'EGA principal-parts calculus; Liu 2025 Dec 2 Definition 5.9 and Lemmas 5.11–5.13 pp.18–20 for bounded-shift formalization',
 'TR-6':'Extra-vertex contraction of the specified principal-parts construction; current direct rederivation',
 'EX-5':'Free PD universal property and PD-stable generated ideals; current direct proof',
 'EX-6':'Roby free PD algebra; PD envelope of the symmetric augmentation ideal',
 'EX-7':'Roby 1963 III.4, direct sums and tensor products of divided-power algebras',
 'EX-8':'Haohao Liu, author preprint 2 December 2025, Definition 5.1 and Remark 5.3 p.16',
 'EX-9':'Stacks Lemma 10.96.3 Tag 05GG: arbitrary ring/module and finitely generated ideal; Noetherian specialization Tag 031C',
 'EX-Q1':'Grothendieck cote 5/045:21–56; exact identity list matched by current source referee',
}
known_packets={'DP-1','DP-3','DP-4','DP-5','DP-6','DP-7','DP-17','DP-18','DP-19','DP-20','DP-21','TR-1','TR-2','TR-3','TR-7','EX-5','EX-6','EX-7','EX-8','EX-9'}
proofs=['PD_STATEMENT_ONLY_REPROOF.md','PD_EXTRA_STATEMENT_ONLY_REPROOF.md','ROOT_PD_BLIND.md','ROOT_PD_EXTRA_BLIND.md']
proof_receipts=[{'path':'records/'+x,'sha256':digest(REC/x)} for x in proofs]
packet_names=['BLIND_STATEMENTS_CHAPTER_01.md','BLIND_STATEMENTS_CHAPTER_01_SUPPLEMENT_01.md','BLIND_STATEMENTS_CHAPTER_01_SUPPLEMENT_02.md','INVENTORY_CHAPTER01_EXTRA_STATEMENTS.md']
packet_receipts=[{'path':'records/'+x,'sha256':digest(REC/x)} for x in packet_names]

exact_scopes={
 'same centering component','same all-r ordinary normal-form component','same weighted-vanishing component',
 'same normal-form component subject to hypotheses','same absolute-envelope component','same digit-generation component',
 'same necessary relation component','same uniqueness component','same criterion with a redundant recorded hypothesis',
 'negative answer to a recorded question','principal-ideal specialization','counterexample to a source assertion',
 'same DVR existence component','same unit and negative-example components','same construction with explicit scalar qualification',
 'uniqueness and torsion diagnostic','qualified envelope component','same p-operation component',
 'criterion and negative-coefficient answer','same elementary diagnostic','specified contractible construction',
 'same DVR threshold component','same mathematical criterion; proof repair retained',
 'stronger integrated statement in frozen supplement 1','specified factorial component',
 'specified universal-property component','annihilation component only','r=0 normal-form component',
 'all-r proposed/formalization distinction','specified arithmetic component',
 'specified principal-parts components','specified components',
}
full_extra={'EX-1','EX-2','EX-3','EX-4','EX-5','EX-6','EX-7','EX-Q1'}
prefix='E:DOSSIER_CRISTAUX_DESCENTES:'
special={
 'CL-SA15-001':('TR-7','exact current arbitrary-module strengthening','The current TR-7 statement now covers arbitrary O_X-modules on a smooth rational base. This closes the old finite-locally-free packet mismatch, subject to the integrated theorem and source acceptance.'),
 'SA15-2':('TR-7','exact current arbitrary-module strengthening','The Q-base coefficient assertion is now explicitly stated for arbitrary modules; no crystal or cohomology comparison is inferred.'),
 'CL-SA15-030':('','exact strengthening','Element-dependent termination in DP-15 includes the uniform source hypothesis. The signs and finite sums are fixed in the current statement.'),
 'CL-SA15-031':('','source assertion corrected','The original logarithm has the wrong linear sign; the dual-number negative control and the corrected inverse logarithm are both retained.'),
 'SA15-39':('','exact retained source diagnostic','This item already records the negative dual-number check of the transcribed sign. Its own diagnostic statement is true; propose proved for this item, while CL-SA15-031 receives the false-as-stated correction disposition.'),
 'CL-SA15-039':('EX-3','source assertion corrected','Ambient integrality is insufficient for a PD structure on the specified ideal; both the nonnormal-domain witness and the separate rank-three witness are printed.'),
 'CL-SA15-041':('EX-2','exact qualified finite-quotient statement','The existence hypothesis e<=p-1 is explicit before the strict e<p-1 PD-nilpotence boundary for every m>1.'),
 'SA15-81':('EX-2','exact qualified finite-quotient statement','The finite quotient and strict nilpotence threshold are now separately printed, retaining the preceding existence hypothesis.'),
 'SA15-76':('EX-Q1','exact historical identity match','Current source referee matches cote 5/045:21–56 to the principal-ideal representative-independence, product and iteration identities; this is separate from the overwritten cote 5/035 list.'),
 'SA15-203':('EX-9','partial adic specialization','The printed theorem covers arbitrary A and M with finitely generated I, stronger than the old Noetherian specialization. The original broader sheaf/pro-object assertion is not reconstructed from this adic result.'),
 'CL-SA15-183':('EX-8','exact under explicit bounded-shift category','Liu Dec 2 2025 Definition 5.1/Remark 5.3 identifies the precise bounded-shift category and its Serre quotient; ordinary Pro(C) is a different category.'),
 'SA15-207':('EX-8','partial resolved category component','The bounded-shift quotient question has the explicit Liu answer. Any additional quasi-coherence/cartesian sheaf assertion in the historical question remains a separate scope gate.'),
 'CL-SA15-033':('EX-Q2','unidentified historical presentation','The exact selected/overwritten relations remain unidentified. The clean gamma_p criterion and the fresh weaker-list counterexample do not settle that literal historical list.'),
 'SA15-48':('EX-Q2','partial p-typical component; unidentified presentation','Generation and unit coefficients are covered. Sufficiency of the unidentified selected relation list remains a source-identification gate.'),
 'CL-SA15-182':('EX-Q3','partial pro-category components','TR-5/TR-6 and Liu bounded-shift formalization match components. Fiorot uses ordinary Pro(Coh), smooth separated finite-type over C. The full historical cartesian claim is not matched as a whole.'),
 'SA15-205':('EX-Q3','partial pro-category components','Keep the full historical cartesian/base-change claim separate from the verified order-shift, contraction and bounded-shift category statements.'),
}

proposals=[]
for src in source:
    sid=src['source_id']; original=inv[sid]; pids=[p for p in src['packet_ids'].split(';') if p]
    for p in extras[sid]:
        if p not in pids:pids.append(p)
    relation=src['scope_relation']; reason=src['reason']; accepted=False
    suffix=sid[len(prefix):] if sid.startswith(prefix) else ''
    if suffix in special:
        extra,relation,reason=special[suffix]
        if extra and extra not in pids:pids.append(extra)
        accepted=relation.startswith('exact') or relation=='source assertion corrected'
    elif relation in exact_scopes:accepted=True
    elif set(pids)&full_extra:
        accepted=True; relation='exact added component now printed'; reason+=' The separately frozen extra packet and both current derivations now supply the formerly missing explicit component.'
    elif src['source_type'] in ('draft result','paper') or sid.startswith(('DRAFT_RESULT:','BODY:','S:','FINDING:')):
        accepted=bool(pids) and not any(p.startswith('CI-') or p=='DOC-1' for p in pids)
    elif sid.startswith('IDEA:'):
        accepted=bool(pids) and not any(p.startswith('CI-') for p in pids)
        reason+=' Physical IDEA version is retained; the proposal concerns its listed mathematical components, not deletion of a duplicate.'
    documentary=any(x in relation for x in ('documentary','source-identity mismatch','historical proof proposal','historical computation','historical diagnostic','historical audit','cancelled-source','source-reading','reading gate','formula discrepancy'))
    if documentary:accepted=False
    if not pids or any(p.startswith('CI-') for p in pids):accepted=False
    if sid=='DRAFT_RESULT:CLF2025:PD_GLUING':
        accepted=False; relation='mathematical gluing covered; formalization claim separate';reason='The printed mathematical gluing assertion is credited. A claim about the state of a formal software development is documentary and is not certified by these reproofs.'
    labs=list(dict.fromkeys(l for p in pids for l in labelmap.get(p,[])))
    credit='; '.join(dict.fromkeys(credits[p] for p in pids if p in credits))
    status=''
    if accepted:
        status='known, cited' if pids and all(p in known_packets for p in pids) else 'proved'
        if relation=='source assertion corrected':status='false as stated; corrected statement proved'
    # Correction FINDING rows state the *valid correction*, not the false paper text.
    if sid.startswith('FINDING:') and accepted:status='proved'
    if pids==['DP-6']:status='known, cited' if accepted else ''
    gate='root full-chapter referee and final build/label verification required'
    if not accepted:gate='whole-row scope/source gate remains; no settled status proposed; '+gate
    missing=[x for x in labs if x not in actual_labels]
    if missing:gate+='; writer labels not yet present in snapshot: '+','.join(missing)
    proposals.append({
        'source_id':sid,'inventory_row_id':original['row_id'],'packet_ids':';'.join(pids),
        'proposed_status':status,'proposal_state':'eligible after root acceptance' if accepted else 'retain pending whole-row disposition',
        'coverage_relation':relation,'printed_labels':';'.join(labs),'labels_present_at_snapshot':';'.join(x for x in labs if x in actual_labels),
        'coverage_reason':reason,'credited_to':credit,'source_location':original['source_location'],
        'source_recorded_status':original['source_recorded_status'],'current_inventory_status':original['status'],
        'historical_checks':original['checks'],'library_number':original['library_number'],'library_survivor':original['library_survivor'],
        'source_statement':src['source_statement'],'current_qualification':original.get('current_proposed_statement',''),
        'proof_records':';'.join('records/'+p for p in proofs),'source_check_records':'records/CHAPTER01_EXTRA_SOURCE_CHECKS.json; records/ROOT_CHAPTER01_FETCHES.json; current chapter exact citations',
        'remaining_gate':gate,'applied_to_main_inventory':'false',
    })

# Register actual new public-source corrections. Their rows are pending, not
# backdated indexed eids, and their current proposals are separate records.
new_specs=[{
 'source_id':'CURRENT_CORRECTION:Stacks07LJ:characteristic-two-detector','row_id':'TA-C-STACKS07LJ-P2',
 'label':'prop:pd-binary-detector','source_location':'Stacks Project Example 60.22.1, Tag 07LJ, displayed formula for gamma_p(z); opened 2026-12-05; https://stacks.math.columbia.edu/tag/07LJ',
 'source_sha256':'8122ec166dbba6aba537241119fb97f738c98cdb7d4356a567744d70710b2197',
 'statement':'In the displayed finite detector over F_2, for z=ax^2+bxy+cy^2+du+ev+fuv, the corrected operations are gamma_2(z)=au+cv+de uv, gamma_3(z)=(dc+ea)uv, gamma_4(z)=ac uv, and gamma_n(z)=0 for n>=5. The published gamma_p formula omits the de uv term when p=2 and fails PD addition at u+v. This correction proves only the characteristic-two detector, with uv nonzero; it does not certify the all-prime source assertions or the Dieudonne application.',
 'source_recorded_status':'Opened public Stacks formula has no de uv term at p=2; historical corrected all-prime detector rows remain separately retained.',
 'checks':'records/EXTERNAL_STACKS_07LJ_SOURCE_NOTE.md; records/EXTERNAL_STACKS_07LJ_CHECK.json; code/external_stacks_07lj_check.py; root acknowledged source correction and requested printed binary detector.',
 'credit':'Stacks Project Tag 07LJ Example 60.22.1; current characteristic-two correction with finite exact check and printed proof.',
},{
 'source_id':'CURRENT_CORRECTION:KKM2502.05956v2:universal-presentation-sign','row_id':'TA-C-KKMV2-PRESENTATION-SIGN',
 'label':'ex:pd-presentation-sign','source_location':'Kmail–Kozak–Miller, arXiv:2502.05956v2, §5, second displayed relation generating S immediately before Theorem 5.4; HTML display S5.Ex33 (file line 790); https://arxiv.org/html/2502.05956v2#S5.Ex33',
 'source_sha256':'fb6d4689bfa34a2f40c3a31994a3e0da76fa076aaecdc91ad563f03662baa33a',
 'statement':'The second universal-module relation displayed just before Theorem 5.4 is printed as 1 tensor gamma_n(a) - phi_n tensor a + sum_(i+j=n) gamma_i(a) phi_j tensor a. The mixed sum must have a minus sign, consistently with the valid full derivation formula in Lemma 5.2. For n=2 over Q on the free PD algebra on x, the printed relation maps to d(gamma_2(x))+x dx=2x dx, which is nonzero. The corrected relation maps to zero. This version-specific printing correction is separate from the already assigned missing specialized derivation term and Remark 6.4 indecomposable diagnostic.',
 'source_recorded_status':'Actual arXiv v2 HTML display has a plus sign before the mixed sum; full Lemma 5.2 has the sum on the other side. No assertion about a later publication version is made.',
 'checks':'records/ROOT_CHAPTER01_FETCHES.json; current v2 HTML read by inventory agent at S5.Ex33; root/architecture correction request; final integrated proof and root acceptance pending.',
 'credit':'Kmail–Kozak–Miller arXiv:2502.05956v2 §5; local presentation-sign correction, no novelty-priority assertion.',
}]
addition_path=REC/'INVENTORY_CURRENT_ADDITIONS.jsonl'
current_additions=[json.loads(x) for x in addition_path.read_text().splitlines() if x.strip()]
ids={x['source_id'] for x in current_additions}
for a in new_specs:
    row={k:a[k] for k in ['row_id','source_id','source_location','source_sha256','statement','source_recorded_status']}
    row.update(source='current correction',kind='correction',chapter_key='01',source_run='Current Tome II.A run, 2026-12-05',source_labels=a['label'],printed_label=a['label'],
      place='Chapter 01 / '+a['label'],proof_location='chapters/02_divided_powers_transport.tex#'+a['label'],status='current source correction identified; root referee/build acceptance pending',
      current_run_status='current derivation and source comparison recorded; not yet accepted',checks=a['checks'],credited_to=a['credit'],reason=a['statement'],routing_status='current chapter label reserved or drafted; final acceptance pending',routing_reason='Exact public-source correction requested by coordinator; no invented original eid.')
    if a['source_id'] not in ids:current_additions.append(row);ids.add(a['source_id'])
    proposals.append({'source_id':a['source_id'],'inventory_row_id':a['row_id'],'packet_ids':'new public-source correction','proposed_status':'false as stated; corrected statement proved','proposal_state':'eligible after root acceptance','coverage_relation':'exact version-specific correction','printed_labels':a['label'],'labels_present_at_snapshot':a['label'] if a['label'] in actual_labels else '',
       'coverage_reason':a['statement'],'credited_to':a['credit'],'source_location':a['source_location'],'source_recorded_status':a['source_recorded_status'],'current_inventory_status':row['status'],'historical_checks':a['checks'],'library_number':'','library_survivor':'','source_statement':a['statement'],'current_qualification':'version and prime restrictions retained','proof_records':a['checks'],'source_check_records':a['checks'],'remaining_gate':'root exact-source correction acceptance, full-chapter referee and final build/label verification','applied_to_main_inventory':'false'})
fresh_findings=[
 ('weaker-p-typical-relations','EX-Q2','counterexample',
  'On I=(epsilon) in F_p[epsilon]/(epsilon^2), the maps g_0=id, g_1=0, g_2=id and g_i=0 for i>=3 obey Frobenius semilinearity, additivity and the adjacent ordinary-power relations g_i(x)^p=c_i g_(i+1)(x), but fail the required p-fold PD iteration identity at epsilon. Thus this explicitly stated weaker relation list is insufficient. This does not identify or refute the overwritten manuscript list.'),
 ('bounded-shift-formalization','EX-Q3','construction',
  'For a fixed affine map R to A, a finite-order R-linear differential operator D:M to N of order at most r induces compatible left A-linear maps P^(n+r)(M) to P^n(N), independent in the bounded-shift category of increasing r. These maps compose and give a faithful functor. They extend to chain maps of the specified extra-vertex complexes in R-modules, not automatically in one common left A-module category.'),
 ('zero-limit-not-ar-zero','EX-Q3','counterexample',
  'The sequence X_n=Z with transition multiplication by a fixed prime p has inverse limit zero but is not AR-zero: every fixed-distance transition is multiplication by a nonzero p^r. Even sequences of finitely generated modules therefore are not generally recovered as AR objects from their inverse limits.'),
 ('inverse-limit-not-exact','EX-Q3','counterexample',
  'The levelwise short exact sequence 0 to p^n Z to Z to Z/p^n to 0, with inclusion, identity and quotient transitions, has a nonsurjective inverse-limit map Z to Z_p. Arbitrary inverse-limit exactness does not follow from the principal-parts contraction or bounded-shift formalization.'),
]
for key,section,kind,statement in fresh_findings:
    sid='CURRENT_DERIVATION:CH01:'+key
    row_id='TA-N'+hashlib.sha256(sid.encode()).hexdigest()[:12]
    loc='records/PD_EXTRA_STATEMENT_ONLY_REPROOF.md, section '+section
    row=dict(row_id=row_id,source_id=sid,source='current derivation',kind=kind,statement=statement,
      source_location=loc,source_sha256=digest(REC/'PD_EXTRA_STATEMENT_ONLY_REPROOF.md'),source_run='Current Tome II.A statement-only reproof worker, 2026-12-05',
      source_recorded_status='Current statement-only worker gives a direct argument in the named section; exact exposure declaration and hash retained.',
      chapter_key='01',place='Chapter 01 supplementary scope diagnostics / final printed placement pending',printed_label='',
      status='current derivation recorded; integrated placement and root acceptance pending',current_run_status='Fresh statement-only derivation retained; no completed chapter acceptance claimed',
      proof_location=loc,checks='records/PD_EXTRA_STATEMENT_ONLY_REPROOF.md; no source proof exposure before derivation reported by that worker; current inventory registration is documentary',
      credited_to='Current elementary rederivation; no assertion of historical novelty or formal verification',
      reason='Explicit new mathematical statement in the preserved current reproof record. Kept separate from the broader historical question and from root acceptance of the printed chapter.',
      routing_status='provisional supplementary Chapter 01 placement',routing_reason='Precise diagnostic or construction supports the boundary of the current pro/PD claims; final label remains to be assigned.')
    if sid not in ids:current_additions.append(row);ids.add(sid)
    proposals.append({'source_id':sid,'inventory_row_id':row_id,'packet_ids':section,'proposed_status':'','proposal_state':'retain pending whole-row disposition','coverage_relation':'explicit current derivation; final placement not yet assigned','printed_labels':'','labels_present_at_snapshot':'',
      'coverage_reason':statement,'credited_to':row['credited_to'],'source_location':loc,'source_recorded_status':row['source_recorded_status'],'current_inventory_status':row['status'],'historical_checks':row['checks'],'library_number':'','library_survivor':'','source_statement':statement,'current_qualification':'The unidentified historical relation list/full cartesian pro-category theorem remains separate.','proof_records':loc,'source_check_records':'records/CHAPTER01_EXTRA_SOURCE_CHECKS.json for scope boundaries only','remaining_gate':'exact printed placement and full-chapter referee/root acceptance; no source theorem identity inferred','applied_to_main_inventory':'false'})
write_jsonl('INVENTORY_CURRENT_ADDITIONS.jsonl',current_additions)

# Two all-prime indexed statements have only a p=2 match. Retain the full row.
for sid in ['E:RESEARCH_SA17:B:finite-PD','E:VOL_III_B_CRYSTALS:lem-dieu-finite-detector']:
    r=inv[sid]
    proposals.append({'source_id':sid,'inventory_row_id':r['row_id'],'packet_ids':'binary detector supplement','proposed_status':'','proposal_state':'retain pending whole-row disposition','coverage_relation':'p=2 specialization only','printed_labels':'prop:pd-binary-detector','labels_present_at_snapshot':'prop:pd-binary-detector' if 'prop:pd-binary-detector' in actual_labels else '',
      'coverage_reason':'The indexed statement quantifies over every prime. Chapter 1 proves only the characteristic-two specialization and does not prove its Dieudonne application. Do not mark the all-prime row settled or emit an unqualified exact library link.',
      'credited_to':'Source all-prime detector retained; current binary correction credited to Stacks 07LJ comparison','source_location':r['source_location'],'source_recorded_status':r['source_recorded_status'],'current_inventory_status':r['status'],'historical_checks':r['checks'],'library_number':r['library_number'],'library_survivor':r['library_survivor'],'source_statement':r['statement'],'current_qualification':'p=2 only','proof_records':'records/EXTERNAL_STACKS_07LJ_SOURCE_NOTE.md','source_check_records':'records/EXTERNAL_STACKS_07LJ_CHECK.json','remaining_gate':'all-prime current proof and application not covered by this chapter','applied_to_main_inventory':'false'})
write_tsv('INVENTORY_CHAPTER01_ACCEPTANCE_PROPOSALS.tsv',proposals)
write_jsonl('INVENTORY_CHAPTER01_ACCEPTANCE_PROPOSALS.jsonl',proposals)

# Actual source mathematics, not keyword occurrence, determines these routes.
route_rules={
 'E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-082':('02','Restricted/unrestricted PD sites and formal-smoothness comparison; not ordinary algebraic PD construction.'),
 'E:DOSSIER_CRISTAUX_DESCENTES:SA15-41':('02','Objects and coverings of a restricted PD site, with unchosen local retractions; this is a site-comparison statement.'),
 'E:DOSSIER_CRISTAUX_DESCENTES:D12-534':('A','Regular local factoriality and Picard group of a punctured spectrum; factoriality here does not concern divided factorial operations.'),
 'E:DOSSIER_CRISTAUX_DESCENTES:D12-636':('A','Historical EGA numbering and Kaplansky/Auslander–Buchsbaum attribution for local factoriality; retained ancillary mathematical history.'),
 'E:DOSSIER_CRISTAUX_DESCENTES:LINK:074':('13','Continuous differentials and completed transitivity are formal-completion inputs; exact statement placement remains pending.'),
 'E:DOSSIER_CRISTAUX_DESCENTES:SOURCE:FGA190erratum':('B','Identifier/text mismatch: actual text is an EGA IV4 source-check event on factoriality and etale integral closure, not the named FGA statement.'),
 'E:DOSSIER_CRISTAUX_DESCENTES:SOURCE:RVW2019':('B','Identifier/text mismatch: actual text is a Pepin 2012 source-check event on Picard/semi-factorial models.'),
 'E:DOSSIER_DE_RHAM:REF:GarvinEtAl1998':('15','Actual check-event text names Bachmann–Burklund 2026 reconstruction, not the ref-id authors. Retain identity mismatch and simplicial reconstruction context.'),
 'E:DOSSIER_DE_RHAM:REF:NagpalSnowden2017':('15','Actual event concerns Horel derived cosimplicial binomial models; source-id mismatch retained.'),
 'E:DOSSIER_DE_RHAM:REF:Sullivan1975':('15','Actual event concerns Richter–Sagave strict commutativity and derived models; source-id mismatch retained.'),
 'E:DOSSIER_DE_RHAM:SA08-408':('16','Cancelled odd/even graded PD extension and missing square-zero conditions belong to integral graded repairs.'),
 'E:DOSSIER_DE_RHAM:SA08-C153':('16','Free alternating graded Gamma(M0) tensor exterior(M1) algebra, including its grading signs and base PD ideal.'),
 'E:DOSSIER_DE_RHAM:SA08-C255':('17','Convolution PD operations on Hom from a cocommutative coalgebra; nonflat obstruction retained.'),
 'E:DOSSIER_DE_RHAM:SA08-C258':('17','Divided coproduct and convolution quotient proposal; exact co-PD structure remains unspecified.'),
 'E:DOSSIER_DE_RHAM:SA08-C261':('11','Principal-parts extension as obstruction to a holomorphic connection; ambiguous line-bundle notation remains a reading gate.'),
 'E:DOSSIER_DE_RHAM:SA08-C904':('14','Rational symmetric invariants/coinvariants and Gamma comparison; factorial-denominator restriction and withdrawn integral construction retained.'),
 'E:DOSSIER_DE_RHAM:arithmetic_checks':('B','A historical multi-topic executed check-event, not a separately asserted PD theorem; full event is retained.'),
 'E:DOSSIER_DE_RHAM_REF:SGA7IX1972:12.1and12.1.11':('05','Relative Picard quotient over a strictly local trait under factoriality and multiplicity hypotheses.'),
 'E:POLISH_CRISTAUX:lem:snc-coordinate-algebra':('13','SNC formal coordinate rings and negative Laurent principal parts; unrelated to universal differential-operator principal parts.'),
 'E:RESEARCH_SA08:A-006':('16','General PD triples and cohomology of simplicial sets; not ungraded free PD initiality.'),
 'E:RESEARCH_SA08:A-010':('16','Alternating graded divided powers on Gamma(V) tensor exterior(W), with exterior signs.'),
 'E:RESEARCH_SA08:A-011':('16','Descent of graded cochain divided powers to cohomology without factorial cancellation.'),
 'E:RESEARCH_SA08:A-013':('16','Weight-dependent divided-power operations on cohomology and limitations of scalar formulas.'),
 'E:RESEARCH_SA08:A-016':('16','Obstruction to a strict simplicial filtered DGA with numerical-polynomial degree-zero algebra.'),
 'E:RESEARCH_SA08:A-019':('15','Derived/cosimplicial binomial model comparisons and their categories.'),
 'E:RESEARCH_SA08:B-02':('17','Classification of PD operation automorphisms, omitted compatibility and corrected parameters.'),
 'E:RESEARCH_SA08:B-03':('17','Completed PD automorphism parameters, topology and group law.'),
 'E:RESEARCH_SA08:B-12':('17','PD substitution monoid, units and square-zero intersection.'),
 'E:RESEARCH_SA08:sa08:C24':('15','Koszul-signed shuffle/bar algebra and free graded PD generators in relative models.'),
 'E:RESEARCH_SA08:sa08:D025':('16','Derived divided-power deshearing and failure of every positive uniform shift.'),
 'E:RESEARCH_SA08:sa08:D026':('16','Filtered numerical-polynomial derived lift and associated graded limitation.'),
 'E:RESEARCH_SA08_C3_D031:A-CS':('15','Common strict admissible simplicial PD de Rham sources; source records an open construction problem, not an ordinary free-PD theorem.'),
 'E:RESEARCH_SA08_C3_D031:A-S09-11':('15','Homology of a cellular simplicial PD resolution and failure of fixed slope.'),
 'E:RESEARCH_SA08_C3_D031:A-S09-15':('16','Binomial Rees specialization and quadratic lift obstruction.'),
 'E:RESEARCH_SA08_C3_D031:A-S09-19':('15','Common partial simplicial source retaining integral exactness in low simplicial degrees.'),
 'E:RESEARCH_SA08_C3_D031:AT13':('15','Strict simplicial PD-DGA maps and coefficient-tail horizontal retraction.'),
 'E:RESEARCH_SA08_C3_D031:AT16-comparison':('15','Actual comparison map to a two-term tail presentation in a simplicial PD model.'),
 'E:RESEARCH_SA08_C3_D031:B001':('15','Refutation of unrestricted lifting for cochain complexes and square-zero PD ideals.'),
 'E:RESEARCH_SA08_C3_D031:B004':('15','Universal lifting characterized by contractibility and K-projectivity of complexes.'),
 'E:RESEARCH_SA08_C3_D031:IC01':('15','Brutal cochain truncation and pullback splice for complexes of simplicial modules.'),
 'E:RESEARCH_SA09:A1.5':('14','Independence of a tensor/polynomial-law category unit axiom; not representability of a single polynomial law.'),
 'E:STACKS_EXT_01:section-scope':('02','Ordinary singular coherent coefficient-category comparison, flatness and base hypotheses; broader than rational smooth transport.'),
 'E:VOL_III_B_CRYSTALS:cor-pd-additive-quotients':('17','Exact reconstruction through graded Serre quotients in the PD automorphism chapter.'),
 'E:VOL_III_B_CRYSTALS:lem-nf-bases':('16','Filtered numerical-cochain module bases and factorial numerators; not the finite initial coefficient-ring normal form.'),
 'E:VOL_III_B_CRYSTALS:lem-pd-graded-unit':('17','Nilpotence of positive homogeneous components of a graded unit, used in operation automorphisms.'),
 'E:VOL_III_B_CRYSTALS:prop-lift-exact':('15','Hom-complex obstruction, torsor of lifts, contractibility and K-projectivity criteria.'),
 'E:VOL_III_B_CRYSTALS:thm-pd-cohomology':('17','Completed cochain cohomology and the triangular action of operation automorphisms.'),
 'E:VOL_III_B_CRYSTALS:thm-pd-continuous':('17','Continuous PD automorphism group parameters and representability; not a canonical scalar PD cutoff.'),
 'E:hua-hexagon-2611.00125v3:lem:136-identite':('16','Weighted binomial product identity used for numerical cochains, with truncated-subtraction boundary.'),
 'E:literature:SGA3I':('04','Quotient and torsor for finite-kernel homomorphisms of groups over an Artinian local base.'),
 'E:literature:SGA3II':('04','Lifting multiplicative-type subgroups over nilpotent thickenings, including commutative uniqueness.'),
}
routes=[]
for sid,(chapter_key,reason) in route_rules.items():
    assert sid in inv,sid
    routes.append({'source_id':sid,'set':{'chapter_key':chapter_key,'place':'Chapter '+chapter_key+' / exact statement placement pending','routing_status':'original Chapter 01 keyword route corrected by source statement; destination provisional','routing_reason':reason}})
write_jsonl('INVENTORY_CHAPTER01_ROUTE_CORRECTIONS.jsonl',routes)
write_tsv('INVENTORY_CHAPTER01_ROUTE_CORRECTIONS.tsv',[{'source_id':x['source_id'],'old_chapter':'01','new_chapter':x['set']['chapter_key'],'reason':x['set']['routing_reason'],'source_location':inv[x['source_id']]['source_location'],'source_statement':inv[x['source_id']]['recovered_statement'] or inv[x['source_id']]['statement'],'status_change':'none'} for x in routes])

exact=[]
for sid,lab,scope in [
 ('E:RESEARCH_SA15:thm:DE-PD-pi','prop:pd-single-operation','Same ideal-level p-operation criterion for every Z_(p)-algebra, including p=2 and torsion; old proof integrality slip repaired, theorem classical.'),
 ('E:RESEARCH_SA17:B:PD-bounds','thm:pd-canonical-weight','Same-eid strengthened integration form: arbitrary Z_(p)-algebras, exact weight bound and optimal cutoff; includes original complete-ring statement. Preserve original versus integration version.')]:
    r=inv[sid];exact.append({'source_id':sid,'library_number':r['library_number'],'library_url':r['library_url'],'printed_label':lab,'printed_number':'','printed_page':'','scope_match':scope,'link_eligibility':'exact result-to-library match proposed; root referee/build acceptance and aux numbers pending','source_location':r['source_location'],'library_survivor':r['library_survivor']})
write_tsv('INVENTORY_CHAPTER01_LIBRARY_LINKS_PROPOSED.tsv',exact)
manifest={'state':'proposal only; no root LIBRARY_LINKS mutation','exact_matches':exact,'partial_matches_excluded':[{'source_id':x['source_id'],'library_number':x['library_number'],'printed_label':'prop:pd-binary-detector','reason':'all-prime source versus p=2 printed specialization'} for x in proposals if x['coverage_relation']=='p=2 specialization only'],
 'other_match_review':'The 224-row source/packet reconciliation has exactly two numbered library rows. Additional keyword candidates for principal parts, canonical PD and gamma_p were read: Laurent principal-parts/weak-formal results, PD torsion-free Dieudonne classes, and graded/cochain operations do not state the current Chapter 1 theorem. No further exact match established.',
 'chapter_snapshot_sha256':digest(chapter),'proof_records':proof_receipts,'packet_records':packet_receipts,'required_final_step':'After integrated chapter acceptance parse final TOME.aux (and WITH_HIS_TEXT aux separately) for printed numbers/pages; never infer chapter numbers from source library numbering.'}
(REC/'INVENTORY_CHAPTER01_LIBRARY_LINK_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
gaps=[r for r in proposals if not r['proposed_status']]
write_tsv('INVENTORY_CHAPTER01_ACCEPTANCE_GAPS.tsv',gaps)
summary={'proposal_rows':len(proposals),'eligible_status_counts':dict(collections.Counter(r['proposed_status'] for r in proposals if r['proposed_status'])),'whole_row_gates':len(gaps),'new_pending_correction_rows':len(new_specs),'new_pending_derivation_rows':len(fresh_findings),'route_corrections':len(routes),'exact_library_matches':len(exact),'partial_library_matches_excluded':2,'statuses_promoted':0,'chapter_snapshot_sha256':digest(chapter),'proof_records':proof_receipts,'packet_records':packet_receipts,'root_acceptance_required':True}
(REC/'INVENTORY_CHAPTER01_PROPOSAL_COUNTS.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
