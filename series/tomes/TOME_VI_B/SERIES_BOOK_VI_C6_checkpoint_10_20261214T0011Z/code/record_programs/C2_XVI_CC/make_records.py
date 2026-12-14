from pathlib import Path
import csv,re,hashlib,datetime,fitz
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=ai+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, coherent37'
A,B,C,D='sec:xvi-cubes par:xvi-five par:xvi-brown par:xvi-later'.split()
titles={A:'Two adjunctions and two comparison cubes',B:'The number in the heading',C:'What the Brown lemma supplies',D:'The hypothesis on the later page'}
assert list(titles)==re.findall(r'\\label\{(.*?)\}',Path('interlines.tex').read_text())
def dump(name,header,rows):
 with open(name+'.tsv','w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(header.split() if isinstance(header,str) else header)
  w.writerows(rows)
xvi='GrothendieckDerivateursXVI'
xii='GrothendieckDerivateursXII'
xiic='GrothendieckDerivateursXIIc33'
br='BrownBiloc33'
rad='RadulescuWk27'
AG='Alexander Grothendieck'
human={xvi:(AG,'Les Dérivateurs XVI, Montpellier and Paris, 18 March 2019'),
xii:(AG,'Les Dérivateurs XII, Montpellier and Paris, 7 December 2002'),
xiic:(AG,'Les Dérivateurs XII, section VI, Montpellier and Paris, 30 March 2003'),
br:('Kenneth S. Brown','Abstract homotopy theory and generalized sheaf cohomology, Trans. Amer. Math. Soc. 186 (1973), pp. 419–458'),
rad:('Andrei Rădulescu-Banu','Cofibrations in Homotopy Theory, arXiv math/0610009v4, 8 February 2009')}
def src(key): return key+' — '+human[key][1]
info=[
(A,xvi,'uses','157-4, scans 288 and 291, manuscript pp. 16–17, Commentary 2.10 and Corollary 2.11. Edition pp. 8–9, (2.8.2)–(2.8.4).','The first map uses copowers and the points functor in a general category. In the localization it is inverse to the counit of the other adjunction.'),
(B,xvi,'uses','157-4, scans 289–290 and 293–295. Edition pp. 11–14, §3 heading through Proposition 3.1, notes 9, 13 and 14.','The interline names the Five Lemma. The second column of the first tuple and third column of the second tuple determine the corrected references.'),
(B,xii,'uses','157-3, scans 127–129. Manuscript pp. 76–78, edition pp. 55–57, heading of W(7) and Proposition 6.','The earlier cube is the second substitution. The implication starts from the cube.'),
(B,xiic,'corrects','157-3, scans 315–316, manuscript pp. 265–266, edition pp. 172–173, §8.','The recollection reverses the direction of Proposition 6. The reference is secured by the actual comparison.'),
(C,xvi,'uses','157-4, scans 296–302 and 314, manuscript pp. 20–26 and 38, edition pp. 14–18, 23, especially Lemma 3.2.1 and notes 15–17.','Use the subject of the paper and the initials on later pages. The presheaf assertion is about the inverse image of W by categories of elements and concerns cobase change.'),
(C,xiic,'uses','157-3, scans 308–315, manuscript pp. 258–265, edition pp. 167–172, Propositions 19–20.','The last page of the cited range introduces the comparison for a cocartesian square. The next section returns to cubes.'),
(C,br,'uses','Title and author p. 419. Part I, §1, factorization lemma p. 421, and §4, Lemmas 1–2, pp. 428–429.','The dual of Lemma 2 is the excision assertion. The factorization lemma has a separate role in its proof.'),
(C,rad,'uses','Lemmas 1.4.2(1) and 1.4.3(1), printed pp. 10–11.','All objects are cofibrant here. Stability of cofibrations under cobase change yields the intrinsic version.'),
(D,xvi,'uses','157-4, scans 290, 298, 301–302, 342–344, manuscript pp. 16′, 22, 25–26, 66–68, edition pp. 12–13, 15, 17–18, 37–38. Propositions 3.3, 3.6, summary 3.5, item 4.4.15 and notes 18, 19, 35.','The first reference concerns the paired rules. The later argument invokes the relative axiom explicitly and cannot decide the bare factorization question.')]
rd='See records/C2_XVI_CC/COMPARISON.md, SOURCE_RECEIPTS.tsv, FIRST.md, controls.py and controls.out.'
dump('PROVENANCE_candidate','statement role names sources locators new_and_whose read checked_by checked_at',[('Chapter 45, '+titles[k]+' ['+k+']',role,human[key][0],src(key),loc,point,rd,who,now) for k,key,role,loc,point in info])
meth=[(k,human[key][0]+' — '+src(key),loc,point,'Primary text and locus compared here.') for k,key,role,loc,point in info]
meth+=[
(A,ai+', K157-4-19, SA32 agent b and DER XVI','S1, M3. SA32-200887. XVI-A061–070, blocks lines 103–125. See prop:wk27-discrete.','Follow the two units and counits and classify maps from the discrete category by pointwise zigzags.','Both arrow directions stand. Only the localized application has both adjunctions.'),
(B,ai+', K157-4-19, SA32 agent b and DER XVI','S2, S3, M1, M2. SA32-200888–889 and 200893. XVI-A093–095. See prop:corrected-axiom-dependencies and par:sa42-trunc.','Test the clauses by the two explicit tuples. Compare the cancelled name on scan 295 and XII, p. 76.','The tuple check agrees. The earlier heading reading fails against the photograph and both additional occurrences.'),
(C,ai+', K157-4-19, SA32 agent b and DER XVI','S4, S5. SA32-200890–891 and 200893. XVI-A099–110 and A115–119. Blocks lines 181–219 and 389–392.','Compare the dual properness lemma with the cofibrant excision criterion. Apply the nerve formula of prop:pog41-presheaf and lem:wk27-span.','The Brown identification and the contextual subscript were already proposed. Forward gluing suffices for the presheaf assertion.'),
(D,ai+', K157-4-19, SA32 agent b and DER XVI','M2. SA32-200892 and 200894. XVI-A110 and A120–126. See prop:wk27-brown, thm:wk27-relative and rem:wk27-scope.','Distinguish a paired equivalence from its single forward implication and compare the actual hypotheses on p. 67.','The extra relative premise matters. The current transcription and the edition already identify 4.4.15.')]
dump('METHOD_CREDITS_candidate','label precedent locator method status',meth)
basis={A:'Identify a component of a discrete category by its unique vertex. The unit and the counit are inverse.',B:'The numeral belongs to a name found also in XII. The two cube substitutions determine the clause and index corrections.',C:'Identification of the author and a comparison of the exact statements about gluing. Presheaf calculation uses earlier results in the volume.',D:'The argument for extending diagrams assumes relative Theorem A. Existence of enough intrinsic cofibrations alone remains a separate question.'}
dump('SOURCE_TIERS_candidate','printed_label tier scope human_inputs_access basis search_record',[(k,'d' if k in (B,C) else 'a',titles[k],' / '.join('a. '+src(key)+' '+loc for lab,key,role,loc,point in info if lab==k),basis[k],rd) for k in titles])
dump('READING_FLAGS_candidate','cote page_file line transcription_has likely_reading why how_sure',[
('157-4','157-4_scan296.tex','5, 7','K.T. Brown','Kenneth S. Brown','Retain the visible T in the diplomatic text. Identify the author by scans 302 and 314, the 2019 edition pp. 14, 18 and 23, and Brown, pp. 419 and 428–429.','sure'),
('157-4','157-4_scan300.tex','5',r'\(u\in W\)',r'\(u\in W_A\)','Expansion of contextual shorthand. The map is in presheaves on A, and the displayed inclusion immediately below gives the full subscript.','sure')])
with open('../../INVENTORY.tsv',newline='') as f:
 r=csv.DictReader(f,delimiter='\t')
 h=r.fieldnames
 old={x['row_id']:x for x in r}
K='known, cited'
rows=[
(3521,A,'proved',r'The map \(I\to\Gamma dI\) is the unit for copowers of the point. In the localization under connectivity it is inverse to the counit \(\pi_0 dI\to I\) of the other adjunction.',[A,'prop:wk27-discrete'],'XVI, manuscript pp. 16–17, scans 288 and 291.','Specialize to the discrete category and identify each point with its singleton component.','Grothendieck, XVI, Commentary 2.10 and Corollary 2.11, edition pp. 8–9. DER XVI-A061–070.'),
(3522,B,'false as stated','The inserted words on scan 290 name the Five Lemma. The numeral is part of that name. The cofibration axiom has number 6.',[B,'prop:corrected-axiom-dependencies'],'XVI, manuscript pp. 16′ and 19, scans 290 and 295.','The older suggestion of a Loc 5 variant is contradicted by the photograph, the current transcript, the edition and the earlier name of the cube.','Grothendieck, XII, manuscript p. 76, edition p. 56, and XVI, edition p. 12. The earlier K157-4-19, S2, is a low-confidence reading.'),
(3524,C,K,'The Brown of Lemma 3.2.1 is Kenneth S. Brown. The needed historical comparison is the dual of Part I, §4, Lemma 2 of his 1973 paper.',[C,'prop:wk27-brown','par:sa42-trunc'],'XVI, manuscript pp. 20, 26 and 38, scans 296, 302 and 314.','The later initials and description of the article agree with its byline and lemma. The path-object factorization lemma is a prior step.','Grothendieck, XVI, edition pp. 14–15, 18 and 23. Kenneth S. Brown, Trans. Amer. Math. Soc. 186 (1973), pp. 419, 421 and 428–429. Rădulescu-Banu, Lemmas 1.4.2–3. DER XVI, blocks lines 181–219 and 389–392.'),
(3526,D,K,r'The marginal reference to Proposition 3.3 leads to XVI, p. 22, and the summary 3.5 is on p. 25. The separate sketch 4.4.15 uses \((3\mathrm{bis})\).',[D,'lem:wk27-span','prop:wk27-brown','thm:wk27-relative','rem:wk27-scope'],'XVI, scans 290, 298, 301–302, 342–344.','The two pairs of implications are explicit in 3.3 and 3.5. The later reference about factorization concerns a different implication.','Grothendieck, XVI, edition pp. 12–13, 15, 17–18, 37–38, including notes 18, 19, 35. DER XVI-A110 and A120–126.')]
out=[]
events=[]
for n,k,status,s,parts,loc,reason,credit in rows:
 x=old[f'B-{n:05}']
 sa=x['source_id'].split('-')[-1]
 x.update(statement=s,place='Chapter 45, '+k+', Montpellier 157-4, '+loc,printed_label=k,status=status,checks=who+', '+now+'. Targeted proof and source check. '+rd,credited_to=credit+' Previous record SA32-'+sa+', SA32 agent b, '+ai+', 27 November 2026.',reason=reason,processing_state='Checked at the indicated scope.',printed_components='; '.join(parts))
 out.append([x[j] for j in h])
 events.append([k,now,who,'targeted proof check',reason,x['source_id']])
dump('INVENTORY_candidate',h,out)
dump('CHECK_EVENTS_candidate','statement_id date who type outcome original_statement_id',events)
base=Path('../../../../')
receipts=[]
im='https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/'
for key,path,url,scope in [
(xvi,'reading/XV41/157-4.pdf','https://grothendieck.umontpellier.fr/157-4.pdf','Photographs 288–291, 293–302, 314, 342–344.'),
(xvi,'reading/XVI_OPEN/xvi.pdf',im+'der-ch16.pdf','Edition pp. 8–9, 11–18, 23 and 37–38. Compare notes 9–19 and 35.'),
(xii,'reading/CB37/XVI/157-3.pdf','https://grothendieck.umontpellier.fr/157-3.pdf','Photographs 127–129 and 308–316, manuscript pp. 76–78, 258–266.'),
(xii,'reading/XV44/XII.pdf',im+'Der-ChXIIb-012.pdf','Edition pp. 55–57, W(7 bis), W(7), Proposition 6.'),
(xiic,'reading/CB37/XVI/XIIc.pdf',im+'Der-ChXIIc-30-03-03.pdf','Printed pp. 167–173, Propositions 19–20, §8.'),
(br,'reading/CB37/XVI/Brown.pdf','https://pi.math.cornell.edu/~kbrown/scan/1973.0186.pdf','Photographs of pp. 419, 421 and 428–429. Factorization lemma, Part I, §4, Lemmas 1–2.'),
(rad,'reading/CB37/XVI/Rad.pdf','https://arxiv.org/pdf/math/0610009v4','Printed pp. 10–11, Lemmas 1.4.2(1) and 1.4.3(1).')]:
 p=base/path
 receipts.append([key,url,'PDF',hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,len(fitz.open(p)),scope])
dump('SOURCE_RECEIPTS','key source format sha256 byte_count pdf_pages pages_or_locus',receipts)
