#!/usr/bin/env python3
"""Append-only recovery of 46 boundary witnesses and six mixed structural cases.

This reproduces exact bounded witnesses for a source-informed documentary audit.
It neither proves the statements nor converts the reader into a clean proof worker.
"""
from pathlib import Path
import csv
import datetime
import hashlib
import json
import re

B = Path(__file__).resolve().parents[1]
W = B.parent
D = B / 'records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05'
OUT = B / 'records/CH04_EXCEPTIONAL_SCOPE_RECOVERY_2026-12-06.json'
TAB = B / 'records/CH04_EXCEPTIONAL_SCOPE_RECOVERY_2026-12-06.tsv'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def fsha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def canon(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

def readtsv(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def quoted_fields(s, names):
    out = {}
    for k in names:
        m = re.search(r'"' + re.escape(k) + r'"\s*:\s*("(?:\\.|[^"\\])*")', s)
        if m:
            out[k] = json.loads(m.group(1))
    assert set(out) == set(names), (names, list(out))
    return out

def source_ranges(rel, intervals, scope):
    p = W / rel
    lines = p.read_text().splitlines(keepends=True)
    blocks = []
    for first, last in intervals:
        assert 1 <= first <= last <= len(lines)
        s = ''.join(lines[first-1:last])
        blocks.append({'lines_inclusive': [first, last], 'text': s, 'sha256': sha(s.encode())})
    return {'kind': 'bounded original source ranges', 'source_path': rel,
            'source_sha256': fsha(p), 'read_scope': scope, 'blocks': blocks}

def main():
    if OUT.exists() or TAB.exists():
        raise SystemExit('Append-only target already exists; inspect before retrying.')
    boundary = {r['row_id']: r for r in readtsv(D/'MASTER_BOUNDARY_OCCURRENCES.tsv') if not json.loads(r['unit_ids'])}
    structural = {r['candidate_id']: r for r in readtsv(D/'STRUCTURAL_OCCURRENCES.tsv') if not json.loads(r['unit_ids'])}
    assert len(boundary) == 46 and len(structural) == 6
    current = {}
    with (B/'INVENTORY.tsv').open(newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['row_id'] in boundary:
                current[r['row_id']] = r
    assert set(current) == set(boundary)
    for k, r in current.items():
        assert sha(r['statement'].encode()) == boundary[k]['source_statement_sha256'], k
    rows = []

    def add(k, home, disposition, reason, gate, witness):
        old = boundary[k]
        now = current[k]
        rows.append({'pool': 'master_boundary', 'occurrence_id': k, 'source_id': old['source_id'],
          'home': home, 'disposition': disposition, 'scope_reason': reason, 'remaining_gate': gate,
          'source_statement_sha256': old['source_statement_sha256'],
          'source_statement_characters': int(old['source_statement_characters']),
          'original_occurrence': old,
          'current_metadata': {key: now.get(key, '') for key in ['source','source_id','kind','place','printed_label','credited_to']},
          'current_status_sha256': sha(now.get('status','').encode()),
          'current_checks_sha256': sha(now.get('checks','').encode()),
          'witness': witness, 'mathematical_admission': False,
          'independent_proof_claim': False})

    c44 = source_ranges('source/runs/grothendieck_archive_transcription_20261110/research_returns/C44_POS_final_20261122T1020Z_unzipped/C44_POS.tex',
                        [(33249,33358)], 'Complete theorem declaration, no following proof; read in tool chunk 04a1b7.')
    raw = current['IDX-00325']['statement']
    full = c44['blocks'][0]['text']
    c44['retained_raw_is_literal_prefix'] = full.startswith(raw)
    c44['retained_raw_is_whitespace_normalized_prefix'] = re.sub(r'\s+',' ',full).startswith(re.sub(r'\s+',' ',raw))
    add('IDX-00325','Chapter16; Chapter4 axes/positivity dependency','full formal witness recovered',
        'Five separate clauses are retained: vertical numerical correction/radical annihilation/admissibility; Lefschetz-pencil specialization injectivity eliminating correction terms with ambient sign conditional on 032/Milne; whole homological height quotient ambient-orthogonal-axis splitting with radical statement conditional on positive axis; threefold Albanese splitting and negative trace part, characteristic-zero Zhang sign and finite-cover negative examples; abelian-fourfold separable unramified-cover primitive correction with remaining new trace-kernel sign gate. This is not an unconditional all-special-axis or all-closed-cover positivity theorem.',
        'Referenced H9 definitions and the declared external/positivity hypotheses remain substantive; a complete declaration is not a proof or admission.', c44)

    hua = {
      'IDX-02081': ('Chapter4','Classical lowering normalization on a characteristic-zero primitive Lefschetz string: D Lx=(n-i)x; dividing by n-i gives x. Endpoint range and primitive setup are inherited, not silently extended.', 'Standalone endpoint/setup definitions must accompany any extracted target.'),
      'IDX-02085': ('Chapter4','Conditional subring criterion assumes both Hard-Lefschetz corner inverses, L in the subring, and separately the primitive idempotent decomposition with literal image condition p_jb in L^b p_j0 E. Do not merge this with a stronger assertion deriving that decomposition from the inverse hypotheses.', 'Primitive decomposition/image-condition hypothesis remains explicit.'),
      'IDX-02087': ('Chapter4','Counterexample in M2(R), R nonzero commutative: L=e21 and the lower-triangular subring contain the primitive diagonal projectors but no lowering inverse. It refutes insufficient inverse hypotheses, not the complete corner-inverse criterion.', 'Original audit file is unavailable; complete retained hypothesis/conclusion strings are the witness.'),
      'IDX-02097': ('Chapter4','Module/ring construction uses V,W, alternating phi,psi and symmetric Q; finite-dimensional V over a field enters the Hard-Lefschetz clause. Associativity is said equivalent to a four-variable identity, Hard Lefschetz to nondegenerate phi, and middle nondegeneracy to nondegenerate Q. The actual identity and full multiplication law are absent from this retained record.', 'Four-variable identity and multiplication law remain unavailable; this is not a standalone theorem statement.')}
    for k,(home,reason,gate) in hua.items():
        add(k,home,'complete retained JSON statement fields',reason,gate,
            {'kind':'selected complete quoted fields from retained master witness',
             'fields':quoted_fields(current[k]['statement'],['hypotheses','conclusion','scope']),
             'read_scope':'Fields read in chunk0239b2. The inherited scope may report earlier primary reading; it is not this worker primary reading.',
             'original_named_audit_file_supplied':False})

    mixed = {
      'IDX-05423':('Chapter4','Both corner equations and a separately assumed primitive decomposition/image condition must remain. The source module-free headline exceeds those stated hypotheses; SL-08 is a distinct ledger obligation.','Original findings TSV unavailable; complete retained record only.'),
      'IDX-05426':('Chapter4','Six-dimensional example has rank-one middle pairing and lies outside the Poincare/Gorenstein setting. L is Hard Lefschetz while L-prime is not despite equal top power. Earlier framing was withdrawn; unrelated SA07-213 must not be reattached.','No Poincare/Gorenstein counterexample follows.'),
      'IDX-05427':('Chapter4','Exterior contraction has coefficient n/factorial obstruction; distinguish it from the abstract normalized integral ring product Mat_(n-i+1)(Z), with allowed indices up to n-i. The rank-one integer-weight inference needs characteristic zero.','No universal integral geometric inverse is obtained from the abstract normalized operator algebra.'),
      'IDX-05428':('Chapter4','Weak-to-strong implication is explicitly unverified. Even-dimensional reduction needs the next A-double-prime and A0 on the hyperplane. A hyperplane section of X times X is not Y times Y.','No automatic dimension induction or completed implication is admitted.'),
      'IDX-05460':('Chapter7 / Chapter11; Chapter6 comparison','Dated 2026 CM-Hodge and abelian-Tate claims concern the full-correspondence Weil band, distinguished from the divisor-only Lefschetz category. They do not assert Tate for arbitrary varieties.','Primary-opening assertions are inherited; theorem date/version and exact ambient assumptions remain.'),
      'IDX-05514':('Chapter13 / Chapter5','Independence of homological equivalence gives a sufficient implication to C6, with algebraic homogeneous representative and cohomological idempotence. There is no converse and no Chow idempotence. The motivated extension requires a separate inverse-expression construction.','Keep the implication one-way and realization-level idempotence explicit.'),
      'IDX-05522':('Chapter13','Prime-independent unramifiedness/finite inertia is the stated scope. Rationality, not CM-Hodge, is the input; a change of generator occurs.','No full compatibility of nonzero-monodromy Weil-Deligne data follows.'),
      'IDX-05558':('Chapter5 / Chapter6 / Chapter13','R7 uses a homological quotient, D, positivity and a semisimple envelope. It is not a faithful Chow realization. Koszul symmetry and genuine duality identities are required; thick levels split only in the semisimple setting; effective internal Hom(Q(-1),Q)=0 differs from Q(1) after Tate inversion.','The retained record includes inline arguments, now exposed; no clean independent reproof claim.'),
      'IDX-05563':('Chapter3; Chapter6 use','Finite-criterion/minimal-rectangle/Kimura statement preserves conditional C-plus and the separate unconditional scalar criterion, with effectiveness qualification. No arbitrary vanishing or C-plus is inferred. Historical OPEN wording is history, not a reversal of later exact admission. Existing prop:ch03-minimal-rectangle-kimura is retained.','Inline partial-trace/Kimura argument is exposed; scope is checked against the exact admitted variant, not all historical headlines.'),
      'IDX-05569':('Chapter13; Chapter4 input control','Radical-kernel formula is not nondegeneracy. A Q5 isotropic line illustrates the rational-origin gap; an abelian-motive isomorphism does not identify a geometric polarization. Saito/Milne hypotheses are separate.','Rational origin and polarization/positivity inputs are not removed.'),
      'IDX-05571':('Chapter13','Global primitive squarefreeness plus mixed D is sufficient. Cross-component coincidences and power coincidences under finite extension must be excluded.','No universal alteration-transfer theorem without those hypotheses.')}
    for k,(home,reason,gate) in mixed.items():
        add(k,home,'complete retained mixed audit record',reason,gate,
            {'kind':'complete retained master record', 'text':current[k]['statement'],
             'read_scope':'Fully displayed in chunk33ab2e; eleven records. Inline arguments, when present, are exposure. Original named TSV/CSV not supplied.'})

    refs = {
      'IDX-08125':('Chapter9; Chapter4','Beauville2008: rational SL2 correspondence action; retain Beauville grade range p+q versus g+s. Unshifted injectivity requires extra vanishing.'),
      'IDX-08126':('Chapter9; Chapter4','Beauville2010: preserve this bibliographic version separately from Beauville2008 even where the retained scope is equal; rational action and shifted grade range only.'),
      'IDX-08128':('Chapter3','Beauville-Voisin Theorem1: distinguished zero-cycle on K3; not an arbitrary pg=0 surface theorem.'),
      'IDX-08134':('Chapter12','Bhatt-de Jong Theorem0.1, pp833-834: local Picard theorem with exact characteristic hypotheses.'),
      'IDX-08234':('Chapter12','Grothendieck-Mumford letter46, 20November1968, p151: local-cycle source obligation.'),
      'IDX-08237':('Chapter4','Grothendieck1969 standard conjectures, sections1-4 pp193-199: algebraic cohomology must not be identified with cycles modulo algebraic equivalence.'),
      'IDX-08253':('Chapter5; Chapter4','Jannsen1992 Theorem1, Lemma2, Remark3, Corollaries1-2 pp447-452: numerical semisimplicity; the homological claim has separate Kunneth hypotheses.'),
      'IDX-08270':('Chapter9; Chapter4','Kunnemann1993 Theorems5.1-5.2 p96, base assumptions p87: rational relative Chow motives over the specified smooth quasi-projective connected base and classical lowering. Not a universal integral lowering theorem.'),
      'IDX-08279':('Chapter2 / Chapter3','Milne1982 Roitman Theorem0.1 pp271-272: preserve the exact torsion and characteristic qualifiers.'),
      'IDX-08295':('Chapter3; Chapter4 negative control','Mumford1969 section2 p200: infinite-dimensional CH0; no conversion into a standard-conjecture counterexample.'),
      'IDX-08314':('Chapter12; Chapter4','Patel-Ravindra2014 Conjectures1.1-1.3 and Theorem1.4 pp2-3: Chow weak Lefschetz is not every strict local convention.'),
      'IDX-08320':('Chapter10','Deligne1968 Proposition1.2, Theorem1.5, section2, Proposition2.4: relative Hard-Lefschetz splitting with its hypotheses, not arbitrary-complex splitting.'),
      'IDX-08336':('Chapter7 / Chapter11','Milne report2026 Theorem3.1, November5 talk/November9 report: bibliographic report, not this worker independent proof of the October CM theorem.'),
      'IDX-08378':('Chapter2','SGA6 XIII Theorem4.6, Theorem5.1, Proposition5.2: Picard finiteness; any new primary verification must use the supplied LaTeX.')}
    for k,(home,reason) in refs.items():
        add(k,home,'bibliographic known-input occurrence, not a new theorem',reason,
            'Citation/locator/scope metadata only; inherited primary-read assertions are not this worker readings.',
            {'kind':'selected complete bibliographic strings',
             'fields':quoted_fields(current[k]['statement'],['citation','locators','scope']),
             'read_scope':'Three complete fields read in chunk0239b2; no external primary text opened for this recovery.'})

    ideas = {
      'CR18':('Finite relative-Frobenius system on a maximum stable-rank open, constant torsion correction, point-count traces and effective degree bound/obstructions. Sharp projective threshold d=n+2; P2 in characteristic2 coarse471 versus all-node9; alpha-height defect at least a-1.', 'No passage from stable point-count data to family monodromy is automatic.'),
      'CR17':('Keep rational, integral and Frobenius-bijective restriction distinct. Corrected relative-complex stable sequence has both adjacent torsion defects. Examples include F5 cubics of ranks1 and0, Enriques times P1 absolute/relative distinction, and ordinary Artin-Schreier curves with arbitrary relative kernel rank.', 'Not the Chapter4 abstract normalized integral operator algebra.'),
      'CR20':('Failure of a full integral theorem through nonsaturation or noninjectivity, with exact positive-degree repairs and limits on lifting/rational conclusions. All-prime Raynaud-root times P1 gives free-cokernel defects from degree2; iterated characteristic2 kernels are (W/2)^2602, W/2, 0 in degrees1,2,at least3.', 'Retain the exact source constructions and characteristic/degree ranges; no universal integral Hard Lefschetz.'),
      'CR18-STABLE':('Unit reciprocal roots detect stable vanishing rank; numerical constancy does not imply family monodromy. Over F5 the polynomials 1+3T+5T^2 and 1+5T^2 have different stable rank despite the same Betti number.', 'Point-count/stable-rank statement, not monodromy classification.')}
    idea_groups = {}
    for k,old in boundary.items():
        if not k.startswith('IDEA-'):
            continue
        rel,num,ideaid = old['source_id'].rsplit(':',2)
        p = W/'source'/rel
        rs = readtsv(p)
        found = [r for r in rs if r['id']==ideaid]
        assert len(found)==1
        record=found[0]
        physical=p.read_text().splitlines()
        assert physical[int(num)-1].split('\t')[0] == ideaid
        assert set(record)=={'id','cotes_scans','section','what_the_reader_learns','example_and_what_it_computes'}
        rh=sha(canon(record).encode());idea_groups.setdefault(rh,[]).append(k)
        reason,gate=ideas[ideaid]
        add(k,'TomeA integral crystalline Lefschetz; Chapter13 Frobenius/stable-monodromy cross-reference',
            'IDEA occurrence; exact five-field source row recovered',reason,gate,
            {'kind':'complete five-field IDEA table row','source_path':str(p.relative_to(W)),
             'source_sha256':fsha(p),'physical_line':int(num),'fields':record,
             'all_fields_canonical_sha256':rh,'read_scope':'All five fields read in chunk04a1b7. Duplicate grouping requires literal equality of all five fields, not just id.'})
    assert sum(map(len,idea_groups.values()))==11 and len(idea_groups)==4

    add('ADD-cde57ac6f6d8f385','Chapter4 distinct operator method; Chapter5 / Chapter13 applications',
        'complete mixed remark recovered',
        'For L_c=L_X+cL_Y, c=1,2, classical lowering satisfies Lambda_c=Lambda_X tensor1+c^{-1}(1 tensor Lambda_Y), hence 2Lambda_2-Lambda_1=Lambda_X tensor1. A second finite whole-product construction gives the factor involution from the two Hard-Lefschetz systems. This is classical lowering, not the normalized unit-step formula, and does not by itself establish algebraicity of all inverses.',
        'The full remark contains an inline argument and is source exposure, not a fresh independent proof.',
        source_ranges('source/volumes/VOL_III_A_MOTIVES/papers/ramification/VOL_III_A_MOTIVES_papers_ramification.tex',[(994,1022)],'Full mixed remark read in chunk33ab2e, including inline argument.'))

    findings=[
      ('FIND-d8a392b854f42d93','source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/NEW_FINDINGS_LEFSCHETZ_ROOT.md',[(11,11),(13,26),(28,33),(50,57)],
       'Chapter4 Hilbert-square dependency; Chapter10 wild quotient',
       'Characteristic2 involution sigma(x,y,z)=(x+y,y,z+x^2+xy), with origin tangent J2 plus1 and fixed line k e_x in the Jordan block, challenges the intermediate equivariant splitting/increase-after-blowup step in Biswas-Hogadi v1 Proposition3.1. It does not refute the existence theorem, fundamental-group theorem or Hilbert corollary; the separate classical Hilbert-square repair is referenced, not read here.',
       'Omitted lines35-49 blowup calculation and59-63 version search were not read. Inherited whole-primary-file reading is not this worker reading.'),
      ('FIND-158ccd2df2580704','source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/NEW_FINDINGS_LEFSCHETZ_ROOT.md',[(65,65),(67,80),(82,92)],
       'Chapter13 moments; Chapter4 selection dependency',
       'The printed approximate-moment error C Q^(w-1/2) is insufficient. Constant Q_ell(-1), weight2, trace Q and phi=Q on A1 give normalized second moment4 versus M2=1. The sufficient error is C Q^((w-1)/2), yielding normalized O(Q^(-1/2)). This does not refute the orthogonal-recognition result; reported source applications already use the correct exponent.',
       'Project-source finding and short computation are read, not a new primary-source audit.'),
      ('FIND-9d73bf794477f4fb','source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/NEW_FINDINGS_UNIT6_UNIVERSAL.md',[(81,89)],
       'TomeA Dieudonne theory; Chapter8 comparison',
       'Oda4.1 is a definition and4.2 a proposition; a Barsotti-Tate vector-group kernel is not finite although its coefficient module is finite locally free. Retain unipotent/multiplicative factors; FV=p^w is a display parameter, not Weil weight. Rank-one F=p^a,V=p^(w-a) is stable precisely for 0<=a<=w; Tate F=V=p^a has parameter2a; Frobenius degree p^g differs from rank A[p]=p^(2g). Geometric exterior FV=p^i is not an arbitrary integral Lefschetz inverse.',
       'Editorial/classical scope record, not a new theorem or new primary reading.'),
      ('FIND-c945a9b314c234c1','source/draft/HEXAGON_SERIES_II_MOTIVES_FINAL_20261203T1949Z/NEW_FINDINGS.md',[(15,25)],
       'Chapters1,4,7,11,13,16 and publication ledger; clauses retained separately',
       'Six clauses: typed CM-Hodge/Tate/abelian I; residual-plane splitting/rank-one algebraicity still OPEN; Artin dual/Euler; open-weight E2 versus Leray E3; realization-Hard-Lefschetz/incidence scalar/characteristic2/height/determinant normalizations; posted versus expanded manuscripts. The existing Chapter1 cor:primitive-intersection-sign covers only one clause. This source explicitly disclaims original-research status.',
       'A single existing label cannot absorb all six clauses; residual algebraicity stays OPEN.')]
    for k,path,ranges,home,reason,gate in findings:
        add(k,home,'bounded finding statement/scope recovered',reason,gate,
            source_ranges(path,ranges,'Bounded lines fully read in chunks33ab2e and6181bc; inline short computations are source exposure. No omitted proof or primary text is claimed read.'))

    specs={
      'STMT-bfdac1743e79b687':(1102,1108,'Chapter7; Chapter4 dependency','Concrete CM-fourfold example: F=Q(alpha), alpha^4-5alpha^2+alpha+1, totally real with S4 normal closure; K=Q(i), D=FK; simple CM fourfold End0=D with balanced K-type. The two-dimensional rational exterior_K^4 H1 is Hodge(2,2), algebraic conditional on the cited 2026 CM theorem and has zero intersection with divisor products by K-multidegree.','The full example includes inline field and multidegree arguments; no independent proof or new primary verification.'),
      'STMT-635a1fdb3ac79c79':(1051,1057,'Chapter7; Chapter4 dependency','Same concrete CM-fourfold statement as the staged occurrence only after full literal block equality; preserve paper/stage versions separately. Two-dimensional Weil band and its distinction from divisor products require the stated CM input.','The full example includes inline arguments; exact duplicate text does not duplicate proof verification.'),
      'STMT-38338e77ec700aa0':(424,426,'Chapter4 exceptional Chern-relation method','Codimension-three example: x2=z and x1=(c1(N)-u)z; first coefficient L Gamma/b=-(u^2-c1u+c2)z. The top Chern relation, including c2, is essential.','Complete mixed example, not merely a theorem heading; coefficient conventions remain those of the source.'),
      'STMT-966f549fd8d7048a':(585,587,'Chapter4 negative control; Chapter2 equivalence comparison','For Y=V times P1 with V a very general complex quintic and polarization h+t, the whole primitive codimension-two space modulo algebraic equivalence is zero and C2 to C3 is an isomorphism, while the Griffiths example supplies nonzero numerical-but-not-algebraic classes. This is stronger than merely zero cohomological primitive space and is not D.','Full inline argument exposed; very-general complex hypothesis retained.'),
      'STMT-77de62c6d9202110':(695,726,'Chapter13; Chapter4 positivity input control','Exact radical formula does not imply nondegeneracy. The Q5 line generated by (1,i) for -x^2-y^2 with Frobenius2I exhibits the rational-origin issue, not a geometric counterexample. Abelian-motive isomorphism does not imply geometric-polarization compatibility; Saito/Milne inputs remain separate.','Rational-origin and polarization hypotheses not removed. Full mixed remark now read.'),
      'STMT-7e9df90f97d09450':(1067,1081,'Chapter13 sufficient criterion and novelty boundary','Saito Proposition5.4/Remark5.5 is an antecedent. Mixed D for V times S and globally squarefree primitive spectrum on S are sufficient; finite extension can merge eigenvalues and components can share them.','No alteration transfer removing the stated mixed-D/global-squarefreeness hypotheses.')}
    blocks={}
    for k,(first,last,home,reason,gate) in specs.items():
        old=structural[k]
        wit=source_ranges('source/'+old['source_file'],[(first,last)],
                          'Complete bounded mixed block read across chunks4f3c0a and33ab2e. Inline arguments are exposed; no following proof claimed read.')
        blocks[k]=wit['blocks'][0]['text']
        rows.append({'pool':'structural','occurrence_id':k,'source_id':old['source_label'],
                     'home':home,'disposition':'complete bounded mixed structural block recovered',
                     'scope_reason':reason,'remaining_gate':gate,
                     'source_statement_sha256':old['statement_sha256'],
                     'original_occurrence':old,'witness':wit,
                     'mapped_eids_limit':'Retained documentary aliases only, not equality or admission evidence.',
                     'mathematical_admission':False,'independent_proof_claim':False})
    cm_equal = blocks['STMT-bfdac1743e79b687'] == blocks['STMT-635a1fdb3ac79c79']
    assert cm_equal
    assert len(rows)==52 and len({r['occurrence_id'] for r in rows})==52
    fields=['pool','occurrence_id','source_id','home','disposition','scope_reason','remaining_gate','source_statement_sha256','witness_kind','mathematical_admission','independent_proof_claim']
    with TAB.open('x',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=fields,delimiter='\t');wr.writeheader()
        for r in rows:
            wr.writerow({**{k:r.get(k,'') for k in fields},'witness_kind':r['witness']['kind']})
    result={
      'saved_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'actor':'/root/blind_surface_final','model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
      'reasoning_effort':'not separately exposed','human_check':False,
      'purpose':'Source-informed documentary recovery and exact scope adjudication; no main proof, local proof, or chapter admission.',
      'interrupted_operation_check':'After runtime replacement, the intended reproduction script and both recovery outputs were verified absent before reconstruction. The earlier pending-exposure receipt remained byte-identical.',
      'earlier_exposure_receipt':{'path':'records/CH04_SCOPE_RECOVERY_PENDING_EXPOSURE_2026-12-06.json','sha256':fsha(B/'records/CH04_SCOPE_RECOVERY_PENDING_EXPOSURE_2026-12-06.json')},
      'append_only_correction':'The earlier exposure receipt said short prefixes of ten other findings/scope records; the actual count in chunk0239b2 was eleven. That frozen receipt is unchanged. All eleven retained records were subsequently read completely in chunk33ab2e.',
      'read_evidence':{'original_bounded_calls':['4f3c0a','0239b2','04a1b7','33ab2e','6181bc'],
                       'time_limit':'These recorded bounded reads preceded the interrupted recovery-file attempt. Exact original call timestamps were not exposed and are not invented.',
                       'new_primary_source_reads':False,
                       'mixed_exposure':'Inline arguments in the full CM examples, the ramification remark, retained R7/Kimura records and short finding computations are disclosed. This source-informed documentarian was already exposed; clean reproof status is not restored.',
                       'omitted_text':'Only ranges or complete retained fields identified per row are claimed read. Bibliographic metadata and inherited primary-read assertions are not primary-source reading. Missing formulas/definitions/tails remain explicit gates.'},
      'counts':{'master_boundary_cases':46,'structural_cases':6,'all_cases':52,'bibliographic_occurrences':14,'idea_occurrences':11,'distinct_complete_idea_rows':4},
      'exact_duplicate_controls':{'idea_all_fields_groups':idea_groups,'cm_full_blocks_literal_equal':cm_equal,'cm_full_block_sha256':sha(blocks['STMT-bfdac1743e79b687'].encode())},
      'rows':rows,
      'table':{'path':str(TAB.relative_to(B)),'sha256':fsha(TAB)},
      'reproduction_script':{'path':str(Path(__file__).relative_to(B)),'sha256':fsha(Path(__file__))},
      'inputs':{str(p.relative_to(B)):fsha(p) for p in [D/'MASTER_BOUNDARY_OCCURRENCES.tsv',D/'STRUCTURAL_OCCURRENCES.tsv']},
      'masters_modified':False,'production_modified':False,'prior_frozen_files_modified':False,
      'fresh_worker_packets_changed':False,'strict_main_reproof_failure_unchanged':True,
      'coverage_limit':'All52 documentary occurrences receive dispositions. This does not mean52 complete standalone theorem statements: bibliographic and IDEA records are separate roles and residual missing definitions/formulas are identified per row.'}
    with OUT.open('x') as f:
        f.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'receipt':str(OUT),'receipt_sha256':fsha(OUT),'table':str(TAB),'table_sha256':fsha(TAB),'cases':len(rows)},indent=2))

if __name__=='__main__':
    main()
