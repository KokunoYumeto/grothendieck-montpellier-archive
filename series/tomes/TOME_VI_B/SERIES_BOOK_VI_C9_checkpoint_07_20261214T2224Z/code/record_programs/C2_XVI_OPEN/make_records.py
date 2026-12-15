from pathlib import Path
import csv,re,hashlib,datetime,fitz
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=ai+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, right43'
src=Path('opening.tex').read_text()
a,b,c,d='sec:xvi-open par:xvi-descent par:xvi-direction par:xvi-leaves'.split()
titles={a:'What would descent add?',b:'The two lists on the cover',c:'Two directions of localization',d:'The two intervening leaves'}
names={k:'Chapter 45, '+t+' ['+k+']' for k,t in titles.items()}
assert list(names)==re.findall(r'\\label\{(.*?)\}',src)
def dump(name,header,rows):
    with open(name+'.tsv','w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split() if isinstance(header,str) else header)
        w.writerows(rows)
xvi='GrothendieckDerivateursXVI'
xv='GrothendieckDerivateursXVwk'
xii='GrothendieckDerivateursXII'
book='Cisinski2006'
ma='Maltsiniotis2020'
rs='GrothPromenadeXVI'
fac='SerreFAC37'
gaga='SerreGAGAXVI'
AG='Alexander Grothendieck'
DC='Denis-Charles Cisinski'
GM='Georges Maltsiniotis'
JP='Jean-Pierre Serre'
hum={xvi:(AG,'Les Dérivateurs XVI, Montpellier and Paris, 18 March 2019'),
xv:(AG,'Les Dérivateurs XV, Montpellier and Paris, 5 November 2010'),
xii:(AG,'Les Dérivateurs XII, Montpellier and Paris, 7 December 2002'),
book:(DC,'Les préfaisceaux comme modèles des types d’homotopie, Astérisque 308 (2006)'),
ma:(GM,'La théorie de l’homotopie de Grothendieck, provisional augmented edition (March 2020)'),
rs:(AG,'Récoltes et Semailles, chapter 2, French electronic edition with marginal pagination'),
fac:(JP,'Faisceaux algébriques cohérents, Ann. of Math. 61 (1955)'),
gaga:(JP,'Géométrie algébrique et géométrie analytique, Ann. Inst. Fourier 6 (1956)')}
info=[
(a,xv,'uses','Montpellier 157-4, pp. 116–118, 124, 132–137 with insertions after p. 133. Scans 242–244, 250, 258–267. Edition pp. 63–64, 67 and 71–75.',r'The component argument and Theorem 10.1 precede the reordering. The opening leaves revise the list that starts on scan 242.'),
(a,xvi,'uses','Montpellier 157-4, cover and p. 1, scans 268–269. Sections 2–5, pp. 8–12, 16′–17′ (scans 290 and 293), 27, 36–40, 71–75. Edition pp. 1, 5–7, 12–13, 18, 22–24 and 40–41.',r'The columns align by subject. The countable sequence requirement and accessibility have separate numbers.'),
(b,xvi,'question','Montpellier 157-4, scan 268, and pp. 85–86, scans 361–362, immediately following Corollary 6.3. Edition p. 45.',r'The missing predicate is left unspecified. The intended uniqueness already follows from the other two tests, subject only to existence if one adds a third test.'),
(b,xii,'uses','Montpellier 157-3, Theorem 1, corollary and variants, pp. 12–14, scans 063–065. Theorem 2 and corollary, pp. 20–22, scans 071–073. Edition pp. 10–11, 17–18 and note 42.',r'The first theorem gives the upper bound, and the second treats failure of connectivity. The proof invokes a stronger variant. Here the earlier strict fibre theorem in the volume suffices.'),
(b,xvi,'uses','Theorem 4.4.13, pp. 58–60, Lemma 5.5(b), p. 80, and Theorem 6.1, Lemma 6.2, Corollary 6.3, pp. 83–85. Scans 334–336, 356 and 359–361. Edition pp. 33–34, 43–45, also §4.3, p. 22 and note 5, p. 7.',r'The subscript in the lower list is fixed by the lower theorem and its definition. Pullback to points gives the fibre test. The strongest seventh axiom entails this test.'),
(b,book,'uses','Definition 6.1.12, p. 240, and Theorem 6.1.18, p. 242.',r'The ordinary minimum applies to the weak axiom too. This turns the known upper bound into uniqueness.'),
(c,xvi,'uses','Definition 1.1 and the relative variant, pp. 2–3, scans 270–271. Edition pp. 1–2, note 1.',r'The author prefers the relative test. His definitions keep the printed order. The editors add conservativity. The two limit signs are read using the automorphism of categories.'),
(c,xvi,'uses','Proposition 1.3, pp. 3–8, scans 271, 273 and 275–278. In particular the revised comparison on pp. 4 and 7. Edition pp. 2–4.',r'The inserted comparison replaces the provisional step. Its fibres yield the coslice direction.'),
(c,ma,'uses','Proposition 1.1.21, p. 25.',r'Opposition invariance applies to the opposite class after the coslice and initial object tests have been proved.'),
(d,rs,'uses','Chapter 2, §§2.10–2.11, pp. 50–51, notes 35–38, older P 30–31. Pages 45–46, note 27, older P 23. Montpellier 157-4, scans 274 and 272.',r'Two cancelled leaves are identified by note continuation, section boundary and marginal pagination. The note number can now be resolved. This identification is by '+who+'.'),
(d,fac,'uses','Title and opening on p. 197.',r'The first abbreviation identifies the article on coherent sheaves.'),
(d,gaga,'uses','Title and introduction on p. 1.',r'The second abbreviation identifies the article comparing algebraic and analytic geometry.')]
def source(id):return id+' — '+hum[id][1]
rd='Source comparison in records/C2_XVI_OPEN/COMPARISON.md and SOURCE_RECEIPTS.tsv. Checks in DECISIVE.md.'
dump('PROVENANCE_candidate','statement role names sources locators new_and_whose read checked_by checked_at',[(names[k],role,hum[id][0],source(id),loc,n,rd,who,now) for k,id,role,loc,n in info])
meth=[(k,hum[id][0]+' — '+source(id),loc,n,'Source opened and matched at this scope.') for k,id,role,loc,n in info]
meth+=[
(a,ai+', SA32 agent b and K157-4-17','SA32-200840 and 200851, K157-4-17, scans 258–271.','Follow the interrupted pagination. Compare the two lists by their subject.','The heading already occurs on scan 242.'),
(b,ai+', SA32 agent b and DER XVI','SA32-200843, XVI-C031–035 and commentary on pp. 83–86, especially lines 689–699.',r'The earlier commentary obtains uniqueness by Cisinski after the upper bound.','The sealed contextual reading agrees. The cover does not provide a separate definition of descent.'),
(b,ai+', earlier Tome B arguments','prop:wk27-minimum, thm:wk27-perfect, cor:xvi-absolute-eight, prop:paths-map-factor, prop:biloc33-contraction, prop:biloc33-brown, thm:biloc33-eight and prop:pog41-minimum.',r'Pull back to a point. The dichotomy and the failure of connectivity for the total class leave exactly one candidate.','Both readings of the reference class give the same answer.'),
(c,ai+', SA32 agent b and DER XVI','SA32-200847, 200855, 200868, XVI-A010–015 and A018–031, commentary lines 11–33.',r'Distinguish the absolute and relative axioms. Use the live comparison in the split replacement.','The constant Hom explanation uses prop:dl36-shifts and the pointwise Kan formula. The opposition step is prop:wk27-split.'),
(d,ai+', SA32 agent b','SA32-200849, 200852, 200867, 200870, K157-4-17 and K157-4-18.',r'Separate both cancellations and classify the variants as orthographic.','The earlier index leaves page 23 unresolved.'),
(d,who,'C2_XVI_OPEN/FIRST.md, SOURCE_RECEIPTS.tsv','Follow the historical notes from P 30 to P 31, then the call before the next marker after P 23.','The two identifications are independently supported by the historical text and page divisions.')]
dump('METHOD_CREDITS_candidate','label precedent locator method status',meth)
basis={a:'Manuscript and edition paginate the interrupted text differently. The two numbers for component preservation belong to different lists.',b:'The minimum theorem gives the reverse inclusion and the empty category witnesses failure of component preservation for all arrows. A further predicate can only decide existence.',c:'The covariant involution preserves both universal properties. Objectwise evaluation detects the constant comparison. The coslice test applies before opposition.',d:'Matching the footnote continuation, two page markers and the next section identifies the cancelled leaves. The earlier reference uses a third marker.'}
dump('SOURCE_TIERS_candidate','printed_label tier scope human_inputs_access basis search_record',[(k,('a' if k==a else 'd'),titles[k],' / '.join('a. '+source(id)+' '+loc for lab,id,role,loc,n in info if lab==k),basis[k],rd) for k in names])
flags=[
(268,'12–14',r'\(\mathrm D_W\) followed later by a cancelled addend.',r'Retain the upper subscript as provisional. Do not supply the erased hypothesis.','The later statements make sense with either reference localizer. They do not identify the erased addend.','possible'),
(268,'16',r'\(\mathrm D_{W_W}\)',r'\(\mathrm D_{W_\omega}\)','Item 6 matches XVI, Theorem 6.1 at p. 83 and Lemma 5.5(b), p. 80. Edition pp. 43–44.','likely'),
(270,'25',r'Two right-facing signs under \(\lim\).',r'One colimit and one limit.','XVI, edition p. 2 and the automorphism on the category of categories. The photograph alone does not settle the second arrowhead.','sure'),
(277,'16',r'\(W\)-coaspherical fibres.',r'\(W\)-aspherical fibres of a coaspherical functor.','Here each comma category is tested by its map to a point. The edition p. 4 keeps the manuscript term. This is a distinction of types.','sure'),
(359,'19',r'\(\mathrm{Asph}_{W_\infty}\) or \(\mathrm{Asph}_{W^\prime}\).',r'\(\mathrm{Asph}_{W^\prime}\).','Lemma 6.2 compares arbitrary localizers. Edition pp. 44–45 and the proof on scan 360.','sure'),
(362,'5',r'\(\mathrm D_{W_{\omega\text{ or }W\text{ or }w}}\)',r'\(\mathrm D_{W_\omega}\)','Edition p. 45 directly after Corollary 6.3 and the corresponding formula on scan 361, line 14.','likely')]
dump('READING_FLAGS_candidate','cote page_file line transcription_has likely_reading why how_sure',[('157-4',f'157-4_scan{p}.tex',*rest) for p,*rest in flags])
base=Path('../../../../')
with open('../../INVENTORY.tsv',newline='') as f:
    r=csv.DictReader(f,delimiter='\t');hdr=r.fieldnames
    old={x['row_id']:x for x in r}
K='known, cited'
P='proved'
N='not printed, nonmathematical record'
np='not printed'
entries=[
(3474,a,K,'XV closes its component argument on the inserted leaves, then states Theorem 10.1. The next cover introduces the revised axioms of XVI.',[a,'prop:wk27-chain','prop:xv-synthesis'],'XV, pp. 132–137 with inserted leaves, scans 258–267. XVI, cover and p. 1, scans 268–269.','Follow the inserted leaves before returning to the text on scans 260 and 265.','Grothendieck, XV, edition pp. 71–75, and XVI, cover and edition p. 1.'),
(3477,b,P,r'For weak localizers the conjunction of \((5)\) and \(\mathrm D_{W_\omega}\), or of \((5)\) and the full \((7)\), determines \(W_\infty\) uniquely. Adjoining a predicate \(P\) leaves this one solution if \(P(W_\infty)\), and none otherwise. The proposed \((10)\) has no definition in the cited passages.',[b,'prop:wk27-minimum','thm:wk27-perfect','cor:xvi-absolute-eight','thm:biloc33-eight','prop:pog41-minimum'],'XVI, cover, scan 268, and pp. 80, 83–86, scans 356, 359–362.','The index was right about the missing formulation. The later specified pair already determines the only possible solution. No predicate is inferred from the cancellation.','Grothendieck, XII, Theorems 1–2, and XVI, Lemma 5.5(b), Theorem 6.1 and Corollary 6.3. Cisinski, Theorem 6.1.18. DER XVI-C031–035, especially C034, '+ai+'.'),
(3481,c,K,r'The marginal preference for relative localization proposes a change of numbering. Definition 1.1 still takes \((3)\) to be absolute. The relative comparison \((3\,\mathrm{bis})\) holds for the constant Hom test of a derivator by pointwise Kan extension and conservativity.',[c,'ce:wk27-circle','prop:dl36-shifts'],'XVI, pp. 2–3, scans 270–271.','Keep the displayed labels. The editorial addition of conservativity is used in the constant test.','Grothendieck, XVI, Definition 1.1 and edition pp. 1–2, note 1, edited by Künzer, Malgoire and Maltsiniotis.'),
(3483,np,N,'Two editorial normalizations on the cancelled P 31 concern deçà and the plural quelques mots.',[np],'Cancelled P 31, scan 272, main paragraph before §11 and first paragraph there.','The manuscript spelling belongs to the separate historical document. The spelling choices are recorded in the controls only.','Grothendieck, Récoltes et Semailles, §§2.10–2.11, pp. 50–51.'),
(3485,a,K,r'The list starts at XV, p. 116, scan 242, and continues on scans 243–244. The reference to XII separates the upper bound with the fibration and component tests from the treatment of failure of component preservation. The weaker fibre variant is \((4\mathrm b^{\prime\prime})\) with the corrected subscript.',[a,b,'prop:pog41-minimum'],'XV, pp. 116–118, 124. XVI, cover, p. 1, p. 12 and p. 83. See also 157-3, XII, pp. 12–14, 20–22, scans 063–065 and 071–073.','The index starts one scan late. The XII numbers are scan numbers. The second proof there explicitly notes use of a stronger property.','Grothendieck, XV, edition pp. 63–64, 67, XII edition pp. 10–11, 17–18, note 42, XVI edition pp. 1, 7, 44.'),
(3486,d,K,'The cancelled P 31 identifies Zariski, Weil, Leray and Serre, and refers to Serre’s FAC and GAGA. The call to note 27 immediately precedes P 24, resolving the reference in note 38.',[d],'Cancelled P 31, scan 272, archive page 271.','The two paper titles and the older marginal pagination settle the bibliographic references. This supplies no hypothesis on localizers.','Grothendieck, Récoltes et Semailles, pp. 45–46, 50–51, notes 27, 37–38. Serre, FAC, p. 197, GAGA, p. 1. Identification checked by '+who+'.'),
(3489,c,P,r'The covariant automorphism \((-)^{\mathrm{op}}\) of \(\mathrm{Cat}\) preserves limits and colimits separately.',[c],'XVI, p. 2, scan 270, line 25.','The two right-facing signs in the record are resolved by the Hom adjunction of the automorphism with itself and the two signs in the edition.','Grothendieck, XVI, edition p. 2.'),
(3501,d,K,r'The cancelled P 30 treats Weil’s conjectures and the programme of topoi, étale and \(\ell\)-adic cohomology, motives and crystals. Its third note continues on P 31.',[d],'Cancelled P 30, scan 274, archive page 273.','Reading the notes in their original order establishes the link between the reused leaves.','Grothendieck, Récoltes et Semailles, §2.10, p. 50, notes 35–37.'),
(3502,c,K,r'The provisional appeal to opposition in the converse of Proposition 1.3 was cancelled. The replacement uses \((3^{\prime}\mathrm b)\) and the fibres \(s\backslash X\). Opposition is applied to the dual class after its axioms have been obtained.',[c,'prop:wk27-split'],'XVI, pp. 4, 6–8, scans 273, 276–278.','The inserted reference to the comparison is outside the deletion. No extra hypothesis of opposition invariance is needed.','Grothendieck, XVI, Proposition 1.3, edition pp. 2–4. Maltsiniotis, Proposition 1.1.21.'),
(3504,np,N,'Editorial spellings on cancelled P 30 are soi-disant, où and gîter. The circumflex follows the comparison text.',[np],'Cancelled P 30, scan 274, second paragraph.','Spelling choices are kept out of the mathematical text. No correction to an axiom follows.','Grothendieck, Récoltes et Semailles, §2.10, p. 50.')]
out=[];events=[]
for n,k,status,s,parts,loc,reason,credit in entries:
    x=old[f'B-0{n}']
    sa=x['source_id'].split('-')[-1]
    x.update(statement=s,place=('Chapter 45, '+k+', ' if k!=np else '')+'Montpellier 157-4, '+loc,printed_label=k,status=status,checks=who+', '+now+'. Targeted proof and source check. '+rd,credited_to=credit+' Previous record SA32-'+sa+', SA32 agent b, '+ai+', 27 November 2026.',reason=reason,processing_state='Checked at the indicated scope.',printed_components='; '.join(parts))
    out.append([x[j] for j in hdr])
    events.append([k if k!=np else x['row_id'],now,who,'targeted proof check',reason,x['source_id']])
dump('INVENTORY_candidate',hdr,out)
dump('CHECK_EVENTS_candidate','statement_id date who type outcome original_statement_id',events)
receipt=[]
for key,path,url,scope in [
(xvi,'reading/XV41/157-4.pdf','https://grothendieck.umontpellier.fr/157-4.pdf','Photographs, especially scans 268, 270, 272, 274, 277. Cancelled historical leaves P 31 on scan 272 and P 30 on scan 274.'),
(xvi,'reading/XVI_OPEN/xvi.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/der-ch16.pdf',''),
(xv,'reading/XV41/Der-ChXV-05-11-10.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXV-05-11-10.pdf',''),
(xii,'reading/XV44/XIIa.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIa-012.pdf',''),
(book,'input/B/library/Cisinski2006/Cisinski2006.txt','',''),
(ma,'input/B/library/Maltsiniotis2020/Maltsiniotis2020.txt','',''),
(rs,'reading/XVI_OPEN/RS.pdf','https://www.ral-m.com/revue/IMG/pdf/grothendieck.pdf',''),
(fac,'input/B/latex_sources/serre-fac/french-diplomatic/fac_body.tex','',''),
(gaga,'input/B/latex_sources/serre-gaga/french-diplomatic/gaga_body.tex','','')]:
    p=base/path
    receipt.append([key,url or path,p.suffix[1:].upper(),hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,len(fitz.open(p)) if p.suffix=='.pdf' else '',scope or ' '.join(loc for lab,id,role,loc,n in info if id==key)])
dump('SOURCE_RECEIPTS','key source format sha256 byte_count pdf_pages pages_or_locus',receipt)
