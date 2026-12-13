"""C2 TOME_VI_B, blind31. Generate source-reading candidates, 2026-12-11 UTC.
No changes to source texts or central registers.
"""
import csv,json,datetime,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent
W=P.parents[3]
B=P.parents[1]
I=W/'input/B'
flags=[]; scoped=[];mapping=[]
def flag(key,n,line,has,read,why,level='certain as interpretation'):
    f=f'157-3_scan{n:03}.tex'
    ms=n-51 if n<=218 else n-50
    source='XII ms.'+str(ms)+' (PDF '+str(n)+', footer '+str(n-1)+'). '
    flags.append(['157-3',f,str(line),has,read,source+why,level])
    mapping.append([key,f,str(line),len(flags)+1])
def result(key,verdict,reason):
    scoped.append([key,verdict,reason])
result(2939,'no flag','The first two lines of 210 refer expressly to §1 after Proposition 15. The placement request is documentary.')
result(2944,'flag for nonfactorization only','Both diagrams are meaningful. On 216 and at the start of 217, G is the subobject. The small diagram partway down 217 changes to F as subobject. The surrounding text at first retains one old letter.')
flag(2944,217,6,r'x\longrightarrow G qui ne se factorisent pas par G',r'x\longrightarrow G qui ne se factorisent pas par F','A map to G always factors through G itself. The new diagram has F as subobject. Compare line 15, the primed condition on line 6, and the first line of p.167. This emends only the repeated letter.')
result(2945,'two uncertain letters resolved contextually','The apparent alpha has the shape of a handwritten X with a close lower stroke. The names in the surrounding text and the diagram support X.')
flag(2945,213,28,r"\unsure{\alpha'|X'}",r"X'",'The prose immediately names the category over X as X prime. The lower stroke on the last line resembles alpha. Compare the same name on the following leaf.','likely visually, certain in context')
flag(2945,214,26,r"\unsure{\alpha_1|X_1}",r"X_1",'The two input objects of the pullback are X₁ and X₂ over X₀. The first factor has the same role as the upper left entry of the cospan.','likely visually, certain in context')
result(2946,'existing flag','The angle-shaped mark on 218 line 7 occurs in a complement comparison. READING_FLAGS.tsv already records the set difference and the fixed variable on line 10.')
result(2948,'no flag','The condition on the lift fibres is Proposition 15(d) on 209. Comparing the mixed-arrow formula with the earlier gluing argument concerns the proof method.')
result(3015,'flag double prime','The end of 281 looks like a doubled prime. In the centre of the diagram and at the beginning of 282 there is one prime.')
flag(3015,281,25,"X''_0","X'_0",'The middle row has base S′₀ and object X′₀, the pushout of X to that base. The sentence continues on scan 282 with X′₀→X′. The final superscript on this leaf appears doubled.')
result(3021,'no renumbering','The transition from the gluing argument to homotopy fibres occurs on 290. The number 18 recurs on 286 and 296. Identify these two results by pages 236 and 246 and their different subjects.')
result(3029,'two contextual flags','The inserted source in the dual argument and the base arrow in the subsequent pushout are independent issues. The factorizations are on 282–283.')
flag(3029,282,7,r"X'\longrightarrow\widetilde Y\longrightarrow Y",r"X\longrightarrow\widetilde Y\longrightarrow Y",'The dual sentence factors X→Y. It immediately specifies X→Ỹ as the cofibration. The tiny mark above the first X is inconclusive as a prime.','likely visually, certain in context')
flag(3029,282,13,r"S'\longrightarrow S",r"S\longrightarrow S'",'The square just below changes base from S to S′, as does the factorization through S′₀ on scan 283. The preceding prose puts the prime on the other term.')
result(3030,'base name and orientation','Retain the downward arrows of the original rectangle. Reverse the verticals in the indexing category of its fibred integral. Its horizontal arrows are already reversed.')
flag(3030,286,23,r"catégorie fibrée sur \mathscr X",r"catégorie fibrée sur I",'The handwritten symbol repeats the total category. The six-object base was just named I, and inverse images in the next phrase are taken over full subcategories of I.')
flag(3030,286,'20, 33, 37',r"0\to0', 1\to1', 2\to2' in I and the indicated restrictions",r"0'\to0, 1'\to1, 2'\to2 in the opposite indexing category",'Keep the original upper and lower names. In the fibred convention all arrows reverse. A downward arrow 1→1′ would leave U inside V, contrary to the cosieve assertion on scan 288. This correction is to the index diagrams alone.')
result(3031,'cover name and comma claim','The unexplained W after U is neither the weak class nor a further cover piece. A separate overstatement on the same page concerns a fork.')
flag(3031,288,28,'U,W',"U,U'",'The preceding line writes V=U∪U′ and gives U∩U′. The two total subcategories immediately below again have indices U and U′.')
flag(3031,288,22,'elles ont toutes un objet initial','each has an initial or a terminal object','For the third inclusion, at the omitted vertex 0 the predecessors form 2→1←1′ in the opposite index. That category has a final object and no initial object. Only contractibility is needed.')
result(3032,'missing parenthesis and ambiguous index','The order W,X versus X,W varies. This is harmless notation. The unclosed expression on 291 and the argument displayed on 292 have distinct locators.')
flag(3032,291,15,r'p_1^*\bigl(ho^{lc}_{S,W}(X_2/S).',r'p_1^*\bigl(ho^{lc}_{S,W}(X_2/S)\bigr).','The argument of the derived restriction is the localized object X₂→S. Compare the complete expression at the top of scan 292. Either subscript order is comprehensible.')
flag(3032,292,6,r'X_{\unsure{2|1}}/S',r'X_2/S','Restriction along p₁ compares the product with the pullback of the replacement of X₂. The preceding factorization and the target over X₁ determine the index.','likely visually, certain in context')
result(3033,'notation flag only','The character by the inclusion looks closer to u or v in isolation. Use i to agree with the extension i_* here and at the top of 294.')
flag(3033,293,35,r'\unsure{v|u|i}:\Psi\longrightarrow\Psi^{\sim}',r'i:\Psi\longrightarrow\widetilde\Psi','The preceding extension is denoted i_* and the next page repeats it. The inclusion is determined by the three objects. Naming it i is a normalization, without a claim that the isolated stroke is a dotted i.','contextual normalization')
result(3034,'flag delimiter','The parenthesis on the left below the square has no visible close after the second factor.')
flag(3034,296,21,r'\bigl(=(M_{/S})(W_S)^{-1}\times(M_{/S})(W_S)^{-1}',r'\bigl(=(M_{/S})(W_S)^{-1}\times(M_{/S})(W_S)^{-1}\bigr)','Both inputs to the descended product functor are localized separately. The identification below the other vertex has its own delimiters.')
result(3036,'forward reference resolved','Definition 3 on 182 and Proposition 20 on 312–314 are both about the specified comparison from the integral of the input span. The latter was checked visually in records/C2_LATE_31.')
flag(3036,282,16,r'déf. 3 p. \unsure{131|191}','déf. 3 p. 131','Definition 3 on scan 182 uses the canonical map from the integral on the three input corners. The subsequent cross-reference to Proposition 20 on ms.262 is correct.','certain for the reference')
result(3038,'no flag','Scan 285 expressly cites the lemma on p.2. The transcription of 053 lines 15–35 states equality after localization and the separate membership assertion. Both follow using the cylinder projection.')
result(3050,'ambient category flag','The name at the right of the small cospan looks like S. The ambient diagram category is specified on the same line.')
flag(3050,299,17,'dans S','dans M','The objects of M(Ψ) are diagrams in M. The vertex S is allowed to change. The input cospan is not a diagram internal to one such S.')
result(3051,'completed shape flag','The last Ψ on 299 lacks its tilde. The earlier occurrences have it.')
flag(3051,299,33,r'\mathscr F\longrightarrow\mathrm{Ho}_W(\Psi)',r'\mathscr F\longrightarrow\mathrm{Ho}_W(\widetilde\Psi)','Lines 6 and 27 specify the target. The displayed completion includes the fourth vertex, the pullback. Restriction alone would forget it.')
result(3052,'arrow and missing subscript','The unprimed side of the cube has its left arrow pointing up. The text specifies Q′→Q and the common base S. The comparison further down uses both input weak maps.')
flag(3052,300,3,r'S\arrow[uul] to X_1',r'X_1\arrow[ddr] to S','The left cospan has legs X₁→S←X₂ and the primed cospan has the same orientation. Compare the construction on scan 299. Read the maps between the two squares in the direction Q′→Q specified below the drawing.')
flag(3052,300,10,r'f_1,f\in W',r'f_1,f_2\in W','The proof checks g₁ and g₂ separately by cancellation with the corresponding components of the weak base-change comparison. It has assumed f₀,f₁,f₂ weak and is still proving the assertion for f₃.','certain as interpretation')
result(3055,'two implicit bases','Both missing subscripts are restored from the first fan and the common-base hypothesis. The omissions are intelligible shorthand.')
flag(3055,308,'22, 24',r'X_1\times\overline X_2 and \mathrm{id}_{\overline X_1}\mathbin{\times}i_2',r'X_1\times_S\overline X_2 and \mathrm{id}_{\overline X_1}\mathbin{\times_S}i_2','The first fan makes the common base explicit. The next diagram and the two comparison maps are in the same slice over S.','contextual expansion')
result(3056,'pasting factorization and subsequent reduction','The triangle at the bottom of 309 shows the relevant barred source. The next page resumes with the renamed vertical map.')
flag(3056,309,40,r"(X'_0\to X_0)\in\mathrm{Fib}_W",r"(\overline X'_0\to X_0)\in\mathrm{Fib}_W",'The original arrow is the one being factored. The triangle supplies a weak map into the barred object, followed by the fibration from that object to X₀.')
flag(3056,310,3,r'X_0\to S',r"X'_0\to X_0",'The replacement on scan 309 allows taking the left vertical map of the pasted squares to be an intrinsic fibration. The following product X′₀×_{X₀}X₁ is formed using that arrow. There is no additional S in this rectangle.')
result(3057,'no renumbering','Corollaire 2 is legible on both 309 and 310. The second one concerns the weak projection corresponding to a weak leg. Distinguish by page and conclusion.')
def save(name,head,rows):
 with (P/(name+'.tsv')).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
def key(n):return 'B-'+str(n).zfill(5)
assert len(scoped)==21
assert {key(r[0]) for r in scoped}=={r.split()[0] for r in (P/'MINE.log').read_text().splitlines() if r.startswith('B-')}
save('READING_FLAGS_candidate',(B/'READING_FLAGS.tsv').open().readline().rstrip().split('\t'),flags)
save('FLAGS_MAP',['row_id','page_file','line','candidate_line'],[[key(i),*r] for i,*r in mapping])
save('DECISIONS',['row_id','action','evidence'],[[key(i),*r] for i,*r in scoped])
examined={int(r['page']) for r in csv.DictReader((P/'SCANS.tsv').open(),delimiter='\t')}
with (P/'TRANSCRIPTS.sha256').open('w') as f:
 for n in sorted(examined|{53}):
  t=I/f'his_french/157-3/157-3_scan{n:03}.tex'
  print(hashlib.sha256(t.read_bytes()).hexdigest(),t.relative_to(I),file=f)
print(datetime.datetime.now(datetime.timezone.utc),len(examined),'images,',len(scoped),'decisions and',len(flags),'proposed flags')
