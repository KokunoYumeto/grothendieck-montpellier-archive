"""Explicit review of all 61 owned supplemental nested-math candidates."""
from pathlib import Path
import json
R=Path('/workspace/scratch/11746215f628/final_work/reports')
source=R/'BOOK_NESTED_MATH_AUDIT.json'
candidates=[r for r in json.loads(source.read_text())['candidates'] if r['page'].split('_')[0] in {'156-3','156-4','156-5','149','148','142'}]
review={}
def add(ids,decision,reason):
 for sid in ids.split():
  assert sid not in review
  review[sid]={'decision':decision,'reason':reason,'actual_correction_needed':False}
AB='prescribed abbreviation expansion; mathematics unchanged'
VS='prescribed verbal-sign expansion; mathematics unchanged'
PT='prose translation; mathematics unchanged'
add('156-3_scan022-U0010 156-3_scan022-U0011',AB,'The raised t belongs to élém., an abbreviation of élément. Both alternatives become element; it is not an exponent of a mathematical variable.')
add('156-3_scan022-I0003',AB,'The raised t belongs to néc., expanded as necessarily inside the retained underline; no mathematical object is involved.')
add('156-3_scan023-U0005',VS,'The first = alternative means même/even in L est même séparé. The second alternative is the genuine Leftarrow, retained in its own dollar math span. The projection boundary changes but the arrow and both alternatives remain.')
add('156-4_scan007-D0017 156-4_scan007-U0013',VS,'Donc = is the alternative Thus likewise; the sign is the word même, not an equation. The competing Donc on reading remains Thus we.')
add('156-4_scan015-U0023',AB,'formell raised t is the abbreviation of formellement. All three lexical alternatives are written out as formally; the t is not a mathematical exponent.')
add('156-4_scan017-U0006',VS,'The underlined-m, barred-m and = readings express even. The competing genuine subseteq alternative remains mathematical and unchanged.')
add('156-4_scan034-D0014','projector limitation; mathematics unchanged','The adjacent source dollar boundaries in $Y,Z$ and the sequence $unsure{Y|X},Z$$ll X$ lead the conservative projector to absorb subsequent ordinary prose. Inspection of both complete raw arguments confirms that X,Y,Z, the ll relation, all Fig numbers and mathematical alternatives are unchanged. Only the French verbs/connectives and abbreviations are translated.')
add('156-4_scan038-U0009',VS,'The plural même-sign becomes same; the genuine Rightarrow alternative is retained unchanged.')
add('156-4_scan040-D0004',VS,'In X prime,Y prime sont = disjoints, = is the adverb even. Every X prime/Y prime/Z formula, inequality and relation in the enclosing deleted paragraph is unchanged.')
add('156-4_scan062-U0023',VS,'The first alternative is the adverb même/even; the competing double hyphen is retained. No mathematical expression was removed.')
add('156-4_scan074-D0024',VS,'The phrase et de barred-m becomes and likewise, while comme becomes as. The deleted bar-G/bar-H alternatives, equality to F/K, both preceq relations, rotated equality and final bar-G=F are identical.')
add('156-5_scan007-D0005',VS,'De ensuremath{=} is the word likewise. The separate x-in mathematical alternative inside the following uncertainty is unchanged.')
add('156-5_scan009-D0003',VS,'le ensuremath{=} raisonnement means the same reasoning. All B, Phi/Psi, membership/inclusion and support formulas in this deleted argument are preserved.')
add('156-5_scan010-D0010',VS,'la = que si means the same only if. Phi and Phi-circle remain unchanged inside the deleted sentence.')
add('156-5_scan020-U0003',AB,'The raised ts in élém. marks the plural word elements; the other two readings remain elements and singular element respectively.')
add('156-5_scan020-U0015',AB,'The raised t in élém. marks the word element, not a mathematical exponent. Both alternatives remain present as element.')
add('156-5_scan031-D0015 156-5_scan031-I0003 156-5_scan031-U0019',VS,'The nested alternative = un plus petit uses the adverb even: even a smallest. The competing has a smallest reading and all nested deletion/insertion/uncertainty wrappers remain.')
add('156-5_scan032-U0009',AB,'Both occurrences of précédemm raised t are lexical abbreviations of previously, one in the TikZ text node and one in the deleted prose alternative. The complete raw drawing coordinates, paths, condition letters and two alternatives remain; only the verbal ending disappears from the math projection.')
add('156-5_scan032-U0013 156-5_scan032-U0021',AB,'The raised t completes précédemment; both readings become previously. This is a word ending, not a mathematical power.')
add('156-5_scan032-D0008',AB,'The deleted paragraph contains the same précédemment/precedemm-raised-t alternative. Its expansion to previously accounts for the projected difference; condition letters a,b,c,d are unchanged.')
add('156-5_scan033-D0014','abbreviation expansion and prose alternative; mathematics unchanged','The raised t belongs to the abbreviated stratum wording, written out in the open-stratum alternatives. In the deleted F|A|la alternative, la is the article the; F and A remain unchanged. The implication, phi map, set differences, circles, primes and equality phi(A prime)=A are all preserved.')
add('156-5_scan033-U0015',AB,'The raised t in the abbreviated stratum wording is a lexical ending, written out in the open-stratum alternative. All three alternative slots are retained.')
add('156-5_scan033-D0015',PT,'The three alternatives are the symbols F, A, and the French article la. Only la becomes the; F and A remain unchanged.')
add('156-5_scan039-I0008 156-5_scan039-U0018',VS,'The first marked alternative is even with the transcribed following apostrophe retained. The genuine Leftarrow alternative and the surrounding tau-prime restriction equation remain exact.')
add('156-5_scan040-U0001',AB,'visibl with raised mt is the word visibly. Its two readings remain visibly/visibly, with no mathematical exponent intended.')
add('156-5_scan040-U0002',AB,'The marked raised t/t endings complete exact... as exactly. Both English alternatives preserve the uncertain suffix ly.')
add('156-5_scan042-U0009',VS,'The first = is the adjective same before the cancelled word topology; the second alternative retains the cancelled topology alone. All marks remain.')
add('156-5_scan043-U0011',VS,'The alternatives complete French lui-même. Both are rendered by self in English it-self, preserving the two alternatives; neither sign is an equation.')
add('156-5_scan043-U0016',AB,'fin with raised le is the lexical abbreviation finale. Both alternatives become final.')
add('156-5_scan043-D0012 156-5_scan043-U0019',AB,'The raised t belongs to propri., an abbreviation of properties in the middle reading. The three verbal alternatives remain has the properties/the properties/has the properties.')
add('156-5_scan045-U0007 156-5_scan047-U0017',VS,'The marked = is the word same in the closure/topology sentence; the uncertainty slot remains as same.')
add('149_scan011-I0001',AB,'The raised t in p marks the word point in generic point. Spec K=eta remains exactly the same equation.')
add('149_scan029-D0001',VS,'The barred-m/= alternatives are both the adverb even before localizations. The pi_1(X), characteristic p>0, prime-to-p condition, and ell-not-equal-p formulas are unchanged.')
add('149_scan033-I0001',VS,'lui-barred-m is the reflexive itself; the sign is part of the word même, not a mathematical expression.')
add('149_scan036-D0002 149_scan036-I0007',VS,'The inserted = modifies induced abelian coverings and becomes even. The isogeny alternatives, n prime to G/p alternatives, Q_n membership and multiplication equation remain unchanged.')
add('149_scan038-D0001',VS,'ces barred-m-s identifications means these same identifications. All formulas in the complete deleted paragraph, including the pinched curve alternatives, fibers, J_Y exponent alternatives and invertible sheaf, remain unchanged.')
add('149_scan079-D0001',VS,'on n’a pas = besoin is one does not even need. The pi and both pi_1 terms in the multiline deleted note remain exact.')
add('149_scan093-I0003',VS,'s’identifie de = à becomes is likewise identified with; this is the verbal même-sign.')
add('149_scan113-U0003',AB,'pt and p raised t are two abbreviations of point. They are written out as point/point; p raised t is not a power in this context.')
add('149_scan130-I0008',VS,'elle = surjective uses even as a verbal modifier. No mathematical formula is removed.')
add('148_scan033-D0011',VS,'de parenthesized-math = type means of the same type. The II_1 and III_1 labels and tw_{1/6} expression in the deleted block are unchanged.')
add('148_scan061-U0024',VS,'The first = alternative is even; the competing cancelled ou becomes cancelled or. Both alternatives and the deletion remain.')
add('148_scan063-D0001',PT,'The alternatives are the symbol Gamma and the adjective top., expanded as topological. Gamma is unchanged; the word is not an object identifier.')
add('148_scan067-U0021 148_scan067-D0006',VS,'et = la donnée means and likewise the datum. The torsor group, gamma alternatives, gamma equality and all intervals/circular-sum formulas remain unchanged; text macros within the formula translate only ordinary prose.')
add('148_scan071-U0005',VS,'The three readings la/= /en are lexical alternatives the/same/in. The middle = is the word même, not an equality between operands.')
add('142_scan058-I0001 142_scan058-U0001',VS,'All three = signs in the alternatives mean same. Inspection confirms that both languages retain three epsilon occurrences and two r occurrences in the same alternatives. The projector’s alignment of repeated dollar boundaries makes the diff look larger, but no epsilon or r is changed or lost.')
add('142_scan076-D0001',VS,'dans une = comp. connexe means in the same connected component. T_alpha and T_beta remain exact.')
add('142_scan093-I0007',PT,'pr is the abbreviated preposition pour before x prime in E_0, expanded as for. Its forall alternative, the Theta transform and the deleted x-prime membership formula remain unchanged.')
add('142_scan098-U0003',VS,'In the fragmentary reading On l =., the = is rendered same, while the undecided l fragment and punctuation are retained. The competing On lie is We link. No mathematical operands surround the verbal sign and no formula is supplied.')
add('142_scan116-U0004',VS,'et = is and even. The other reading is the genuine not-equal symbol, which remains unchanged.')
assert len(candidates)==61 and len(review)==61
assert set(review)=={r['source_id'] for r in candidates}
out=[]
for r in candidates:
 out.append({'source_id':r['source_id'],'page':r['page'],'French_line_after_layout_patches':r['French line after layout patches'],'English_line_after_layout_patches':r['English line after layout patches'],**review[r['source_id']],'French':r['French'],'English':r['English'],'French_projection':r['French projection'],'English_projection':r['English projection']})
(R/'topology_NESTED_MATH_DISPOSITIONS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('61 candidates inspected; 61 explicit dispositions; 0 actual corrections needed.')
