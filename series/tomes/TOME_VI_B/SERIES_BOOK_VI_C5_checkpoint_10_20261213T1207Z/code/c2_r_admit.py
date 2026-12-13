from c2_source48 import *
A=B/'records';D=A/'C2_R26_28';G=D/'R29';K=A/'C2_LATE_FLAGS'
reg=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS']
it=tables(*reg)
inv,ev,pr,mc,fl=it
num=[len(t)for t in it]
by={x['row_id']:x for x in inv}
assert num[1]==8773
P=B/'chapters'
files={}
def change(p,old,new):
 if p not in files:files[p]=p.read_text()
 assert files[p].count(old)==1,old
 files[p]=files[p].replace(old,new)
def before(p,needle,s):
 change(p,needle,s.strip()+'\n\n'+needle)
def snippet(d,v):return (d/(v+'.tex')).read_text().strip()
def check(k,s,t,w='coordinator',kind='targeted proof check'):
 ev.append(make(k,s,kind,t,w))
aux=(A/'C2_production36b/TOME.aux').read_text()
auxset=set(re.findall(r'\\newlabel\{([^}]+)\}',aux))
phase='mathematical scope recorded; production tracked separately'
credited=who+', coordinator and texruntime. '+now
for d in (D,G):
 assert subprocess.check_output([sys.executable,d/'tests.py'])==(d/'tests.out').read_bytes()
 for row in read(d/'SCANS.tsv'):
  p=Path('input/B/his_french/157-1/157-1_scan'+row['scan_ordinal']+'.tex')
  if p.is_file(): assert digest(p)==row['french_tex_sha256'],(p,digest(p),row['french_tex_sha256'])
 assert subprocess.check_output([sys.executable,B/'code/c2_rmodels.py'])==(D/'REPLAY.json').read_bytes()
 for record in read(d/'INVENTORY_candidate.tsv'):
  v=by[record['row_id']]
  assert v['source']=='idea'and not v['status']
  title=v['source_title'];v.update(record);v['source_title']=title
  v['checks']+=' '+credited+'. Additional cochain, orbit and monoid calculations in records/C2_R26_28/REPLAY.json.'
 ev+=read(d/'CHECK_EVENTS_candidate.tsv')
 for m in read(d/'METHOD_CREDITS.tsv'):
  mc.append(m)
  names={'Lurie2009HigherTopos':'Jacob Lurie','Hatcher2002':'Allen Hatcher','Quillen1973':'Daniel Quillen','GrothendieckDerivateursI':'Alexander Grothendieck','Maltsiniotis2020':'Georges Maltsiniotis','Cisinski2009LocallyConstant':'Denis-Charles Cisinski'}
  pr.append(dict(statement='Comparison ['+m['label']+']',role='idea',names=names[m['precedent']],sources=m['precedent'],locators=m['locator'],new_and_whose=m['method'],read=str(d.relative_to(B))+'/READING.md. '+m['status'],checked_by=who+', coordinator with texruntime',checked_at=now))
x=snippet(D,'R26').replace('For the two lifts','Here the twisted arrows are those of Proposition~\\ref{prop:sa42-four}.\nFor the two lifts')
before(P/'32_cocones.tex',r'\paragraph{The two closed pieces.}',x)
x=snippet(D,'R28').replace('For scans~85--86','For I, pp.~91--92, scans~85--86,').replace('Lifting simplices identifies',r'''We use the transfer calculation
\cite[Proposition~3G.1, pp.~321--322]{Hatcher2002}
with the order invertible in the coefficient ring.
Lifting simplices identifies''')
x=x.replace('we follow Maltsiniotis','we use the argument of Maltsiniotis')
before(P/'hot_fibrations.tex',r'\begin{counterexample}[The marked fibre]',x)
x=snippet(D,'R28b').replace('on the octahedral','on the octahedral').replace(r'On the octahedral sphere in I, p.~95,',r'On the octahedral sphere in I, p.~95 (scan~89),')
before(P/'hot_fibrations.tex',r'\begin{proposition}[Signs in the quotient]',x)
x=snippet(G,'R29').replace('A path acting',r'''In the comparison of internal Homs in I, pp.~106 and 113
\cite[scans~100 and 107]{GrothendieckDerivateursI},
a path acting''').replace('On the circle take',r'''Use the circle example from the earlier account of Book~VI
by GPT-6 Astra (OpenAI), ChatGPT Pro mode. Take''').replace('of a\ncategory presents','of a\ncategory presents')
x=x.replace('cohomological\nand homological tests respectively.',r'''cohomological
and homological tests respectively. For invariance under a
weak equivalence of nerves we use Cisinski
\cite[Corollary~3.8, p.~607]{Cisinski2009LocallyConstant}.''')
y=snippet(G,'TORSORS').replace('7.2.2.12(2)]','7.2.2.12(2), pp.~727--728]').replace('Taking sections gives this same nerve\ndegree by degree.', 'Degreewise sections give the nerve of the group of\nsections on each open set.')
files[P/'hot_fibrations.tex']=files[P/'hot_fibrations.tex'].rstrip()+'\n\n'+x+'\n\n'+snippet(G,'COUNIT')+'\n\n'+y+'\n'
check('par:sa42-twisted','R26','A morphism has two outer factors. The factor on the prescribed side has already been specified by the base morphism. The remaining pair is unique without cancelling any map. This gives transport and its adjunction after pullback. The source lift fails in the opposite cartesian direction at the initial vertex. The old audit question is resolved in the addendum to R02-R62 line 71. Consequences at prop:sa42-four are valid.')
check('par:sa42-twisted','R26','Repeated the 51 poset tests and checked 2,274 products independently for monoids with truncated addition. The noncancellative examples force factorization over the prescribed outer arrow. See REPLAY.json.',kind='computation or formal certificate')
check('par:hot30-reflection','R28','The restriction over each base edge trivializes by an isomorphism. Chains project to at most one nontrivial edge, so the triangulations glue on the nose. The induced fibre cochains have zero differential. The sign pair is contractible for 2 invertible and has cokernel of order two integrally. The finite transfer extends to the stated rings by averaging, even though the cited statement is over a field. No assertion of triviality of a specified marking is needed.')
check('par:hot30-octahedron','R28','Rational ranks in the covariant integral and in the strict pullback agree with a separate exterior-cell computation. Mod two the first map fails already on H1. Face orbits in the product give 6,18,20,8 and the two negative eigenspaces pair in degree three. Thus the correction to the implication on I pp.93–94 survives at ce:hot30-invariants.',kind='computation or formal certificate')
check('par:hot30-transport','R29','The lift to universal covers induces an acyclic bounded-below cone of free modules, since the action on singular simplices is free. The cycles split by induction from degree zero. The mapping complex uses the finite-projective hypothesis. One need not assume a group-equivariant topological inverse.')
check('par:hot30-transport','R29','Replayed 32 and 512 pullback tests and checked 704 lattices via orders of residues, including the case of trivial residue order and the difference between the cut circle and the degree-two cover. The surviving order-two class is new to the later calculation. No comparison with the zero homology of the contractible cover can be substituted.',kind='computation or formal certificate')
check('par:hot30-completeness','R29','Read all four clauses of thm:fib30-bare. The two implications from the constant test are equivalent because the two target properties already agree. Neither target is automatic. For the counit at x the object of X/fx fixes the evaluation. Other slices need not have a chosen point. This is the restriction needed by the pointwise formula.')
check('par:hot30-torsors','R29','The terminal simplicial degree gives the trivial torsor, but descent adds the glued torsors. The monodromy transposition has no invariant point and hence no section. Retain the one-type hypothesis. The more general higher group result is not required.')
change(B/'TOME_references.bib','Version3,15January2026','Version 3, 15 January 2026')
check('cor:wk27-old','E:SA32:B-200152','Project-method comparison with the final November analysis, B26, lines 327–340. Essential surjectivity forces equality of a sieve inclusion. This test of (4) requires neither terminality nor the other axiom. The indiscrete pair ceases to belong on adjoining a point. The conclusion of the corollary under its stronger assumptions remains unchanged.')
change(P/'weak_localizers.tex','counterexample to the converse about preservation. Take strict',r'''counterexample to the converse about preservation. This is
the example in the November analysis of XV, Proposition~9.4,
by GPT-6 Astra (OpenAI), ChatGPT Pro mode. Take strict''')
change(P/'34_choices.tex','factor gives a second contraction.',r'''factor gives a second contraction. The fixed-factor argument
also appears in the November analysis of XII, pp.~199--204,
by GPT-6 Astra (OpenAI), ChatGPT Pro mode.''')
for k,loc,met in [('cor:wk27-old','B26, lines 327–340','Connected equivalences together with strict isomorphisms.'),('prop:choice-contract','B-11, lines 166–173','Contract by fixing one factor in the product.')]:
 mc.append(dict(label=k,precedent='SA32',locator='Final return 27 November 2026, agent b, mathematical_checks.md '+loc,method=met,status='Message 005. Compared to the proof in the current text. GPT-6 Astra (OpenAI), ChatGPT Pro mode, project attribution.'))
change(P/'cofibrations.tex','Proposition~3.1, with each component specified.',r'''Proposition~3.1, p.~18
\cite[157-4, scan~294]{GrothendieckDerivateursXVI},
with each component specified.''')
change(P/'cofibrations.tex',r"and clause \((6c)\) gives \((6'b)\). Compare next",r"""and clause \((6c)\) gives \((6'b)\). This fixes the reading
of the first reference on p.~18. Clause \((6b)\) here would
conclude only that \(1_A\) is weak. Compare next""")
before(P/'32_cocones.tex',r'\section{Which slices can occur for a couniversal inclusion?}',r'''
The marginal references to excision on the same two pages
are explained by XVI, pp.~16--18
\cite[157-4, scans~290 and 293--294]{GrothendieckDerivateursXVI}.
The pair \((6a),(6b)\) concerns a cube of covers. The
corresponding conditions on a single square have the two
directions of the opposite-edge test in
Proposition~\ref{prop:corrected-axiom-dependencies}.
The last marginal sign on p.~18 of the appendix is unclear.
The comparison just proved uses the specified transformation
in the crossing square. It does not entail the reverse
implication from a stratum inclusion to the opposite projection.
For that failure see Proposition~\ref{prop:pog41-point}.''')
fl+=read(K/'LINK_FLAG.tsv')
mc.append(dict(label='prop:corrected-axiom-dependencies',precedent='GrothendieckDerivateursXVI',locator='Proposition 3.1, p.18, 157-4 scan 294 lines 5–29',method='Compare a cover first with a degenerate source and then with a degenerate target. The two occurrences of an identity are in opposite pairs of positions.',status='The first instance needs clause c at line 23. Clause b remains correct in the second at line 25. Both implications in the book survive.'))
check('prop:corrected-axiom-dependencies','E:SA32:B-item-200494','The retraced letter at line 23 of 157-4 scan 294 must mean c by the target of the implication. Keep b in the next cube. The actual proof gives both correct directions, so no dependent use changes. See LINK_FLAG.tsv and LINK_ADVICE.md.','blind31 and coordinator')
check('prop:corrected-axiom-dependencies','E:SA32:B-item-200494','Recomputed the four truth assignments to the two opposite edges and both cube substitutions, including i false with j true. The b conclusion in the first substitution is always true, whereas the reverse edge can fail. See code/c2_rmodels.py.','coordinator','computation or formal certificate')
seq=[by['B-03128']]
n=seq[0]
assert getentry(n)['sources']==['K157-3-23#29']and not n['status']
n.update(statement='The cube and single-square tests cross-referenced on Appendix pp.17–18 are identified in XVI, pp.16–18. The crossing comparison holds in every degree and gives no reverse detection. The last marginal mark remains uncertain.',place='Chapter 32, par:sa42-return and Chapter 31, prop:pog41-point',printed_label='par:sa42-return',status='proved',checks=who+', blind31 and coordinator, '+now+'. 157-3, scans 353–355. 157-4, scans 290,293–294. Direct comparison of both pairs of edges, their transformations and the two degenerate squares. records/C2_LATE_FLAGS/LINK_ADVICE.md.',credited_to='A. Grothendieck, XII Appendix pp.17–18 and XVI Proposition 3.1. The positive and negative answers are credited at thm:link32-pushout and prop:pog41-point.',reason='The historical preliminary title is superseded by its own check_reason and direct page comparison. Distinguish mathematical identification of the endpoint from the final uncertain stroke.',processing_state=phase,printed_components='par:sa42-return; par:sa45-cut; prop:corrected-axiom-dependencies; thm:link32-pushout; prop:pog41-point')
check(n['printed_label'],n['source_id'],n['reason']+' The selected crossing functor defines the needed pushout. Unrestricted paths already fail for two parallel arrows. A strict cover with a reversed edge is a different assertion.','blind31 and coordinator')
links=read(K/'LINK_ADVICE.tsv')
for a in links:
 x=by[a['link_row']];v=by[a['item_row']]
 assert not x['status']and v['status']and v['source_id']==a['item_source'] and x['source_id']==a['link_source']
 assert a['key'] in ix[x['source_id']]['text'] and a['key'] in getentry(v)['sources']
 k=a['printed_components'].split(';')[0]
 assert set(a['printed_components'].split('; '))<=auxset
 note=a['proposed_scope']
 if x['row_id']=='B-03665':note='Use the right adjoint on the generated cosieve in Thomason, Definition 4.1, p.313. The pages 314–315 given by the index link are too late. The definition and applications in this book are unaffected.'
 if x['row_id']=='B-03672':note='The crossed 9 and the restored 4 refer to Corollary 4. The earlier reverse premise is still required.'
 ref=ix[x['source_id']]['statement_at'].split('agent_b/')[-1]
 scope='Same source relation as '+a['item_row']+' ('+a['key']+'). '+note
 x.update(statement=v['statement'],place='See '+k+' and the additional components listed for '+a['item_row'],printed_label=k,status=v['status'],checks=who+', blind31 and coordinator. '+now+'. Verified '+ref+' against '+a['source_item']+' by source key. See records/C2_LATE_FLAGS/LINK_ADVICE.tsv and the checks of '+a['item_row']+'.',credited_to=v['credited_to'],reason=scope,processing_state=phase,printed_components=a['printed_components'])
 seq.append(x)
 check(k,x['source_id'],scope+' Checked with the proof and references at '+a['printed_components']+'. No additional theorem is counted.','blind31 and coordinator','used and rechecked in this run')
assert len(seq)==25
for p,txt in files.items():
 if p.suffix=='.tex':auxset.update(re.findall(r'\\label\{([^}]+)\}',txt))
act=[by['B-IDEA-'+s] for s in ('R26','R28','R29')]
for row in act:
 assert all(k in auxset for k in row['printed_components'].split('; ')),row['printed_components']
print([p.name for p in files],num,[len(g)for g in it])
if '--apply' in sys.argv:
 for p,txt in files.items():p.write_text(txt)
 for k,v,j in zip(reg,it,num):
  if k!='INVENTORY':write(D/('ADMITTED_'+k+'.tsv'),v[j:])
 write(D/'ADMITTED.tsv',seq+act)
 update(*zip(reg,it))
