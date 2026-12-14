from pathlib import Path
import csv,re,hashlib,datetime,fitz
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=ai+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, right43'
src=Path('synthesis.tex').read_text()
a,b,c,d,e='prop:xv-synthesis prop:xv-constants ce:xv-constants thm:xv-shift ce:xv-shift'.split()
titles={}; names={}; stm={}
for j,(kind,title,k,s) in zip([1,2,3,5,6],re.findall(r'\\begin\{(proposition|theorem|counterexample)\}\[(.*?)\]\s*\\label\{(.*?)\}\s*(.*?)\\end\{\1\}',src,re.S)):
    names[k]=f'{kind.capitalize()} 44.{j} ({title}) [{k}]'
    titles[k]=title
    stm[k]=s.strip()
assert list(names)==[a,b,c,d,e]
def dump(name,header,rows):
    with open(name+'.tsv','w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split() if isinstance(header,str) else header)
        w.writerows(rows)
gro='GrothendieckDerivateursXVwk'
xix='GrothendieckDerivateursXIX'
xii='GrothendieckDerivateursXII'
vi='GrothVIHotC2'
book='Cisinski2006'
lc='Cisinski2009LocallyConstant'
m='Malt2005CatXV'
ma='Maltsiniotis2020'
gr='Groth2013'
z='ZhangWk27'
h='Hovey1999'
AG='Alexander Grothendieck'
DC='Denis-Charles Cisinski'
GM='Georges Maltsiniotis'
hum={gro:(AG,'Les Dérivateurs XV, Montpellier and Paris, 5 November 2010'),
xix:(AG,'Les Dérivateurs XIX, Montpellier 157-5'),
xii:(AG,'Les Dérivateurs XII, Montpellier and Paris, 7 December 2002'),
vi:(AG,'Les Dérivateurs VI, Montpellier 157-2'),
book:(DC,'Les préfaisceaux comme modèles des types d’homotopie, Astérisque 308 (2006)'),
lc:(DC,'Locally constant functors, Math. Proc. Cambridge Philos. Soc. 147 (2009)'),
m:(GM,'La théorie de l’homotopie de Grothendieck, Astérisque 301 (2005)'),
ma:(GM,'La théorie de l’homotopie de Grothendieck, provisional augmented edition (March 2020)'),
gr:('Moritz Groth','Derivators, pointed derivators and stable derivators, Algebr. Geom. Topol. 13 (2013)'),
z:('Chencheng Zhang','Gabriel–Zisman Localizations, Products, Coproducts, and Product Categories, arXiv 2609.18617v2'),
h:('Mark Hovey','Model Categories (1999)')}
info=[
(a,gro,'completes','Theorem 10.1, parts 1 and 2, Montpellier 157-4, pp. 134–135, 137, scans 260, 265, 267, edition pp. 74–75, notes 57–59. Axioms pp. 116–118, scans 242–244, edition pp. 63–64.',r'Grothendieck announces the result. The missing argument at this precise scope uses the relative recognition theorem and size comparison of this volume, then the model theorems. The forward sieve implication suffices.'),
(a,xix,'uses','Theorem 2.9, pp. 28–29, scans 640–641, (2.9.3) and (2.9.6)–(2.9.7).',r'The later right adjunction covers every functor for the stated very special triple. It resolves the reference in the margin.'),
(a,book,'uses','Theorem 5.2.15, p. 225.',r'The model on categories uses the relative accessible localizer obtained from the older hypotheses.'),
(a,gr,'uses','Definition 1.5, p. 322, Theorems 1.25 and 1.28, Lemma 1.29 and Proposition 1.30, pp. 333, 335–337.',r'The two diagram models, comparisons and shifts give both pointwise formulas. The presheaf convention reverses the indexing functor.'),
(a,h,'uses','Proposition 1.1.8, p. 5, Theorem 1.2.10, p. 13, Proposition 6.5.3 and Theorem 6.5.5, pp. 170–173.',r'Pointed objects, saturation, Hom representatives and the long exact sequences give the required unstable exactness.'),
(a,ma,'uses','Remark 2.4.13 and Corollary 2.4.14, pp. 144–145.',r'Filtered closure implies retract closure by splitting the idempotent. The corollary states the conclusion for a fundamental localizer.'),
(a,gr,'uses','Definitions 3.16, 3.18 and Proposition 3.17, pp. 351–353.',r'Pointed derivators have coherent suspension, loop, cone and fibre constructions. The pointed Hom exactness also uses the model calculation.'),
(a,m,'uses','Lemma 2.1.7, pp. 74–75.',r'For finite products the only marking condition needed here is that identities belong.'),
(a,z,'uses','Lemma 2.4, p. 4.',r'Zhang explicitly credits the finite localization statement to Maltsiniotis.'),
(b,gro,'completes','Theorem 10.1, part 3(a), pp. 135–136, scans 265–266, edition pp. 74–75.',r'The shifted comparison is proved using a relative fundamental localizer. The empty shift qualifies the converse.'),
(b,vi,'uses','Proposition 5, pp. 164–165, scans 219–220.',r'Grothendieck transposes maps between constants. The additional retract argument for the shift was given in the earlier commentary by '+ai+'.'),
(b,ma,'uses','Proposition 1.1.21, p. 25, Theorem 3.1.7, p. 155.',r'Opposition and the left adjunction in the relative construction give a natural map of coefficients in the shift.'),
(c,gro,'completes','Theorem 10.1, p. 135, scan 265, edition p. 74, note 60.',r'The marginal assertion with the absolute axiom alone fails. '+ai+r', SERIES_BOOK_VI_C2, right43, adds a functor indexing copies by nonzero first homology to the earlier sphere example. The constant circle detects the index by a strict roof.'),
(c,ma,'uses','Proposition 1.1.21, p. 25, Theorem 3.1.7, p. 155.',r'The two projections and the adjunction are used only after passing to ordinary nerve equivalences.'),
(d,gro,'completes','Theorem 10.1, part 3(b), p. 136, scan 266, edition p. 75 and note 61. Old numbering p. 117, scan 243 and revised numbering p. 124, scan 250, edition pp. 64 and 67.',r'The shifted local constancy check requested in the margin follows from the old comparison of strict fibres. With the original reverse implication only the total case survives.'),
(d,xii,'uses','Theorem 2 and corollary, pp. 20–22, edition pp. 17–18 and note 42. Part IV, p. 53 and corollary on p. 56, scans 104, 107, edition pp. 39, 41.',r'Grothendieck points toward the ordinary class under the fibre hypothesis and isolates the total case. The proof here uses the full fibre test.'),
(d,vi,'uses','Page 204, scan 258.',r'The unshifted equivalence is explicitly tied to the fibration condition in the earlier chapter.'),
(d,book,'uses','Theorem 6.1.18, p. 242.',r'Ordinary nerve equivalences belong to the class already at the weak level.'),
(d,lc,'uses','Theorem 1.3, p. 594, Corollaries 1.28 and 3.8, pp. 603 and 607.',r'Use the forward result with a model category of diagrams as coefficient, preserving all coherent data along the shift.'),
(d,gr,'uses','Theorem 1.28, p. 335.',r'The coefficient model is the projective diagram model for the ordinary Thomason structure.'),
(e,gro,'completes','Pages 124 and 136, scans 250 and 266, edition pp. 67, 75, notes 48 and 61.',r'The literal later reading by reflection of binary sums fails. The regular finite action is the counterexample from the earlier commentary, '+ai+'. Here the same covering checks failure of the old fibre premise and evaluation gives every nonempty shift.'),
(e,book,'uses','Corollary 9.4.3 and 9.4.4, p. 373.',r'Rational homology gives an accessible fundamental localizer. The finite bar homotopy supplies the weak arrow explicitly.')]
def source(id):return id+' — '+hum[id][1]
rd='Source and proof review in records/C2_XV44_SYN/COMPARISON.md and SOURCE_RECEIPTS.tsv. Finite checks in DECISIVE.md.'
dump('PROVENANCE_candidate','statement role names sources locators new_and_whose read checked_by checked_at',[(names[k],role,hum[id][0],source(id),loc,n,rd,who,now) for k,id,role,loc,n in info])
meth=[(k,hum[id][0]+' — '+source(id),loc,n,'Source read and matched at this scope.') for k,id,role,loc,n in info]
meth+=[
(a,ai+', earlier Tome B proofs','thm:wk27-relative, thm:xv-intrinsic-capture, cor:xvmono-model, thm:xv-local-test, ce:xiii-cofree.',r'Recognize relative localization before invoking the model theorem. The claim about auxiliary generators on XIX, p. 30, is separate.','Compared with each proof.'),
(a,ai+', SA32 agent b and DER XV-b','SA32-200842, 200845, 200848, 200853 and XVb-C089–099.',r'Spelling, interrupted foliation, variance, deferred proof and extension scope.','The later chapter confirms the right adjunction.'),
(b,ai+', DER XV-b','XVb-C100–103 and commentary on p. 136, lines 726–749.',r'Reflect the unshifted tests by a retract using an object of the shift.','Combined with the natural comparison for the forward implication.'),
(c,ai+', earlier Tome B proof','thm:wk27-tor and thm:wk27-adjoint.',r'Use the four invariants, the two sphere types and the degree computation.','The earlier product obstruction alone does not imply failure of fullness.'),
(c,ai+', SERIES_BOOK_VI_C2, right43','records/C2_XV44_SYN/H1_FIRST.md',r'Preserve the sphere arrow by labelling only the other components. The selected copy makes the projection from the twisted arrow category visible.','Sealed before comparison with the coordinator’s related construction.'),
(d,ai+', SA32 agent b and earlier Tome B proofs','SA32-200846, thm:wk27-perfect, lem:fib30-comma, thm:fib30-strong.',r'The old comparison applies to an ordinary fibration replacement. Test a point and its iterated loop fibres.','Compared with the previous argument via smooth proper maps.'),
(e,ai+', DER XV-b','XVb-C104–110 and commentary lines 685–725.',r'Nontrivial regular action and descent of the component set.','Averaging on homogeneous chains checks the projection.')]
dump('METHOD_CREDITS_candidate','label precedent locator method status',meth)
basis={a:r'The forward half and filtered closure give relative localization. Small generation supplies the model. Its two diagram structures compute the adjoints and its pointed models give the long sequences.',b:r'The comparison between the two left extensions of constant objects is product with the opposite functor. The choice of one object of the shift recovers the unshifted Hom comparison.',c:r'The degree-two sphere map passes the additional first homology test. The ordinary image of a particular map from a constant circle makes a degree-one homology isomorphism, which cannot be divisible by two.',d:r'The old test forces ordinary homotopy fibres to be aspherical for the class. The empty and loop fibres give the dichotomy. The diagram model in the shift supplies the locally constant equivalence.',e:r'The rational bar complex contracts by averaging. The regular group action survives on components, and evaluation at a shift object excludes every constant extension.'}
dump('SOURCE_TIERS_candidate','printed_label tier scope human_inputs_access basis search_record',[(k,'d',titles[k],' / '.join('a. '+source(id)+' '+loc for lab,id,role,loc,n in info if lab==k),basis[k],rd) for k in names])
flags=[
(260,'16',r'\(\operatorname{Hom}(I,\mathrm{Cat}]\)',r'\(\operatorname{Hom}(I^{\mathrm{op}},\mathrm{Cat})\) in the presheaf convention.','The 2010 edition p. 74 supplies the variance. The photograph does not give a secure separate opposite sign.','high for meaning, uncertain glyph'),
(260,'26, 34','standart','standard','Edition p. 74 uses the same word for each adjunction. The spelling has no mathematical effect.','high for sense'),
(260,'30','faux or Oups, XIX p. 29 or 28','Toujours, XIX p. 29.','Edition p. 74 note 58 and XIX pp. 28–29 (157-5, scans 640–641). The handwritten abbreviation is consistent with the editorial expansion. The right adjunction is at (2.9.6)–(2.9.7).','high for reference, probable expansion'),
(265,'35, 37',r'\(\mathrm{HOT}_W(I)\) and two copies of \(\mathrm{HOT}_W\)',r'Second derivator \(\mathrm{HOT}_{W,I}\).','The next sentence on scan 266 and the edition p. 74 identify the shift. This may be an omission in the manuscript itself.','high for intended shift'),
(266,'10',r'variant \(1\), \(\mathrm{Loc}(5\mathrm b)\)',r'variant \(\mathrm b\), old \(\mathrm{Loc}(5\mathrm b)\).','Edition p. 75, explicit fibration wording and the earlier list on scan 243. The later sum axiom is distinct.','high for sense'),
(266,'14–15',r'\(J\) and \(I^\prime\)',r'\(S\) and \(I\).','The base arrow and fixed shift force these indices. Edition p. 75 confirms both. No claim that a manuscript slip originated in the transcription.','certain for types'),
(267,'10, 18',r'VII and Corollary \(7.4^\prime\)',r'VI and Corollary \(7.4\).','The earlier reference on the same page and the actual numbering agree with the edition p. 75.','likely')]
dump('READING_FLAGS_candidate','cote page_file line transcription_has likely_reading why how_sure',[('157-4',f'157-4_scan{p}.tex',*rest) for p,*rest in flags])
with open('../../INVENTORY.tsv',newline='') as f:
    r=csv.DictReader(f,delimiter='\t');hdr=r.fieldnames
    old={x['row_id']:x for x in r if x['row_id'] in ('B-03476','B-03479','B-03480','B-03482')}
entries=[
(3476,a,'proved',stm[a]+'\n'+stm[b]+'\n'+stm[c],list(names)+['thm:xv-constant-labels','thm:wk27-adjoint'],'The main and reduced assumptions of Theorem 10.1 have distinct scopes. The statement on shifted local constancy is also indexed by B-03480. The two literal weakenings are refuted.', 'Alexander Grothendieck, XV Theorem 10.1. Denis-Charles Cisinski, Theorem 5.2.15. Moritz Groth, Proposition 1.30. Mark Hovey, Theorem 6.5.5. Georges Maltsiniotis, Theorem 3.1.7. Additional sphere counterexample by '+who+'.'),
(3479,a,'known, cited',r'The right adjunction of XIX, Theorem 2.9, (2.9.3), (2.9.6)–(2.9.7), covers arbitrary indexing functors for a very special Quillen triple. Under the hypotheses of XV, Theorem 10.1, the pointwise right extension exists for every \(u\).',[a,'cor:xiii-right','ce:xiii-cofree'],'The marginal reference on scan 260 reaches XIX p. 29 on scan 641. Its context starts on scan 640.','Alexander Grothendieck, XV p. 134, note 58 and XIX pp. 28–29. Moritz Groth, Theorems 1.25, 1.28 and Proposition 1.30.'),
(3480,d,'proved',stm[d]+'\n'+stm[e],[d,e,b,'thm:wk27-perfect','lem:fib30-comma'],'The shift retains the entire coefficient diagram. The fibration variant requested on the page proves the equivalence. The later number for coproducts alone does not.', 'Alexander Grothendieck, VI p. 204, XII pp. 20–22, 53, 56, XV p. 136. Denis-Charles Cisinski, Locally constant functors, Theorem 1.3 and Astérisque 308, Corollary 9.4.3. Finite group action from DER XV-b, '+ai+'.'),
(3482,a,'known, cited',r'Both occurrences of standard on XV, p. 134, refer to the pointwise formulas for \(u_!\) and \(u_*\).',[a],'The orthographic variant on scan 260 does not change either adjoint or its direction.', 'Alexander Grothendieck, XV p. 134, scan 260, edition p. 74.')]
out=[];events=[]
for n,k,status,s,parts,reason,credit in entries:
    x=old[f'B-0{n}']
    x.update(statement=s,place='Chapter 44, '+('sec:xv-shift' if n==3480 else 'sec:xv-synthesis')+', Montpellier 157-4, XV, pp. 134–137, scans 260, 265–267.',printed_label=k,status=status,checks='SA32 agent b, '+ai+', 27 November 2026, manuscript comparison. '+who+', '+now+', proof and source review. '+rd,credited_to=credit+' SA32 agent b, '+ai+'.',reason=reason,processing_state='Adjudicated at the printed scope.',printed_components='; '.join(parts))
    out.append([x[j] for j in hdr])
    events.append([k,now,who,'targeted proof and source check',reason,x['source_id']])
for k in names:
    events.append([k,now,who,'computation or formal certificate',basis[k]+' Finite tests and limitations in DECISIVE.md.','C2_XV44_SYN/controls.py'])
dump('INVENTORY_candidate',hdr,out)
dump('CHECK_EVENTS_candidate','statement_id date who type outcome original_statement_id',events)
base=Path('../../../../')
receipt=[]
for key,path,url,scope in [
(gro,'reading/XV41/157-4.pdf','https://grothendieck.umontpellier.fr/157-4.pdf','Scans 260, 265–267, XV, pp. 134–137.'),
(gro,'reading/XV41/Der-ChXV-05-11-10.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXV-05-11-10.pdf','Edition pp. 63–64, 67, 74–75.'),
(xix,'reading/XV44/157-5.pdf','https://grothendieck.umontpellier.fr/157-5.pdf','Scans 640–641, XIX, pp. 28–29.'),
(xii,'reading/XV44/XIIa.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIa-012.pdf','Edition pp. 17–18, 39, 41.'),
(gr,'reading/XV44/Groth.pdf','https://msp.org/agt/2013/13-1/agt-v13-n1-p10-s.pdf',''),
(lc,'reading/XV44/LC.pdf','https://www.math.univ-toulouse.fr/~dcisinsk/lcmodcat3.pdf',''),
(z,'reading/XV44/Z.pdf','https://arxiv.org/pdf/2609.18617v2',''),
(book,'input/B/library/Cisinski2006/Cisinski2006.txt','',''),
(m,'input/B/library/Malt2005Book/Malt2005Book.txt','',''),
(ma,'input/B/library/Maltsiniotis2020/Maltsiniotis2020.txt','',''),
(h,'input/B/library/Hovey1999/Hovey1999.txt','','')]+[(vi,f'input/B/his_french/157-2/157-2_scan{i}.tex','',f'Scan {i}, VI.') for i in (219,220,258)]:
    p=base/path;receipt.append([key,url or path,p.suffix[1:].upper(),hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,len(fitz.open(p)) if p.suffix=='.pdf' else '',scope or ' '.join(loc for lab,id,role,loc,n in info if id==key)])
dump('SOURCE_RECEIPTS','key source format sha256 byte_count pdf_pages pages_or_locus',receipt)
