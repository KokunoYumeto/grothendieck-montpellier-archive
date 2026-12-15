from c6_record_result import record_auxiliary,read,write,WHO
label='prop:finmon-fifteen-four-plus'
checks='Root fully read the complete independently saved four-plus-object note and the complete new chapter. Root rederived the no-retract Rees bounds, exclusion of multiple strong components, exact individual-hom-set budget, the at-least-five-object parallel cut, its actual finite nerve filtration, and both four-object strong-pair partitions. Root also checked every independent ordered four-object support proof. The initial overbroad assertion of unconditional cups for every ordered four-object support was narrowed: the chordless four-cycle is excluded by H1, while cup vanishing was proved for the four other support types. The printed theorem asserts precisely the valid projective-plane exclusion.'
record_auxiliary(label=label,title='At least four objects through fifteen arrows',chapter='chapters/finmon_fifteen_four_plus.tex',after='chapters/finmon_four_triangle_leaf',parent_eid='E:FINMON:C:fifteen-many-objects',credit=WHO+'; fifteen_many_objects_reproof complete fresh statement-only derivation, followed by full root targeted rederivation.',checks=checks,records='work_notes/fifteen_many_objects_statement_only_reproof.md',scope='Every finite category with at least4 objects and at most15 total arrows is excluded from projective-plane homotopy type, including categories with nontrivial strong components.',exposure='The independent note was complete before this worker read the current four-object producer statements or their adjoining opening lines. The exact later exposure is recorded in Section8. The historical B743 proof, producer four-object proofs and separate15-chain proof were closed throughout the independent derivation. Root had earlier historical B743 exposure. The worker explicitly retains an unfinished independent14/15 three-chain frontier; it is not counted as a complete fresh B743 proof.',human_names='Allen Hatcher; Daniel Quillen; Saunders Mac Lane',human_sources='Algebraic Topology; Higher algebraic K-theory I; Homology',human_loci='Hatcher section3.2 pp.209–210 and Proposition3.10 p.210; Theorem3.19 p.220; section2.2 pp.149–150 and section3.1 pp.203–204. Quillen section1 Proposition2 p.92 and TheoremA p.93. Mac Lane ChapterV section8 Proposition8.3 and Theorem8.4 p.162.',human_reading='Complete relevant primary passages were read at their recorded earlier C6 scopes. This new derivation uses the checked Rees and actual deletion theorems and gives the full new nerve-filtration calculation; no fresh full-work reading is claimed.')
h,rows=read('CHECK_EVENTS.tsv')
last=next(r for r in reversed(rows) if r['statement_id']==label)
row=dict(last);row.update(who=WHO+'; fifteen_many_objects_reproof',type='independent re-proof',outcome='Complete four-plus-object exclusion derived and saved from the supplied statement before current producer-subcase exposure; no old B743 proof or census used. The separate three-chain14/15 frontier remains honestly incomplete.')
rows.append(row);write('CHECK_EVENTS.tsv',h,rows)
h,rows=read('LITERATURE.tsv')
for row in rows:
 if row['key'] in ('FinArchiveTwenty','Hatcher2002','Quillen1973','MacLaneAct27') and label not in row['used_in']:row['used_in']+='; '+label
write('LITERATURE.tsv',h,rows)
h,rows=read('STATEMENT_STATUS.tsv')
for row in rows:
 if row['printed_label'] in ('thm:finmon-triangle-band-compression','cor:finmon-triangle-band-cp2-size','prop:finmon-linear-long-hom-collapse','cor:finmon-projective-ends-binary-adjacent'):
  row['review_records']+='; records/mathematical_checks/triangle_compression_long_collapse_comparison.md'
write('STATEMENT_STATUS.tsv',h,rows)
h,rows=read('GLOSSARY.tsv')
for english,notation,meaning,loc in [
 ('strong component',r'S=\{a,b\}','A maximal set of mutually reachable objects; S denotes the sole possible nontrivial pair in the displayed small-budget reduction.','chapters/finmon_fifteen_four_plus.tex; prop:finmon-fifteen-four-plus'),
 ('component support',r'Q','The ordered support whose vertices are the strong components.','chapters/finmon_fifteen_four_plus.tex; eq:finmon-four-plus-SCC-budget'),
 ('intercomponent excess',r'P_Q','The sum of excess cardinalities of individual nonempty hom-sets joining distinct strong components.','chapters/finmon_fifteen_four_plus.tex; eq:finmon-four-plus-SCC-budget')
]:
 assert not any(r['english']==english for r in rows)
 rows.append(dict(french='',english=english,notation=notation,meaning=meaning,defined_grothendieck='',defined_tome=loc,variants='',notes='Classical reachability notion or current C6 budget notation; no unverified historical definition locator.'))
write('GLOSSARY.tsv',h,rows)
