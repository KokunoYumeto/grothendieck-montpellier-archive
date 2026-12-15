from pathlib import Path
from datetime import datetime, timezone
import csv,json,re,collections,shutil,hashlib
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat();actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '
def load(n):
    with (A/n).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
    with (A/n).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
ih,inv=load('INVENTORY.tsv'); raw={r['row_id']:r['source_statement'] for r in inv}
assert collections.Counter(r['status'] for r in inv)=={'proved':271,'known, cited':27,'':10262}
row=next(r for r in inv if r['row_id']=='A-f59dea183c9473ca4790');assert not row['status']
label='thm-aq-fifth-cm-intersections';rel='chapters/01ba_fifth_cm_intersections.tex';assert not(A/rel).exists()
frozen={
 W/'C6_fifth_cm_intersections_independent.tex':'5b62565f066a77a760e152e83529d69b7259020b4edba39ede1a8adcdfca3d6e',
 W/'C6_fifth_cm_intersections_independent_exposure.md':'d01af4c702c87db0a4dcc38ecb93d194d8641b5590adc580dde9d701519758ef',
 A/'code/C6_fifth_cm_intersections_independent_control.py':'54e51533dcea9fd2da959196ce8eb199e0101495231f06a7502c32a4ab631c6d',
 W/'C6_fifth_cm_intersections_independent_control_output.json':'36ffb0a5a4b058a80a7eee9e66e3cf3152ccc17d6cb2f6d5d6a83bd66d5cd9d4'}
for p,h in frozen.items():assert hashlib.sha256(p.read_bytes()).hexdigest()==h
proof=(W/'C6_fifth_cm_intersections_full_proposal.tex').read_text();assert len(proof.splitlines())==574
proof=proof.replace('whose\ndistinct fifth powers remain distinct on \\(V\\)',
    'whose\nfour nontrivial fifth-root powers remain distinct on \\(V\\)')
start=proof.index('The automorphism\n\\(\\delta:')
end=proof.index('\\begin{equation}\\label{eq-aq-fifth-cm-upper-field}',start)
proof=proof[:start]+r'''The actual scalar action over \(K_5\), and the resulting
abelian upper field, were proved in
\eqref{eq:c6five-sign-abelian}. Thus
'''+proof[end:]
stmt=re.search(r'\\begin\{theorem\}.*?\\end\{theorem\}',proof,re.S).group()
eh,events=load('CHECK_EVENTS.tsv');new=[]
scopes=[
 ('INDEPENDENT','harmonic_formal_fresh','independent re-proof',
  'Complete541-line statement-led proof of every native clause frozen2026-12-13T23:18:25.600818UTC before target/source proof exposure. Read literal target and expressly accepted common-bound, previous actual cubic/Gaussian CM interfaces and Yelton Cor1.2(a) primarypp1–2. Exact prior shared-component exposures are in the91-line exposure note; no human-component reproof or target-unseen novelty claim is transferred. Uses actual raw cubic image at5, actual polarized F81 scalars, abelian kernels without requiring R4=-I, and actual rank-three Galois commutators. After freeze read complete indexed1343 and standalone8303–8802, full source audit/controls and current01ay/01az; wrote193-line method comparison and574-line single-proof synthesis retaining all useful distinct routes.'),
 ('SOURCE','cubic_tame_fresh','targeted proof check',
  'Read complete immutable/indexed1343 statement (individual proof empty), full actual standalone8303–8802 and the complete common-bound proof. Completed414-line source-aware main audit before reading the frozen worker reconstruction. Re-derived actual5-division valuation image, both elliptic groups, every actual CM-field inclusion, all F81 trace/similitude identities including R4=-I, the exact finite cyclic kernels, actual Yelton substitution, and native nonabelian-field independence. Then read all541 frozen lines and confirmed the shorter inversion argument and distinct complete commutator ending. All native clauses pass; no main-statement correction. Human reading scopes are separate, bounded, and not a full-paper reproof.'),
 ('ROOT','root','targeted proof check',
  'Read whole native/indexed1343 statement, complete standalone fifth-CM source proof, all541 frozen proof lines and91-line exposure note, all414 source-audit lines, all574 synthesis lines and193-line postfreeze comparison. Re-derived every actual-image, valuation, polarization, field-inclusion, kernel, and degree step. Independently recomputed the three actual commutator signs and rank-three table. The weaker J5[3] kernel argument is sufficient without R4=-I; the stronger source calculation remains. The already printed common bound, full cover and dihedral exclusion are cited once. Source_statement remains unchanged; this is one whole native theorem with all genuinely distinct useful subsidiary methods.'),
 ('COMPUTATION','root; harmonic_formal_fresh; cubic_tame_fresh','computation rerun',
  'Root read all190 independent-control and308 source-control lines and executed each once; outputs byte-identical to the workers original passing outputs. Independent controls:80 nonzero F81 elements, allowed actual scalar subgroup orders4/20,48/16 presented groups,256 M35 commutator pairs,cyclic K5 kernel,rank-three table; adverse unpolarized and pairwise-dependent cases. Source controls: exact rational-function addition/division polynomial identities,valuation coefficients,48/16groups,all8 trace forms/all160 Frobenius-three similitudes,exact two kernels; adverse unpolarized Frobenius scoped only to stronger presentation,wrong norm-one,pairwise-only independence and abstract-group field identification. Finite definition checks do not prove actual Galois realization, CM or Yelton inputs.')
]
for suffix,who,typ,scope in scopes:
    cid='C6-A-FIFTH-CM-'+suffix;assert not any(e['check_id']==cid for e in events)
    e=dict(statement_id=label,date=now,who=actor+who,type=typ,outcome='PASS: every clause of the whole native fifth-CM field theorem',scope=scope,
        record=rel+'; records/work_in_progress/C6_fifth_cm_intersections_independent.tex; records/work_in_progress/C6_fifth_cm_intersections_independent_exposure.md; records/work_in_progress/C6_fifth_cm_source_audit.tex; records/work_in_progress/C6_fifth_cm_intersections_postfreeze_comparison.md; code/C6_fifth_cm_intersections_independent_control.py; code/c6_fifth_cm_source_controls.py',check_id=cid)
    events.append(e);new.append(e)
row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; after CP10 source capture, awaiting next scheduled pagination.',
 credited_to='Received arithmetic-quotient AI authors: full field theorem and local/trace methods. Jeffrey Yelton: actual-curve Corollary1.2(a) supplying the eight-division radical. Classical CM, covering and Abel–Jacobi inputs retain earlier exact credits. C6 separate same-model worker: frozen whole reconstruction and distinct accepted-image/commutator arguments; root and source worker: full comparison.',
 reason='All actual finite groups, all three exact intersections and degrees, both finite-level inclusions, triple equality and full C2^3 restriction isomorphism are proved.',
 origin='Compound deduction with established human components and received AI whole method. Distinct useful image and independence subsidiary routes retained; no claim of two unrelated whole strategies or external priority.',
 statement_faithfulness='Every clause of the full native four-part theorem, on actual torsion fields in a fixed algebraic closure. No generic-field, abstract finite-group or pairwise-only replacement. Immutable source_statement unchanged.',
 formal_or_ai_check='Separate same-model whole statement-led proof frozen before target-proof exposure; subsequent full source comparison, root re-derivation and two exact program reruns. Exact accepted-input and exposure boundaries retained.',
 human_expert_review='No human expert manuscript review claimed.',
 processing_state='Whole native main theorem checked and printed immediately, with one shared proof retaining all distinct useful methods.',
 publication_boundary='Does not assert M53=M35 over Q, full J5[3] normalizer image, or independent reproof of Yelton or all classical CM dependencies.')
checks=json.loads(row['checks']);checks.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(checks,ensure_ascii=False,separators=(',',':'))
assert all(raw[r['row_id']]==r['source_statement'] for r in inv)
lh,links=load('LIBRARY_LINKS.tsv');assert not any(r['eid']==row['source_id'] for r in links)
links.append(dict(eid=row['source_id'],library_number='101.28',tome='TOME_III_A',label=label,theorem_number='',page=''))
ph,prov=load('PROVENANCE.tsv')
base=dict(statement=label,checked_by=actor+'root; harmonic_formal_fresh; cubic_tame_fresh',checked_at=now)
prov.extend([
 dict(base,role='uses',names='Yelton, Jeffrey',sources='C6AYelton2019',locators='Corollary1.2(a),authorp2,equation(5)',new_and_whose='Actual specialized-curve fourth-root inclusion in the eight-division field. Substitution f=X5−1 gives positive5quarter. This human theorem is expressly credited, not independently reproved.',read='Root and source worker bounded primary scopes as LITERATURE; independent worker read complete primarypp1–2/corollary before freeze. Other later human-source reading is not transferred to that actor.'),
 dict(base,role='idea',names='Classical complex multiplication and class field theory authors; Grothendieck; Raynaud, Michèle; Milne, James S.',sources='Previously credited complete CM components; C5ASGA1; C6AMilneJV2021',locators='prop:aq-cm-cm-images;prop:c6rc-cm-intersection;lem-aq-five-cover-character;lem-aq-fifth-cm-common-bound',new_and_whose='Previously established actual full CM and marked Tate interfaces. The current assembly computes additional actual finite fields and intersections; it does not recertify all classical inputs.',read='Canonical full-component uses and source scopes remain exactly those already recorded.'),
 dict(base,role='new',names='Received arithmetic-quotient AI authors; C6 same-model independent and source-aware workers and root',sources='C5AArithmeticQuotient2026',locators='Native101.28;indexed1343;standalone8444–8776;current01ba',new_and_whose='Complete received main assembly retained. Distinct local-valuation/accepted-image routes and field-obstruction/actual-commutator endings retained; weaker sufficient and stronger trace J5[3] determinations distinguished. No novelty-over-literature claim.',read='Complete native/source, frozen541-line reconstruction and full574-line synthesis checked;193-line comparison records exact prior and postfreeze exposure.')
]);
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
tiers.extend([
 dict(statement_id=label,tier='d',scope='Whole received-AI compound theorem with full checked proof. Bounded exact curve/torsion-field literature search did not establish an identical whole human statement; no historical-priority claim. Human and already proved component results are separately credited.',evidence=rel+'; C6-A-FIFTH-CM-INDEPENDENT/SOURCE/ROOT',recorded_at=now),
 dict(statement_id=label+':yelton-eight-division',tier='a',scope='Open primary2019 authorPDF, complete actual-curve Cor1.2(a) read directly; specialized input accepted with precise source credit. Bounded later proof reading and repairs do not amount to an independent whole-paper proof.',evidence='C6AYelton2019;authorp2;arXiv1802.10504v2',recorded_at=now)
])
bh,lit=load('LITERATURE.tsv');assert not any(r['identifier']=='C6AYelton2019' for r in lit)
lit.append(dict(identifier='C6AYelton2019',authors='Yelton, Jeffrey',title='An abelian subextension of the dyadic division field of a hyperelliptic Jacobian',date='2019;authorv2 13February2019',where_used=label+'; bounded source findings under integration',how_used='Actual specialized separable monic odd-degree curve Cor1.2(a) gives fourth root of the branch-difference product inside the actual eight-division field; f=X5−1 gives5quarter. Accepted human component, not independently reconstructed.',verification='Primary authorPDF1802.10504v2,13pages,242258bytes,SHA256a1cb781b109a60561b482b3057db3482cdfc186bbf1ba7eda09d2db1a909a57f. Root read completepp1–2,beginp3,fullpp10–12 and referencesp13; actual images2,11,12. Source worker completepp1,2,10,11,12 and actual images2,11,12. Frozen worker completepp1–2text only; no other human reading transferred. Journal metadata verified with official SAV/deGruyter and author research page. No whole-paper or all-dependency proof claim.',locator='Corollary1.2(a),authorp2,equation(5);MathematicaSlovaca69(2),357–370;doi10.1515/ms-2017-0228',url='https://arxiv.org/pdf/1802.10504v2'))
bib=A/'TOME_references.bib';bs=bib.read_text();assert '@article{C6AYelton2019' not in bs
bs+=r'''

@article{C6AYelton2019,
  author = {Yelton, Jeffrey},
  title = {An abelian subextension of the dyadic division field of a hyperelliptic {Jacobian}},
  journal = {Mathematica Slovaca},
  year = {2019},
  volume = {69},
  number = {2},
  pages = {357--370},
  doi = {10.1515/ms-2017-0228},
  url = {https://arxiv.org/pdf/1802.10504v2},
  note = {Inspected author version of 13 February 2019. Corollary 1.2(a), author p. 2, equation (5), is the actual-curve input. The arXiv abstract record uses the title word subfield; the inspected PDF and journal use subextension. Bounded proof-notation repairs and actual reading scopes are recorded separately}
}
'''
(A/rel).write_text(proof);bib.write_text(bs)
body=A/'TOME_BODY.tex';s=body.read_text();needle='\\input{chapters/01az_fifth_cm_sign.tex}';assert s.count(needle)==1;body.write_text(s.replace(needle,needle+'\n\\input{'+rel+'}'))
for n,h,rs in [('INVENTORY.tsv',ih,inv),('CHECK_EVENTS.tsv',eh,events),('LIBRARY_LINKS.tsv',lh,links),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers),('LITERATURE.tsv',bh,lit)]:save(n,h,rs)
msg='\n## Complete fifth-CM main theorem — '+now+'\n\nNative101.28 is proved and printed in01ba: actual48- and16-element elliptic torsion groups, all three quadratic pairwise fields, both finite J5[8]/J5[3] lower containments, triple intersection k and full C2³ independence. A separate same-model whole-target proof was frozen before target-proof exposure; full source comparison and root re-derivation passed, as did both exact code reruns. The single proof retains both distinct scalar-image routes and both distinct independence endings. The short J5[3] abelian-kernel proof needs no R4=-I; the stronger full trace/presentation calculation is also retained. Yelton’s actual-curve Cor1.2(a) is explicitly credited; no independent proof of its dependencies is claimed. One native row, four checks, one link, three provenance rows, two access rows and one literature entry added. Source changes postdate CP10 capture and await next scheduled pagination. Current272proved/27known/10261blank,536checks,159links,358provenance,257human-access,85literature,57findings.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
    with p.open('a') as f:f.write(msg)
old='271proved,27known/cited,10262blank/unprocessed;532checks,255human-access,355provenance,158links,84literature';newhead='272proved,27known/cited,10261blank/unprocessed;536checks,257human-access,358provenance,159links,85literature'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
    s=p.read_text();assert old in s;s=s.replace(old,newhead,1).replace('decided117whole native occurrences','decided118whole native occurrences',1)
    s=s.replace('fifth-CM finite-level/intersection work is in progress;','the complete fifth-CM field theorem and sign nonfactorization are proved in01ba/01az;',1);p.write_text(s)
target=A/'code/c6_session'/Path(__file__).name
if Path(__file__).resolve()!=target.resolve():shutil.copy2(__file__,target)
print(json.dumps(dict(at=now,counts=dict(collections.Counter(r['status'] for r in inv)),checks=len(events),links=len(links),provenance=len(prov),tiers=len(tiers),literature=len(lit),printed_lines=len(proof.splitlines())),indent=2))
