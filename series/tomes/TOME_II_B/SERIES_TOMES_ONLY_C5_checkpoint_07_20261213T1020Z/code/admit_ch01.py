"""Apply explicit root decisions; never infer proof status from a keyword.

Each listed row was read and matched to its complete printed assertion.
Unlisted rows and every inherited check are preserved. Library page numbers
are refreshed from the actual LuaLaTeX auxiliary file when available.
"""
from pathlib import Path
import csv, json, re, hashlib

ROOT=Path(__file__).resolve().parents[1]
csv.field_size_limit(10**9)
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B/root'

GROUPS=[
 ('cor:graph-variance','00001 00002 02666','mathematical correction proved; inherited reading checks retained',
  'Grothendieck, cote 11 page 015; typed graph proof supplied here',
  'Both graph directions and the target f_*a are explicitly proved. The inherited ink checks remain historical evidence; this is not a new facsimile inspection.'),
 ('cor:degree-zero-unit','00004 02668','mathematical correction proved; endpoint reading separately flagged',
  'Grothendieck, cote 11 page 042; degree-zero unit calculation',
  'A nonzero unital graded algebra cannot exclude degree zero. The printed correction proves this endpoint and explicitly separates it from adjudication of the handwritten glyph.'),
 ('prop:trace-adjoint','02191 02656 02658 02706 02917 02919 02924 02925','proved under the printed module and trace hypotheses',
  'Classical trace duality; manuscript convention reconstructed and proved',
  'The left-test adjoint, degree, composition and both signed projection identities are proved over a commutative coefficient ring. Injective-image uniqueness is distinguished from projective lifting when the pairing is degenerate.'),
 ('lem:homogeneous-trace-adjoint','02644','proved',
  'Homogeneous trace duality; direct proof supplied here',
  'The homogeneous linear-map extension explicitly has degree i+D_B-D_A; it does not falsely assert an algebra or projection-formula structure for a map of nonzero degree.'),
 ('prop:ordinary-tensor-trace','02190 02648 02920 02921','proved with the explicitly fixed ordinary-trace convention',
  'Trace duality and Koszul tensor multiplication; no priority claim',
  'The support-of-trace argument gives the degree-dependent sign and proves tensor pairing perfection. The odd exterior example and its two negative controls are printed; exact matrix and exhaustive-pairing checks agree.'),
 ('prop:gauge-isomorphism','02657 02926','proved with the nondegeneracy qualification for trace preservation',
  'Grothendieck, cote 11 pages 034 and 042; full projection-formula deduction',
  'For algebra-isomorphism pullback, f_!=(f*)^{-1}(−)c, c=f_!1. The pair is invertible exactly when c is a unit. Mutual inverseness is c=1; equivalence with trace preservation is restricted to nondegenerate target pairing. The zero-trace control prevents a degenerate overstatement.'),
 ('prop:gauged-tensor-product','02660 02930','proved including cones from degenerate gauged sources',
  'Grothendieck tensor-product proposal; direct universal-property proof',
  'The commutative gauged ambient category is explicitly defined. Perfection is needed in A tensor B to represent the adjoint, not in the cone source E. Graded factor commutation is retained for noncommutative sources.'),
 ('known:cech-comparison','00467','known, cited',
  'SGA 4, Expose V, Corollaries 3.3–3.4, source pp.26–27',
  'The exact limit-over-covers comparison and the intermediate presheaf-vanishing range are stated, without promoting a result about that limit to every individual cover.'),
 ('known:module-cohomology','00468','known, cited',
  'SGA 4, Expose V, Corollary 3.5, source pp.27–28',
  'The underlying-module cohomology comparison retains the acyclicity argument and does not claim that forgetting modules preserves injectivity.'),
 ('known:relative-acyclicity','00469','known, cited; distinction illustrated by a proved example',
  'SGA 4, Expose V, Corollary 4.5, source p.30',
  'Intrinsic flasqueness over all topos objects is distinguished from acyclicity on one presenting family. The C2 example proves that the latter can be strictly weaker.'),
 ('prop:site-acyclicity-full','00470','known, cited; index scope corrected against the full manuscript statement',
  'Grothendieck, cote 14 page 084, Proposition 3.1; SGA 4 V, Proposition 4.3, source pp.29–30',
  'All five manuscript conditions are explicitly stated and their reduction to the three published conditions is given. The index summary adds fibre-product assumptions absent from this proposition; these are not silently imposed. The source-relative condition is distinguished from injectivity and intrinsic flasqueness.'),
 ('prop:site-functor-acyclicity-full','00471','proved with corrected source-cover cofinality',
  'Grothendieck, cote 14 pages 082 and 088, Proposition 3.3; SGA 4 III, Proposition 1.6 and V, Proposition 4.3',
  'Good covering families refine every covering sieve on the source site. Their represented iterated intersections and their images identify the covering-nerve resolutions. The indexed target-image cofinality formulation reverses the manuscript condition and is replaced explicitly; the separate geometric-morphism comparison retains its additional premise.'),
 ('ex:kzero-euler-functional','02708 03053','known, cited; normalization illustrated by an explicit projective-line calculation',
  'Grothendieck, cote 11 page 044; Hirzebruch–Riemann–Roch in Stacks Project, Tag 02UO',
  'The degree-zero K0 example has the Euler functional. Its cohomological trace includes the Todd class. On the projective line, ch(O(m))=1+mh and Td=1+h give Euler characteristic m+1. No perfectness of the Euler pairing is asserted.'),
 ('eq:abelian-exterior','00543','known, cited',
  'Milne (2008), Theorem 12.1 and Lemma 12.2, pp.55–56',
  'The integral exterior algebra, torsion-freeness, separably closed base and invertible prime are all retained; the trace determines the top Tate twist.'),
 ('prop:abelian-exterior-push','00544 00548 02343','proved from the cited exterior theorem and duality',
  'Classical abelian cohomology; complementary-degree calculation supplied here',
  'The source degree 2g-i and twist -g are explicit. The projection formula proves f_*f*=deg(f) for every isogeny, with scheme-theoretic degree, including inseparable cases.'),
 ('prop:abelian-image-recognition','00545 00547 02344','proved with rational-image and integral-lattice scopes distinguished',
  'Classical proper cycle pushforward; explicit Plucker and lattice calculations',
  'The wedge annihilator recovers the rational image when generic degree is nonzero. Two diagonal ell-isogenies distinguish integral images, and multiplication by 3 and 5 distinguishes total degree from a 2-adic index.'),
 ('eq:mixed-divisors','00463 02341 03309','proved as the normalized divisor consequence of the cited universal property',
  'Milne (2022), Section 9 pp.15–16 and Corollary 2.2 p.3',
  'Axis normalization, the Poincare universal property, rigidity and Pic0 product splitting give the precise quotient. The unfinished arbitrary mixed-H1 algebraicity condition is explicitly left unspecified.'),
 ('prop:abelian-additivity','00462 00542 03308','proved with cited faithfulness input',
  'Classical abelian-variety and Tate-module functoriality; Milne (2022), Theorem 12.5 and Lemma 12.6',
  'The Hom groups, product-as-biproduct identities, covariance/contravariance, additivity and injective realization are all stated. H0 graph action proves full graph nonadditivity, while the exact H1 Kunneth component is additive.'),
 ('prop:dual-abelian-pairing-twists','00464 03310','proved from the cited Weil pairing',
  'Milne (2008), Section 13, pp.57–58; dualization of a perfect pairing',
  'The Tate-module pairing has values Z_l(1), and its dual H1 pairing has values Z_l(-1). The already printed divisor discussion fixes self-dual phi_L and alternating e_L with c1=-e_L.'),
 ('prop:cycle-map-compatibility','00549','known cycle-map axioms; Pontryagin consequence proved',
  'Stacks Project, Tag 0FGS, axioms (C)(a)–(c) and Remark 45.7.2',
  'Pullback, intersection and proper pushforward compatibility are explicit axioms of the chosen Weil theory. Their external-product consequence gives the displayed Pontryagin formula, with even cycle grading.'),
 ('ex:cartesian-trace-exchange','02184 02647 02923','proved counterexample',
  'Explicit weighted-trace example in the supplied correspondence exposition; no novelty claim',
  'All four objects are degree-zero Q with identity pullbacks and trace ratios as pushes. The square is Cartesian, but the two exchange maps are id and 2 id. Normalized geometric base change is not contradicted.'),
 ('ex:dual-number-kernels','02670','proved and exactly recomputed',
  'Explicit Frobenius-algebra example in the supplied exposition',
  'The kernel matrix, four matrix units and diagonal are calculated directly. Exact kernel composition is compared with ordinary matrix multiplication in 6561 pairs.'),
 ('prop:cycle-class-generation','02645 02914 02915','proved with explicit resolution-domain and additive-span hypotheses',
  'Classical cycle-class compatibilities and resolution; the needed scope is proved explicitly',
  'A degree-one allowed resolution pushes its unit to each integral fundamental class. Coefficient-linear closure yields the full image. The individual-image assertion fails already at a point; an abelian-power example shows why outside resolution domains do not suffice. Characteristic-zero resolution is cited to Wlodarczyk (2005), Theorem 1.0.2.'),
 ('thm:special-bivariant-equivalence','05510 07923','proved in the explicitly printed bivariant category',
  'Classical Frobenius reconstruction (Kock), with explicit bivariant-pair morphism proof; inherited known classification retained; no novelty claim',
  'The full statement has external graded-algebra isomorphisms, variable even trace dimensions, same-variance naturality, singleton full faithfulness, diagonal coevaluation, and geometric realization. The root derivation, a fresh statement-only worker proof and the subsequent exact source comparison agree. The second eid is the inherited same_as alias and is printed once with the survivor.')
]

EVENTS=[
 ('bivariant-independent','thm:special-bivariant-equivalence','independent re-proof',
  'The fresh same-model worker saved the complete 662-line proof before opening any chapter/source proof. Original SHA256 8ef6fe6619497be26ae28cc3bb0a0ad92f4cf7fcaa41f1e31daa168f00422f3e. Its later source comparison found no substantive gap. External-algebra compatibility was clarified as a statement hypothesis.',
  'records/derivations/bivariant_statement_only.md; records/derivations/bivariant_statement_only_comparison.md'),
 ('bivariant-controls','thm:special-bivariant-equivalence','decisive computation with negative controls',
  'Four exact positive checks pass. The unsigned diagonal, reversed convolution order and three additional gauge compatibility requirements fail as intended. Root reran the saved worker program.',
  'code/bivariant_independent_checks.py; records/BIVARIANT_INDEPENDENT_CHECKS.json'),
 ('odd-trace-controls','prop:ordinary-tensor-trace','decisive computation with negative controls',
  'Independent rational matrix solution and 1458 exhaustive pairing tests agree for odd/even first trace degrees. Unsigned and constant-negative candidate formulas both yield -1 against a required source value +1.',
  'code/odd_trace_checks.py; records/ODD_TRACE_CHECKS.json'),
 ('bivariant-exposed-review','thm:special-bivariant-equivalence','targeted proof check',
  'The placement/referee worker checked the expanded dual-basis, kernel-operator and convolution-sign proof after exposure to the chapter. This is not an independent re-proof.',
  'records/CH01_REVISED_REFEREE.md; records/CH01_INDEX_PLACEMENT_CANDIDATES.tsv'),
 ('gauge-product-exposed-review','prop:gauge-isomorphism; prop:gauged-tensor-product','targeted proof check',
  'The referee checked arbitrary degenerate source cones, ordinary-trace grading, the inverse pair, target nondegeneracy for the good-isomorphism criterion, and the zero-trace control.',
  'records/derivations/ch01_additional_before_source.md; records/CH01_REVISED_REFEREE.md')
]

def read_table(path):
    with path.open() as f:
        reader=csv.DictReader(f,delimiter='\t')
        return reader.fieldnames,list(reader)

def write_table(path,cols,rows):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,cols,delimiter='\t',lineterminator='\n')
        writer.writeheader();writer.writerows(rows)

def add_check(previous,event):
    try:
        p=json.loads(previous)
    except (ValueError,TypeError):
        p=None
    if not isinstance(p,dict) or 'retained_previous_checks' not in p:
        p={'retained_previous_checks':previous,'current_run_events':[]}
    p.setdefault('current_run_events',[])
    if event not in p['current_run_events']:
        p['current_run_events'].append(event)
    return json.dumps(p,ensure_ascii=False)

def specific_statement(row):
    raw=row['statement']
    found=re.search(r'"statement"\s*:\s*("(?:\\.|[^"\\])*")',raw)
    if found:
        try:
            return json.loads(found.group(1))
        except ValueError:
            pass
    return raw

def main():
    cols,rows=read_table(ROOT/'INVENTORY.tsv')
    byid={r['row_id']:r for r in rows}
    ecols,events=read_table(ROOT/'CHECK_EVENTS.tsv')
    newevents=[];amend=[]
    for label,ids,status,credit,reason in GROUPS:
        ids=['IDX-'+n for n in ids.split()]
        eventid='TOME-II-B-PLACED-'+label
        for rid in ids:
            row=byid[rid]
            update={'place':'Chapter 1: Cycles, correspondences and intersection pairings',
                    'printed_label':label,'status':status,'credited_to':credit,
                    'reason':('For '+row['source_id']+', the retained assertion is: '+
                              specific_statement(row)+' Placement decision: '+reason),
                    'checks':add_check(row['checks'],eventid)}
            if rid=='IDX-07923':
                update['status']='merged into E:RESEARCH_SA05:c:bivariant-equivalence; proved at the same printed theorem'
            row.update(update)
            amend.append({'source_id':row['source_id'],'set':update})
        newevents.append({'event_id':eventid,'statement_id':label,'date':'2026-12-05',
          'who':WHO,'type':'source-to-proof reconciliation','outcome':reason,
          'record':'records/CH01_INDEX_PLACEMENT_CANDIDATES.tsv; records/CH01_ADDITIONAL_SOURCE_SEARCH.md; chapters/01_correspondences.tex',
          'provenance':'current run','source_ids':'; '.join(byid[i]['source_id'] for i in ids)})
    row=byid['ADD-952c685b03622ba6']
    update={'place':'Chapter 1: Finite sets and the external-product hypothesis',
            'printed_label':'def:special-bivariant-system',
            'status':'definition placed with external algebra compatibility explicit',
            'credited_to':'Canonical bivariant-system definition; exact comparison recorded',
            'reason':'The paired-morphism category and algebra-compatible specialness are printed in full. No cross-variance or diagonal-preservation condition is added.',
            'checks':add_check(row['checks'],'TOME-II-B-bivariant-independent')}
    row.update(update);amend.append({'source_id':row['source_id'],'set':update})
    for key,label,typ,outcome,record in EVENTS:
        who=WHO.replace('/root','/bivariant_reproof') if key=='bivariant-independent' else WHO
        newevents.append({'event_id':'TOME-II-B-'+key,'statement_id':label,
          'date':'2026-12-05','who':who,'type':typ,'outcome':outcome,
          'record':record,'provenance':'current run','source_ids':
          'E:RESEARCH_SA05:c:bivariant-equivalence; E:VOL_III_A_MOTIVES_papers:thm-chow-bivariant-equivalence'
          if label=='thm:special-bivariant-equivalence' else 'Chapter 1 printed statement'})
    replace={e['event_id'] for e in newevents}
    events=[e for e in events if e['event_id'] not in replace]+newevents
    write_table(ROOT/'INVENTORY.tsv',cols,rows)
    write_table(ROOT/'CHECK_EVENTS.tsv',ecols,events)
    path=ROOT/'records/INVENTORY_AMENDMENTS.jsonl'
    old=[json.loads(line) for line in path.open()]
    replace={a['source_id'] for a in amend}
    path.write_text(''.join(json.dumps(a,ensure_ascii=False)+'\n'
                    for a in old if a.get('source_id') not in replace)+
                    ''.join(json.dumps(a,ensure_ascii=False)+'\n' for a in amend))
    lcols,links=read_table(ROOT/'LIBRARY_LINKS.tsv')
    label='thm:special-bivariant-equivalence'
    aux=(ROOT/'TOME.aux').read_text() if (ROOT/'TOME.aux').exists() else ''
    match=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux)
    number,page=match.groups() if match else ('pending build','pending build')
    pairs=[('E:RESEARCH_SA05:c:bivariant-equivalence','442.109'),
           ('E:VOL_III_A_MOTIVES_papers:thm-chow-bivariant-equivalence','442.109')]
    wanted={x[0] for x in pairs}
    links=[r for r in links if r['eid'] not in wanted]
    links += [dict(eid=eid,library_number=n,tome='TOME_II_B',label=label,
                   theorem_number=number,page=page) for eid,n in pairs]
    write_table(ROOT/'LIBRARY_LINKS.tsv',lcols,links)
    result={'inventory_rows':len(rows),'explicit_index_decisions':sum(len(g[1].split()) for g in GROUPS),
            'additional_definition_decisions':1,'inherited_events_retained':sum(e['provenance'].startswith('inherited') for e in events),
            'current_events':sum(e['provenance']=='current run' for e in events),
            'unlisted_rows':'unchanged; no automatic promotion',
            'library_label':{'number':number,'page':page}}
    (ROOT/'records/CH01_ADMISSION_STATE.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
