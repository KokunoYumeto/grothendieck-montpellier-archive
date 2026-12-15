"""Print the completed Moore minimum and its checked constituents directly."""
from datetime import datetime, timezone
import csv
from c6_record_result import B, WHO, read, write, record_result

chapter = 'chapters/finmon_moore3_seventeen.tex'
main = 'thm:finmon-moore3-minimum17'
records = ('work_notes/moore3_minimum_statement_derivation.md; '
           'work_notes/moore3_minimum_source_record.md; '
           'work_notes/moore_three_seventeen_independent.md; '
           'records/mathematical_checks/moore3_minimum_comparison.md; '
           'code/c6_moore3_seventeen; code/c6_moore_three_independent')
checks = ('Root read the entire source chapter, initial derivation, source record, '
          'complete separate proof, all eight mathematical programs, their exact '
          'output scopes and literal surviving witnesses. Root then read the complete '
          'old B_Moore3_17.tex and both old lower14 proofs. Every integral resolution '
          'step, actual quotient map, shape bound, local-group obstruction and finite '
          'enumeration coverage was checked. The comparison program matches all seven '
          'rank-two form orbits and the shared closed-set counts; it also resolves '
          'the apparent old-census discrepancy by proper one-sided corners. '
          'No completed census was replayed.')
credit = ('Original FINMON minimum and literal source upper model are AI-produced. '
          'Current source reconstruction: '+WHO+'; continuation_brief. Separate proof '
          'and independently constructed upper model: torsion_reproof; root supplied '
          'a new C2 compatibility route before reading the source replacement, as '
          'disclosed in the separate note. Root completed the full proof/program '
          'comparison. No human expert review, formal proof-assistant certificate '
          'or exhaustive priority claim is asserted.')
exposure = ('The source worker saved its initial derivation before reading the complete '
            'old B567 proof. The separate worker completed its main proof without '
            'reading the old or current B567 proof, model, code or outputs; the '
            'root-suggested C2 route is disclosed. Root is source-exposed and read '
            'all completed arguments and exact old loci. The late historical job '
            'inspection identifies scope only, not dataset completeness.')
common = dict(chapter=chapter, after='chapters/finmon_global_minima',
              checks=checks, credit=credit, records=records,
              human_names='Allen Hatcher; Saunders Mac Lane; Haynes Miller',
              human_sources='Algebraic Topology; Homology; The Sullivan conjecture on maps from classifying spaces and its correction',
              human_loci='Hatcher Theorem4.32, Corollary4.33, Example4.34 pp.366–368, natural Hurewicz p.370 and Theorem4.37 statement p.371; UCT3A.3/3A.4 p.264; Mac Lane X.2 pp.281–282; Miller TheoremA p.39 and1985correction pp.605–609',
              human_reading='Root freshly read the full Hatcher4.32/4.33 proofs and4.34 example, plus naturality and the4.37 statement. The latter full proof is not claimed newly read. UCT, bar/Tor and full Miller mapping-space/correction scopes were previously directly read and are adopted through checked constituents. Each worker records its own precise reading.',
              source_exposure=exposure,
              literature_keys=('FinArchiveTwenty','Hatcher2002','MacLaneAct27','SullivanMiller1984','SullivanMiller1985Correction'))

aux = [
 ('B-PRINTED-C6-MOORE3-GOOD-PRIME','lem:finmon-moore3-prime-to-group-collapse','Collapse away from the order of the minimal group','lemma',
  'The averaging kernel is a direct sum of idempotent projectives, killed by the trivial right module. Change of rings identifies the actual quotient-induced homology isomorphism.',
  'Any finite monoid and field whose characteristic does not divide the minimal maximal-group order.'),
 ('B-PRINTED-C6-MOORE3-SMALL-GROUPS','lem:finmon-moore3-small-groups','The small nontrivial minimal groups','lemma',
  'Linked Rees translations exclude the C3 case rationally and the C2 cases using good-prime collapse and a localized signed-graph presentation. No outside-size or finite-CW assumption is needed in this lemma.',
  'The three stated minimal-ideal types cannot simultaneously have H1(Z)=0 and H2(Z)=Z/3, without an outside-order bound.'),
 ('B-PRINTED-C6-MOORE3-UPPER17','thm:finmon-moore3-upper17','An aperiodic seventeen-element Moore-space monoid','theorem',
  'The literal source table and unimodular projective bases give an exact integral length3 resolution. Tensoring gives multiplication by3, and an actual Hurewicz extension is a homology equivalence between simply connected CW spaces.',
  'The displayed literal17-element source monoid, aperiodicity and actual Moore-space homotopy type.'),
 ('B-PRINTED-C6-MOORE3-BAND16','lem:finmon-moore3-three-by-four16','The three-by-four band through order sixteen','lemma',
  'All rank-one mod3 forms are excluded structurally on the finite-CW source. The complete rank-two orbit/closure calculation excludes the necessary field dimensions on every faithful image through16.',
  'Finite-CW original monoids of order at most16 with minimal band3×4 or4×3, Q-H2=0 and F3-H2 dimension1.')]
for rid,label,title,env,reason,scope in aux:
    h,rows=read('INVENTORY.tsv')
    assert not any(r['row_id']==rid for r in rows)
    r={k:'' for k in h}
    r.update(row_id=rid,source='printed statement',source_id=label,kind=env,
             source_title=title,printed_label='not printed',processing_state='Current proof ready for direct printing')
    rows.append(r);write('INVENTORY.tsv',h,rows)
    record_result(**common,row_id=rid,label=label,title=title,environment=env,
                  reason=reason,faithfulness='Exact auxiliary assertion and scope printed with a complete proof.',scope=scope,
                  source_tier_basis='Complete source-side derivation and root targeted proof check. Separate main proof checks the minimum; its stronger/weaker auxiliary scopes are distinguished explicitly.',
                  events=[('root','targeted proof check',reason+' '+checks)])

record_result(**common,row_id='B-00567',label=main,
              title='The exact minimum for the odd Moore space',environment='theorem',
              reason='All possible smaller minimal-ideal shapes are excluded by complete structural arguments and bounded action-image calculations; the checked aperiodic17-element model attains the bound.',
              faithfulness='Exact original minimum17 and aperiodic attainment. The current proof replaces, and does not certify, the old external bounded-quotient census dependency.',
              scope='All finite monoids whose classifying space is homotopy equivalent to M(Z/3,2).',
              source_tier_basis='Complete source reconstruction plus separate completed main proof, with disclosed root C2 collaboration, full root comparison and matched finite computation scopes.',
              events=[('root','targeted proof check',checks),
                      ('torsion_reproof','independent re-proof','Separate complete main proof with a different17-element model, exact contracted integral resolution, all364 projective forms and7,966,576 bounded subsets, seven actual local-group suspension exclusions, and all nontrivial-group/one-sided cases. The root-suggested C2 route is explicitly disclosed; no B567 old/current source proof or data was read before completion.'),
                      ('continuation_brief','computation or formal certificate','New literal upper-resolution check and exhaustive312-form/seven-orbit rank-two closure calculation:27,044 closed sets counted hullwise, no Q0/F3dim1 survivor. No old checker/output reused.'),
                      ('torsion_reproof','computation or formal certificate','All six new program/output pairs have their exact upper-search, all-degree resolution, complete-form, capped-band, and C3 integral-kernel scopes recorded. The lower census finishes all7,966,576 bounded subsets; all seven integral candidates have literal suspension witnesses.')])

now=datetime.now(timezone.utc).isoformat()
originals=list(csv.DictReader((B.parents[1]/'inputs/TOME_VI_B/index/ENTRIES_TOME.tsv').open(),delimiter='\t'))
for rid,paragraph,reason in [
 ('B-01190','par:finmon-moore3-earlier-bound','The exact checked minimum17 implies no model through14 and membership in the earlier interval[15,22]. The explicit weaker statement is printed; the old dataset is not adopted.'),
 ('B-00558',main,'The original B4-M3 working-target summary is fulfilled by the exact minimum17, explicit aperiodic17-element source model, complete integral length3 projective resolution and exhaustive replacement lower proof.')]:
    h,rows=read('INVENTORY.tsv');row=next(r for r in rows if r['row_id']==rid);assert not row['status'];eid=row['source_id']
    old=next(r for r in originals if r['eid']==eid)
    row.update(statement=old['text'],place='Chapter4; '+chapter,printed_label=main,status='proved',
               checks=checks,credited_to=credit,reason=reason,processing_state='Checked and reconciled with explicit printed result at '+now,
               printed_components=main+'; thm:finmon-moore3-upper17; '+paragraph)
    write('INVENTORY.tsv',h,rows)
    h,rows=read('CHECK_EVENTS.tsv');rows.append(dict(statement_id=main,date=now,who=WHO+'; root',
        type='used and rechecked in this run',outcome=reason,original_statement_id=eid));write('CHECK_EVENTS.tsv',h,rows)
    if rid=='B-01190':
        h,rows=read('LIBRARY_LINKS.tsv');assert not any(r['eid']==eid for r in rows)
        rows.append(dict(eid=eid,library_number='592.564',tome='TOME_VI_B',label=paragraph,theorem_number='',page=''));write('LIBRARY_LINKS.tsv',h,rows)
for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
    with p.open('a') as f:f.write('\n### '+now+' — exact odd Moore minimum\n\nB567, B558 and B1190 are decided and printed. The full source proof, separate main proof, all literal programs/certificates and comparison are retained. The historical reduced-census scope discrepancy is resolved, with no error asserted. Four auxiliary results and the main theorem add five numbered statements.\n')
print('B567, B558, B1190 and four auxiliaries checked and printed.')
