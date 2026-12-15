from pathlib import Path
import csv,json,hashlib,datetime,fitz,re
A=Path(__file__).resolve().parent
B=A.parent.parent
C=Path('.')
assert (C/'input/B/index/ENTRIES_TOME.tsv').exists(), 'run from the shared project root'
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=ai+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind37'
def read(p):
 with open(p,encoding='utf8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,h,rr):
 with (A/(p+'.tsv')).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(h.split() if isinstance(h,str) else h)
  w.writerows(rr)
csv.field_size_limit(10000000)
iv=read(B/'INVENTORY.tsv');iv={x['row_id']:x for x in iv}
L='par:xvi-sum-readings'
Q='par:xvi-points'
N='not printed'
K='known, cited'
P='proved'
nondoc='not printed, nonmathematical record'
entries=[
(3491,L,K,'The relative fibration test concludes on the leaf introducing the two implications for sums. The adjunction lemma then leads to the component test and the study of discrete objects.', 'pp. 4–15, scans 273, 275–287 and the cancelled typescript between scans 273 and 275.','Read the absolute and relative versions separately. The point argument resumes on displaced leaves. The cancelled page is identified in the preceding paragraph.', '2–8, 10–11','020–063','par:xvi-direction par:xvi-leaves prop:wk27-split prop:wk27-sums '+Q),
(3505,L,K,r'In \((4\mathrm a)\) the functor is defined by \(f=\coprod_i f_i\) and the conclusion is \(f\in W\).','p. 9, scan 279, line 4.','One functor is defined by summing a family. Only the second sign denotes membership. The supplied French file already has the typed reading.', '5','033','prop:wk27-sums'),
(3506,L,K,r'Proposition 2.7(c) says that the full subcategory on nonempty objects is inequivalent to a point. The converse to the implication from \((5)\) fails for weak localizers.','p. 12, scan 282, lines 21–23.','The edition supplies pas and separates the next condition. The merger example has infinitely many isomorphism classes while a weak arrow merges two components.','7','051–052','ce:wk27-merge prop:wk27-chain'),
(3507,Q,K,r'The ambient class is \(W\subseteq\mathrm{Fl}(M)\).','p. 13′, scan 283, lines 8–10.','The first mention changes C to M. The displayed conditions and the localization both use M. The later C carries no separate definition.','10','072','prop:wk27-discrete'),
(3508,Q,P,r'After \(X_{2n-1}=\varnothing_M\), the second conclusion is \(X_{2n-2}=\varnothing_M\).','p. 13′, scan 283, lines 21–24. See also scan 284, line 33.','Strict initiality applies to the forward arrow into the just identified object. The edition repeats the previous index. Condition (5) directly rules out a weak arrow from the empty to a nonempty category.','10–11','073–075','prop:wk27-discrete'),
(3510,L,K,'The reference in Lemma 2.6 points to descent of both adjoints and of their unit and counit, given both preservation assumptions.','p. 11, scan 281, lines 12–31. XII, 157-3, p. 248, scan 298, lines 8–16.','The two inclusions match in order. Naturality for the formal inverses follows by inverting their images. An unrestricted comparison of families does not follow.','6','049','par:m19-relative prop:wk27-criteria ce:wk27-fence'),
(3511,N,nondoc,'The end of the adjective standard and any question mark in the heading on connectedness have no effect on the proof or definition.','pp. 6, 8, scans 276, 278, lines 19 and 23.','Keep the spelling and heading of the French files. The edition uses standard and a heading without a question mark. The component test is separately stated on p. 12.','4–6','',''),
(3512,L,P,r'The initial arrow belongs to \(\mathrm{Cof}_W\) exactly when \(1_X\amalg f\) belongs to \(W\) for every weak \(f\).','p. 9, scan 279, line 10.','Cobase change along the initial arrow is adjoining the fixed summand. The class tested at the output is W. The edition supplies this reading.','5','036–038','prop:wk27-sums'),
(3513,L,K,r'The reference localizer at the end of the marginal note is \(W_\omega\), the least weak localizer.','p. 12, scan 282, line 19. See p. 83, scan 359, lines 13, 16, 19.','The later statement explicitly defines the least class, names the same fibre condition, cites XII Theorem 2 at p. 20, and refers back to Proposition 2.7 at p. 12. The edition gives omega at the first site. This resolves the mathematical referent without deciding the shape of the pen stroke.','7 note 5, 44','054','par:xvi-descent thm:wk27-perfect cor:wk27-connected'),
(3514,Q,K,'One sequence completes the argument about maps from a point. The other introduces cube tests, Brown’s argument, Dwyer maps and the comparison with one square.','pp. 16–18 and 15′–26, scans 288–302.','The forward comparison and the question about factorization alone are distinguished. The latter is the margin at scan 302, line 9, and note 19 in the edition.','8–18','064–077','prop:wk27-discrete lem:wk27-span prop:wk27-brown rem:wk27-scope'),
(3530,Q,K,'The general adjunction on scan 288 continues on scan 291. The comparison of two covers on scan 290 continues on scan 293.','pp. 16–17 and 16′–17′, scans 288, 290–291 and 293.','The unfinished statement on applying the point functor joins directly to its bijectivity formula. The other pair continues the three implications in the cube. The edition uses distinct primed page labels.','8–9, 12–13','064–069','prop:wk27-discrete lem:wk27-span')]
out=[];ee=[]
for i,k,status,st,loc,why,pp,aa,parts in entries:
 x=iv[f'B-{i:05d}'].copy()
 source=x['source_id'].split('-')[-1]
 credit='Alexander Grothendieck, XVI, edition pp. '+pp+'. '+('XII, manuscript p. 248. ' if i==3510 else '')+'Previous record SA32-'+source+', SA32 agent b, '+ai+', 27 November 2026.'
 if aa:credit+=' DER XVI-A'+aa+', '+ai+'.'
 if i==3508:credit+=' DER XVI commentary on p. 15′, lines 126 and 128 of the supplied blocks.'
 x.update(statement=st,place=('Chapter 45, '+k+', ' if k!=N else '')+'Montpellier 157-4, XVI, '+loc,printed_label=k,status=status,checks=who+', '+now+'. Targeted proof and source check. See records/C2_XVI_SUMS/COMPARISON.md and SOURCE_RECEIPTS.tsv.',credited_to=credit,reason=why,processing_state='Checked at the indicated scope.',printed_components='; '.join([k]+parts.split()))
 out.append(list(x.values()))
 ee.append([k if k!=N else x['row_id'],now,who,'targeted proof check',why,x['source_id']])
save('INVENTORY_candidate',list(x),out)
save('CHECK_EVENTS_candidate','statement_id date who type outcome original_statement_id',ee)

flags=[
(276,'19','standard','Retain standard.','The edition p. 4 has standard. The final letter is less clear on the manuscript leaf.','likely'),
(278,'23','de connexité','Retain the heading without a supplied question mark.','The edition p. 5 has no question mark. The mathematical content is separately stated on scan 282.','likely'),
(278,'32','Proposition 2.4','Proposition 2.1 in the edition.','There is a second Proposition 2.4 at the top of 280. Use the location to distinguish the two.','sure'),
(279,'4',r'\(f=\coprod f_i\in W\)',r'Keep equality followed by membership.','The supplied text agrees with the edition, p. 5. The first sign, less clear in the photograph, defines the functor.','sure'),
(279,'8',r'Loc 4',r'Loc \(4\mathrm a\) for the filtered extension.','A filtered colimit of finite sums gives preservation. Reflection is separate. See Proposition 7.8 and the parenthesis on p. 5 of the edition.','sure'),
(279,'10',r'Final \(\mathrm{Cof}_W\) with inserted C',r'Final \(W\). Retain the first \(\mathrm{Cof}_W\).','Cobase change along the initial arrow must preserve weak maps. Edition p. 5 uses the two distinct classes.','sure'),
(282,'19',r'\(D_{W_{\omega\text{ or }w}}\)',r'\(D_{W_\omega}\)','See XVI, edition p. 7, note 5, p. 44, and the return to Proposition 2.7 on scan 359. This identifies the referent.','likely'),
(282,'21','n’est équivalente','n’est pas équivalente','Edition p. 7 supplies pas. The negation concerns the subcategory on nonempty objects.','sure'),
(282,'23',r'ni à \(\Delta^1\)',r'Condition \(c^\prime\) excludes both \(e\) and \(\Delta^1\).','The edition p. 7 distinguishes the two conditions. Compare XV, 9.12.','sure'),
(283,'8–10',r'\(W\subseteq\mathrm{Fl}(C)\)',r'\(W\subseteq\mathrm{Fl}(M)\)','The C in the hypothesis has been changed to M. Edition p. 10, Lemma 2.14.','sure'),
(283,'24',r'\(X_{2n-2}\) at the second step.',r'Retain \(X_{2n-2}\).','The transcription has the necessary predecessor. The edition p. 10 repeats the previous index. The final handwritten mark is unclear.','sure'),
(284,'33','Cor. 2.12','Use (5) directly, or the empty target argument of Corollary 2.13.','Corollary 2.12 is still under proof at this place. The edition p. 11 repeats the reference.','sure'),
(291,'19','lemme 2.5 sur les foncteurs adjoints','Lemma 2.6','See scan 281 and edition pp. 6 and 9. The preceding lemma concerns products.','sure')]
assert not set((x['page_file'],x['line']) for x in read(B/'READING_FLAGS.tsv'))&set((f'157-4_scan{i}.tex',j) for i,j,*_ in flags)
save('READING_FLAGS_candidate','cote page_file line transcription_has likely_reading why how_sure',[('157-4',f'157-4_scan{i}.tex',*rr) for i,*rr in flags])
G='Alexander Grothendieck'
X='GrothendieckDerivateursXVI — Les Dérivateurs XVI, Montpellier and Paris, 18 March 2019'
J='GrothendieckDerivateursXII — Les Dérivateurs XII, manuscript'
notes=[
(L,'Two uses of the initial object',X,'Montpellier 157-4, pp. 8–12, 83, scans 278–282, 359. Edition pp. 4–7, note 5, p. 44.','The map after cobase change must be weak. The two membership signs and the subscript of the reference class are identified by the edition and return reference. The merger counterexample in Chapter 7 tests the converse in Proposition 2.7.'),
(L,'Two uses of the initial object',J,'Montpellier 157-3, p. 248, scan 298, lines 8–16. Compare XVI, Lemma 2.6, p. 11, scan 281.','The matching conditions are preservation by both adjoints. The additional comparison for families is addressed separately in Chapter 7.'),
(Q,'Following the two page sequences',X,'Montpellier 157-4, pp. 13–18, 13′–18′ and 19–26. Scans 283–302. Edition pp. 7–18, especially pp. 10–11, Lemma 2.14, and p. 18, note 19.','The induction and application corrections are in the previous DER XVI commentary, lines 126 and 128. The two sequences identify the point and cube arguments. The last marginal assertion is distinguished from Proposition 3.6.')]
save('PROVENANCE_candidate','statement role names sources locators new_and_whose read checked_by checked_at',[(f'Chapter 45, {title} [{k}]','uses',G,src,loc,body,'Compared at the named sites. See records/C2_XVI_SUMS/COMPARISON.md and SOURCE_RECEIPTS.tsv.',who,now) for k,title,src,loc,body in notes])
save('METHOD_CREDITS_candidate','label precedent locator method status',[(k,G+' — '+src,loc,body,'Source opened and matched at this scope.') for k,title,src,loc,body in notes])
receipt=[]
for key,path,url,scope in [
(X,'reading/XV41/157-4.pdf','https://grothendieck.umontpellier.fr/157-4.pdf','Selected photographs of scans 276, 278, 279, 282 and 283.'),
(X,'reading/XVI_OPEN/xvi.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/der-ch16.pdf','Edition pp. 4–18, 44, selected passages.'),
(J,'input/B/his_french/157-3/157-3_scan298.tex','','Manuscript p. 248, lines 8–16.'),
*[(X,f'input/B/his_french/157-4/157-4_scan{i}.tex','','Source locators in COMPARISON.md and candidate tables.') for i in [276,278,*range(279,293),293,294,295,296,297,298,299,300,301,302,359]]]:
 p=Path(path)
 receipt.append([key.split(' ')[0],url or path,p.suffix[1:].upper(),hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,len(fitz.open(p)) if p.suffix=='.pdf' else '',scope])
save('SOURCE_RECEIPTS','key source format sha256 byte_count pdf_pages pages_or_locus',receipt)
print(now,len(out),len(ee),len(flags),len(receipt))

