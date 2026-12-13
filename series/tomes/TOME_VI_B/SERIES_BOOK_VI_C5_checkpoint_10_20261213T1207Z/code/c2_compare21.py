from c2_source48 import *
out=late/'XII'
out.mkdir(exist_ok=True)
points=r'''2939|209:8–32 210:4|Clause (d) concerns the fibre of the mixed-arrow comparison. The subsequent marginal suggestion concerns the preceding criterion. The coend gives the same equivalence with no lifting hypotheses.
2944|216:10–12 217:4–15 218:4–10|At first the source of the hook is G and its target F. Even the first sentence on sheet 217 retains those names. The letters exchange during that page. It is F that is excluded in the factorization test once G denotes the ambient object. The last line on that page confirms the change.
2945|213:22–28 214:4–26|Fix an object x′ above x. An incoming arrow into x has exactly one lift into x′. For a pullback the two chosen lifts have the same image in the middle category by uniqueness. The input is X₁ as one also sees from the projection.
2946|217:15 218:4–10|Test the singleton added to the pushout of a subset. The old ambient complement maps bijectively onto the new complement. A relation sign in the second set does not type-check. The two existing flags on 218 are retained.
2948|209:15–32 210:4–16|An arrow from the replacement side to a complementary point factors through the seam. Changing the point on the seam gives exactly the coend relation. For a prescribed composite the classes form the components of its comma, giving clause (d).
3015|281:15–25 282:5|The source S′₀ of the intermediate structure arrow is the first new base. Associativity of pushout gives X′₀→X′ over its weak comparison to S′. An extra prime would require another change.
3021|281:5–25 282:5–16 283:4–14 285:10–35 286:4–23 288:16–34 289:3–12 291:4–15 293:4–41 296:6–25|The class under S changes by pushout. The next rectangle uses a fibred integral. In the later comparison two objects over S first vary independently, then S itself varies. These operations have three different domains.
3029|282:7–16 283:4–14|Both arrows in the ordinary pushout leave S. The factored arrow on sheet 283 starts at S. In the dual statement X is the input. Reversing either would not give the displayed composites.
3030|286:5–26 287:4–22 288:16–26|The full inverse image notation requires a projection onto I. Taking opposites reverses both sets of edges. With downward arrows U has an exit over 1→1′ and the gluing proof would fail.
3031|288:24–34 289:3–6|Compare the two displayed unions. The sets 0120′ and 010′1′ cover V with the indicated three-point intersection. W denotes no third piece here. Only forward gluing is needed.
3032|291:9–23 292:4–15|The localization takes the entire structural arrow as argument. The pullback on the X₁ side acts on X₂/S. The following formula recomputes the same localized object from the replacement.
3033|293:30–41 294:4–18 299:4–11|The punctured shape lacks vertex three. Restrict along its inclusion and use the right adjoint to add the vertex. The subscript on the extension and the restriction must refer to the same inclusion.
3034|294:4–14 296:6–25|Each of the two inputs can receive its own weak arrow. The descended functor has source the product of localizations. Closing after one factor would leave the second outside the identified domain.
3036|182:3–38 282:9–16 312:4–28 313:4–28 314:4–28|Both tests are the map from the integral on the input fork to the specified fourth value. Both transitions die on projection. The replacement calculation on 312–314 is the follow-through for the earlier forward reference.
3038|53:15–46 285:10–35|The two endpoint maps are weak sections of one weak arrow. Cancellation before localization tests W-membership. They become the same inverse in the localization. This gives both conclusions even without strong saturation.
3050|293:4–27 299:11–33|The displayed arrows are arrows in M with common target S. S itself changes at the next comparison. Working throughout in a fixed slice would preclude that step.
3051|293:22–36 299:4–33 309:6–12|Completing adds a fourth corner. The codomain must allow that corner, just as in the unit Q→i_*i^*Q. Restricting before writing the unit loses it.
3052|291:6–13 299:11–18 300:3–14|The leg is X₁→S. The comparison goes from the primed square to the unprimed one. After pulling back the latter to S′, cancellation on legs one and two uses f₁ and f₂ separately. The one-leg computation replaces just the other input.
3055|308:6–30|Each of the three targets imposes equality of the two composites into S. The weak comparison in each variable pulls back along a replaced leg. An unsubscripted absolute product would already give the wrong answer on two identity legs over two discrete points.
3056|309:16–40 310:3–10|The new base arrow is X′₀→X₀, not a structure arrow to a new S. Its second factor, from the barred object, is the fibration. This change makes the next strict product correct. The first comparison is weak by the premise on the first square.
3057|309:6–17 310:10–19|The titles both give 2. Distinguish the weak-leg corollary by its order and conclusion. With the latter indices the projection denoted f₁ there lies opposite p₁. The replaced leg is weak intrinsic and thus universally weak.'''
m={int(k.split('-')[-1]):(p,d) for k,p,d in [x.split('|') for x in points.splitlines()]}
checks=[];refs=[];w=[];prov=[];methods=[]
for x in mine:
 k=int(x['row_id'][2:]);l=x['printed_label'];e=x['source_id'];raw=getentry(x)
 at,body=m[k];sources=[]
 for y in at.split():
  j,rng=y.split(':');p=Path(f'input/B/his_french/157-3/157-3_scan{int(j):03d}.tex');a=p.read_text().splitlines();ln,_,last=rng.partition('–')
  assert len(a)>=int(ln)
  sources.append(j+':'+ln+('–'+str(min(int(last),len(a))) if last else ''));w.append(dict(sheet=int(j),name=p.name,lines=len(a),sha256=digest(p)))
 at='157-3, '+' '.join(sources)
 assert l in (B/'chapters/32_cocones.tex').read_text()
 refs.append(dict(row=x['row_id'],eid=e,label=l,source=at,comparison=body))
 if k==2944:x['statement']='On XII p.165 and at the start of p.166 the subobject is called G and its ambient presheaf F. During p.166 the letters exchange roles. It is F through which maps to G must then fail to factor.'
 if k==3057:x['statement']='The weak-leg assertion follows the pasting corollary. Third in order, it carries the same heading Corollary 2 in the manuscript.'
 x['checks']+=' '+who+', coordinator, '+now+'. '+at+'. '+body
 x['reason']+=' '+body
 x['processing_state']='Text compared with the archive transcription, diagram types and proofs. See records/C2_LATE/XII. The edition review is separate.'
 checks.append(make(l,e,'targeted proof check',at+'. '+body))
for l,method,loc in [
 ('prop:sa42-collage','Read the gluing criterion on mixed hom sets, then apply the unique lift in discrete fibrations.','Proposition 15(d), XII ms.158–159 and 162–167, 157-3/209–210,213–218'),
 ('par:sa45-base','Factor the cobase arrow first, then cancel the change on the two original legs. Compare the integral by weak cylinder sections.','XII lemma ms.2, Definition 3 ms.131, Proposition 16 ms.231–232 and the test ms.235, 157-3/53,182,281–282,285'),
 ('par:sa42-rectangle','Pasting by four inclusions into the opposite index. The fork in row three has a final object. Only the forward gluing implication enters.','XII ms.236–239, 157-3/286–289'),
 ('par:sa42-bases','Replace the other leg of a cospan. Pullback along the intrinsic map compares the two results. For a varying base, complete the square and use the unit.','XII ms.241–246,249–250,258–260, 157-3/291–296,299–300,308–310')]:
 key='GrothendieckDerivateursXII'+('c33' if l!='prop:sa42-collage'else'')
 methods.append(dict(label=l,precedent=key,locator=loc,method=method,status='Verified at the indicated archive passages. See records/C2_LATE/XII.'))
 prov.append(dict(statement='Chapter 32. Clarifications of the indexing ['+l+']',role='uses',names='Alexandre Grothendieck',sources=key+(' and GrothendieckDerivateursXII' if l=='par:sa45-base' else ''),locators=loc,new_and_whose=method+' Grothendieck supplies the argument. The current comparison records the variance and the hypotheses.',read='records/C2_LATE/XII/COMPARISONS.tsv and SHEETS.tsv',checked_by=who+', coordinator',checked_at=now))
assert len(m)==len(mine)==21
for name,arr in [('COMPARISONS',refs),('INVENTORY_candidate',mine),('SHEETS',list({x['sheet']:x for x in w}.values())),('METHOD_CREDITS',methods),('PROVENANCE_candidate',prov),('CHECK_EVENTS_candidate',checks)]:
 write(out/(name+'.tsv'),arr)
