from c2_ch36 import *
ev,inv=tables('CHECK_EVENTS','INVENTORY')
d=A/'C2_007';base=len(ev)
assert not any('C2_007/verify' in x['outcome']for x in ev)
for label,file,txt in [
('par:xiv-two','b/ninth_checks','All four lifts and four naturality equations, the two discrete fibre objects and the constant comparison reproduced. The last print line on the endomorphism is interpreted by the proof, not derived by a separate assertion.'),
('ce:xiv-loop','b/ninth_checks','The strict comparison has one image point. This witnesses failure in the translation example. It gives no computation of the general derived comparison.'),
('lem:all-type-action','c/c2','The two orientations have 2 and 3 maps with 3 and 6 arrows. Twenty middle-block cases, reversal and hurried-map control match.'),
('cor:all-type-components','c/c2','Both fixed-end contractions and the two negative direction checks match. Restricted reverse reachability follows from monotonicity.'),
('counter:reach23-slice','c/c2','Exactly five slice arrows and no common predecessor of the two parallel arrows.'),
('par:c006-pairs','c/c4','Of 729 comparisons only 216 are componentwise.'),
('prop:paths-triangle','c/c4','All 456 maps have degree zero. The last-vertex map has degree one.'),
('par:c006-rectangle','c/c4','Exactly sixteen Boolean assignments, with the final node true in the separating assignment. No realization inferred.'),
('par:c006-endpoints','c/c4','Four lifting squares. The missing reverse arrow remains absent.'),
('par:c006-empty','c/c4','Compared the three weak-index patterns and their prescribed witnesses.'),
('cex:total-right-zeros','c/c4','The fork has initial object 0 and no common successor for 1 and 2. The W1 assertion uses a separate argument.')]:
 assert any(x['statement_id']==label for x in ev)
 ev.append(make(label,'SA32 final, 2026-11-27, agent '+file,'computation or formal certificate',txt+' Original script rerun and byte comparison, C2_007/verify.out. Finite data only.'))
write(d/'EVENTS.tsv',ev[base:])
update(('CHECK_EVENTS',ev))
print(len(ev))
