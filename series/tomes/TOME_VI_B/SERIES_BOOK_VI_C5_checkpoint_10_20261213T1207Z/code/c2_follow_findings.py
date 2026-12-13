from c2_31 import *
ev,mc=tables('CHECK_EVENTS','METHOD_CREDITS')
t=ev[8193:]
for x in t:
 if 'statement’s id' in x['type']:x['type']='refuted, with the refined statement '+x['statement_id']
assert len(ev)==8422
checks=[
('lem:fin-rank','The flag-complex degree count belongs to the human literature. Kahle and Erman–Yang now lead the Chapter 20 proof. The cycle-rank consequence in 35.2 follows by subtracting the vertices and adding one, with d=1 still giving one. The finite support obstruction is unchanged.'),
('lem:fin-trivial','For 608.5 distinguish finite corners from a finite biset. The unrestricted degree-two isomorphism fails. The collapse map splits, and its displayed cokernel vanishes under the actual FINMON hypotheses. The projective-plane consequence uses the retraction. The two-arrow acyclic application in 35.10 uses Mayer–Vietoris with the acyclic corner, so no use of the false unrestricted isomorphism survives.'),
('prop:mc-adj','The wrong pulled-back denominator would invalidate the unit triangle on a general X. The counit now inverts i_X in its original slice. Restriction of the projection and naturality on a fibred representative prove the triangle. The passage to locally constant systems uses the resulting adjunction, not the discarded denominator.'),
('ce:mc-detection','The negative answer concerns arbitrary relative categories. There is no implication against the model-category axioms used earlier. Groth 1.36 supports the derivator conclusion, Zhang 2.4 the finite comparison. Foreword states the obstruction separately.'),
('prop:choice-contract','The noncommutative one-object example fails, since interchange forces commutativity. The abelian C2 example retains the nontrivial loop. The contraction uses coaugmentation, not monoidality. No change in the contraction or in the nonfilteredness proof.'),
('prop:choice-proper','A single-base test cannot characterize the unrestricted change-of-base condition. Retain preliminary base changes. The smooth-representative arguments require only fibre comparisons. The fork verifies the distinction, so the derived restriction criterion is unaffected.'),
('par:mc-products','Removed the one-sided product assertion. An arbitrary fixed factor defines a functor after replacing its argument. This does not identify it with the categorical product by the image of the raw factor. Requiring two smooth representatives restores the calculation.'),
('ce:san-reflection','The calculation at 127 already corrects the scope of 120. Locally constant replacement gives restriction of the reflection. The restriction criterion of 34.12 uses precisely this distinction and the independent fine replacement.'),
('par:choice-lifts','The earlier SA32 fork is cross-referenced at its second use. The limits of sizes two and one show why the local-system comparison cannot be used for arbitrary coefficients. The covering example has actual lifts, so remains valid.'),
('par:choice-transport','Groth 1.24 alone is insufficient for the cited pointwise comparison. Use 1.30 after reversing conventions. The lift and stabilizer calculations separately establish the covering assertion for the stated action.')]
for l,body in checks:ev.append(make(l,l,'used and rechecked in this run','C2 002. '+body))
for z in read(B/'records/C2_METHOD_1/METHOD_CREDITS.tsv'):
 body='C2 002. Method comparison at '+z['precedent']+' '+z['locator']+'. '+z['method']+' The comparison concerns the proof at this site. No priority claim is based on it. See records/C2_METHOD_1/README.md and the two patches for limits on scope.'
 ev.append(make(z['label'],z['label'],'targeted proof check',body,'texruntime'))
a=B/'records/C2_LATE'
write(a/'FOLLOW_THROUGH.tsv',ev[-68:])
update(('CHECK_EVENTS',ev))
