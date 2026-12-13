from c2_31 import *
inv,ev=tables('INVENTORY','CHECK_EVENTS')
by={x['row_id']:x for x in inv}
specs=[
('B-02536','thm:rc42-fibre thm:rc42-minimum thm:rc42-arrows cor:rc42-unique','266–268, 290','Weak followed by intrinsic factorization implies all three comparisons. The first two alone need not imply invariance through intermediate full subcategories.','Replacing the base and cancelling proves the two comparisons on intrinsic objects. The same factorization internal to a full intermediate category gives its localization. The five-object strongly saturated example separates the converse and the new count resolves the earlier minimum question.'),
('B-03002','thm:rc42-minimum thm:rc42-fibre prop:rc42-perfect','267, lines 4–19, and 268, lines 5–23','The implication from (a) and (b) to (c) fails. It holds with intrinsic factorization. In categories, full subcategories containing the perfect objects for the minimum or given localizer do compute the localized slice.','Only one object over the top of the five-object example lacks the weak replacement. The added vertex is separated in the intermediate localization. For the proposed smaller class the one-sided path gives internal natural weak replacements in both choices of perfect subcategory.'),
('B-02991','thm:rc42-fibre prop:biloc33-enough prop:rc42-meet ce:sa46-boolean','258–259, 264–266','A weak then intrinsic factorization at each map suffices for derived pullback on the localized slices and gives axioms (a) and (b) together.','The localization comparison lets pullback on intrinsic objects descend, since a weak map between them is universally weak. The projection argument for monomorphisms gives a separate implication with explicit hypotheses. The informal expectation about frequency is not a general logical assertion.')]
for rid,co,pages,st,why in specs:
 x=by[rid];assert not x['status']
 l=co.split()[0];assert all(('\\newlabel{'+lab+'}')in (B/'TOME.aux').read_text()for lab in co.split())
 proof=who+' '+now+'. 157-3, '+pages+'. See records/C2_33/ORIGINALS.md, SUPPLEMENTS.md and C2_BLIND33/witness.py. '+why
 status='false as stated, with the counterexample and the corrected statement'if rid=='B-03002'else 'proved'
 x.update(statement=st,printed_label=l,place='Chapter 33, sections 1–2',checks=proof,status=status,credited_to='Alexandre Grothendieck, XII, Montpellier 157-3, '+pages+'. Resolution and hypotheses compared with RESIDUE C.1–C.3, C.6 and C.8.',reason=why,printed_components='; '.join(co.split()),processing_state='Cumulative statement or manuscript question matched to its strongest checked form.')
 ev.append(make(l,x['source_id'],'refuted, with the refined statement '+l if rid=='B-03002' else 'targeted proof check',why+' 157-3, '+pages+'.'))
ev.append(make('thm:rc42-minimum','E:RESIDUE:C.8','computation or formal certificate','All 66 cospans verified independently. For slice sizes six and seven the typed order enumeration leaves five renamings and zero candidates respectively. See C2_BLIND33/witness.py and C2_33/rigidity.out.'))
ev.append(make('prop:rc42-meet','E:RESIDUE:C.8','targeted proof check','Corrected the new findings. Full faithfulness suffices for (b), but the three-parallel-arrow counterexample rules out factorization. Essential surjectivity at every base is part of (a).'))
update(('INVENTORY',inv),('CHECK_EVENTS',ev))
