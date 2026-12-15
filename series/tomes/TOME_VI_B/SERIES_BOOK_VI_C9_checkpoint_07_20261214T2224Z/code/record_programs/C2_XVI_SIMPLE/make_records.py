import csv,datetime,re,hashlib,fitz
from pathlib import Path
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=ai+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, right43'
a,b,c,d,e,f='par:xvi-two-minima ce:xvi-graphs thm:xvi-simple-localization par:xvi-lenses par:xvi-torsion par:xvi-loop-objects'.split()
titles=dict(zip([a,b,c,d,e,f],['The two minima','Subdivision on both sides','Inverting the elementary inclusions','A distinction on objects','The invariant of an arrow','The withdrawn obstruction to multiplication']))
names={k:(('Counterexample' if k==b else 'Theorem')+' ('+t+')' if k in (b,c) else t)+' ['+k+']' for k,t in titles.items()}
def dump(name,header,rows):
 with open(name+'.tsv','w',newline='') as g:
  w=csv.writer(g,delimiter='\t',lineterminator='\n')
  w.writerow(header.split() if isinstance(header,str) else header)
  w.writerows(rows)
base=Path('../../../../')
xvi='GrothendieckDerivateursXVI'
vii='GrothendieckPaths'
cis='Cisinski2006'
bm='BMOrders37'
sw='SchwedeSimple46'
ha='Hatcher2002'
dk='DavisKirkSimple46'
lu='LurieTorsionII37'
gj='GoerssJardine22'
st='StevensonLoop46'
ag='Alexander Grothendieck'
hum={
xvi:(ag,'Les Dérivateurs XVI, Montpellier and Paris, 18 March 2019'),
vii:(ag,'Les Dérivateurs VII, Montpellier and Paris, 22 December 2001'),
cis:('Denis-Charles Cisinski','Les préfaisceaux comme modèles des types d’homotopie, Astérisque 308 (2006)'),
bm:('Jonathan A. Barmak and Elías G. Minian','Simple homotopy types and finite spaces, revised author manuscript'),
sw:('Stefan Schwede','The p-order of topological triangulated categories, Journal of Topology 6 (2013)'),
ha:('Allen Hatcher','Algebraic Topology (2002)'),
dk:('James F. Davis and Paul Kirk','Lecture Notes in Algebraic Topology, online manuscript'),
lu:('Jacob Lurie','Whitehead Torsion, Part II, Lecture 4 (2014)'),
gj:('Paul Goerss and John Jardine','Simplicial Homotopy Theory, 1999, online reprint'),
st:('Danny Stevenson','Décalage and Kan’s simplicial loop group functor, arXiv:1112.0474v2')}
info=[
(a,xvi,'corrects','Montpellier 157-4, XVI, §6.4(b), pp. 87–89, scans 363–365. Edition pp. 45–46.',r'The asserted strictness fails for each minimum. The hypothesis of stability under filtered colimits is unnecessary to the two stated reductions. See prop:pog41-minimum, thm:wk27-perfect and cor:xvi-absolute-eight.'),
(a,cis,'uses','Theorem 6.1.18, p. 242.',r'The weak minimum is the class of nerve weak equivalences even under the absolute version of Theorem A.'),
(b,xvi,'question','XVI, pp. 88–89 and 92–95, scans 364–365 and 368–371, notes 41–44. Edition pp. 46–48.',r'The comparison on subdivisions here allows arbitrary subdivisions on both sides. Scan 370 records the absence of p. 94. The earlier triangle calculation is prop:paths-triangle.'),
(b,bm,'uses','Remark 2.2 and following discussion, p. 4. Theorem 3.10, pp. 10–11.',r'Stong’s core theorem detects categorical homotopy. Barmak and Minian give the simple type under weak point changes. The complete octahedron with a new pair and the two graph models are the tests here.'),
(b,ha,'uses','Proposition 0.17, p. 15.',r'The spanning tree may be contracted.'),
(c,xvi,'question','XVI, pp. 88–89, 92–93 and 95–96, scans 364–365, 368–369 and 371–372. Edition pp. 46–48.',r'The source asks for elementary moves in orders, suggests approximation after subdivision, and asks about a pointed category. Here the functor defined on all maps is required only to invert these moves.'),
(c,sw,'extends','Proposition 2.6, pp. 876–877.',r'The inversion statement in the different category of finite semisimplicial sets is Schwede’s theorem. Abstract simplicial complexes admit vertex identifications. The proof here uses simplicial retractions, handles marked vertices and passes to weak point additions in finite orders.'),
(c,bm,'idea','Theorem 3.10, pp. 10–11. Lemmas 4.9–4.11, pp. 14–15. Theorem 4.13, pp. 15–16.',r'Weak point additions include the face moves. Their contiguity and subdivision arguments concern the class of simple equivalences. Formal inversion with all arrows has a larger consequence.'),
(c,ha,'uses','Theorem 2C.1 and proof, pp. 177–179.',r'Apply the open-star criterion of simplicial approximation also along the time subdivision, holding the marked vertex fixed.'),
(d,dk,'uses','Theorem 11.32, p. 345. Theorem 11.35, p. 350. Proposition 11.36, p. 355.',r'Chapman’s result allows triangulations, and the homotopy and necessary simple type tests compare the lens spaces.'),
(d,dk,'corrects','Example after Proposition 11.36, p. 355.',r'The worked example uses the reverse congruence while retaining the direct torsion test. From \(L(7,1)\) to \(L(7,2)\) the exponents are \(2,5\), and the magnitude uses a sine. The conclusion of the example holds.'),
(d,ha,'uses','Propositions 0.16 and 0.17, p. 15. Theorem 4.5, p. 346.',r'Move one vertex and collapse its interval in the cylinder. The subcomplex conclusion gives a pointed equivalence.'),
(e,xvi,'question','XVI, pp. 88 and 95–96, scans 364 and 371–372. Edition pp. 46 and 48.',r'Torsion of a map and recovering simple types from objects are separate questions. The higher suggestion has no defined target or law.'),
(e,lu,'uses','Propositions 1 and 4, Corollary 5 and Theorem 8, pp. 1–2.',r'Whitehead’s vanishing criterion and the composition formula yield the affine action after the transport convention of thm:rv-torsion.'),
(e,bm,'uses','Proposition 4.8, p. 14. Theorem 4.13, pp. 15–16.',r'Finite-space homotopy equivalences are simple, so the translation term is zero on categorical equivalences up to natural homotopy.'),
(f,vii,'corrects','Montpellier 157-2, VII, pp. 112–113, scans 373–374. Edition p. 71, notes 23–24.',r'The author withdraws his proposed obstruction. The text discusses a simplicial monoid. The stronger simplicial group assertion is justified for loop spaces.'),
(f,gj,'uses','V, Theorem 5.10 and Corollary 5.11, p. 285. Remark 6.5, p. 287.',r'Kan’s loop group bundle has contractible total space up to weak equivalence. Use only the existence of a one-vertex replacement from the remark. Successive fibre products identify the multiplication.'),
(f,st,'uses','Principal action, pp. 14–15. Theorem 21, p. 18.',r'The unit for a reduced simplicial set is a weak equivalence. The right action gives the product in the stated order.')]
rd='Source comparison in records/C2_XVI_SIMPLE/COMPARISON.md and SOURCE_RECEIPTS.tsv. Tests in DECISIVE.md.'
def human(id):return id+' — '+hum[id][1]
dump('PROVENANCE_candidate','statement role names sources locators new_and_whose read checked_by checked_at',[(names[k],role,hum[id][0],human(id),loc,n,rd,who,now) for k,id,role,loc,n in info])
meth=[(k,hum[id][0]+' — '+human(id),loc,n,'Opened and checked for the specified scope.') for k,id,role,loc,n in info]
meth += [
(a,ai+', SA32 agent c and DER XVI','SA32-300321, XVI-C036–041. Earlier prop:pog41-minimum.',r'Keep the forward gluing reading distinct from the full list. The two reductions now follow also for the weak axioms.','The earlier degree of coverage is preserved.'),
(b,ai+', SA32 agent c and DER XVI','SA32-300322, XVI-C042–045 and C049–056. Prior prop:paths-triangle, prop:rv-core, ex:rv-octa, thm:rv-core-sd.',r'The triangle excludes invariance of a fixed order under subdivision. The graph pair excludes strict equivalence even with arbitrary subdivisions of two orders. The earlier octahedron had one open face removed.','Examples in the present FIRST.md.'),
(c,ai+', earlier Tome B','prop:be41-simple, thm:rv-one, thm:rv-core-sd, prop:rv-marked.',r'Cellular inversion, stellar comparison, two deletions for an elementary expansion and the disjoint auxiliary order are used here.','The marked comparison requires extra steps.'),
(c,who,'C2_XVI_SIMPLE/ADDENDUM.md and POINTED.md.',r'Use ordered prism and stellar moves, then the auxiliary union. Transfer the mark by adding lower duplicates in the principal ideal.','The first assessment was corrected on inversion in the category with all maps.'),
(c,ai+', coordinator in SERIES_BOOK_VI_C2','C2_XVI_OPEN/SIMPLE_FIRST.md, SIMPLE_POINTED_FIRST.md and POS_POINT_FIRST.md.',r'Take the split epimorphism argument twice. Contract coned prism pairs over the link to retain a marked vertex. The independent proof of the mark transfer gives the same enlargement, with a retraction to a three-element order in the upper link instead of the direct beat deletion.','Independent reproof from the statements by the same model.'),
(d,who,'C2_XVI_SIMPLE/FIRST.md and controls.py.',r'The proposed lens pair is classical. Correct its arithmetic by the congruence in Theorem 11.35 and evaluate the sine difference.','The unpointed proof alone would leave the pointed proposal to check.'),
(e,ai+', earlier Tome B and DER XVI','XVI-C043, C049 and C055–056, thm:rv-torsion, ex:rv-five and prop:rv-marked.',r'Use the existing sign and transport conventions. A marked arrow invariant does not give a simple structure from the isomorphism class of an object.','The affine functor spells out the composition rule.'),
(f,ai+', SA32 and DER VII','C-SA32-400007, VIIb-C054–055 and VIIc-A016–017. Corollary cor:reach23-manuscript.',r'The withdrawn inference is separated from the actual comparison. The latter already holds for the full path diagrams.','Known Kan theorem with the law checked by the principal action.')]
dump('METHOD_CREDITS_candidate','label precedent locator method status',meth)
basis={a:'The absolute dichotomy leaves two classes. Both reflect coproducts, and only the total class satisfies the full stability list.',b:'All subdivided graph orders are cores. Vertex degrees distinguish them. The additional triangle leaves one extra element of the core.',c:'Ordered prisms identify contiguous maps after inversion. Subdivision and two split epimorphisms suffice. A lower copy of the marked ideal permits both auxiliary inclusions to use the same point.',d:'The source congruence and the nonzero difference of squared chord products exclude a simple equivalence. Collapse the basepoint interval in the mapping cylinder.',e:'Torsion is a crossed homomorphism and hence defines an affine action on the stated groupoid.',f:'Kan’s principal fibration is a replacement of the point over its base. Its middle face records the product.'}
dump('SOURCE_TIERS_candidate','printed_label tier scope human_inputs_access basis search_record',[(k,'a' if k==f else 'd',titles[k],' / '.join('a. '+human(id)+' '+loc for lab,id,role,loc,n in info if lab==k),basis[k],rd) for k in names])
flags=[
('157-4',364,9,'Uncertain reference to the minimum and to strict homotopy.',r'\(W_\omega\), then strict categorical homotopy.','XVI, p. 88, edition p. 46, note 43 and scan 364. The initial inference is withdrawn there.','likely'),
('157-4',368,3,'Section number uncertain.','6.5.','XVI, p. 92, edition p. 47. The cross-reference from p. 88 agrees with the heading.','sure'),
('157-4',372,3,'Uncertain subscript on the category before inversion of categorical homotopisms.',r'\(\mathrm{Hot}_\bullet\mathrm{Cat}\) in the edition.','XVI, p. 96, edition p. 48. The same paragraph previously asks about the pointed category. Both interpretations are treated.','likely'),
('157-2',374,8,'Uncertain identification of other group objects and of the cited work.','Other group objects than loop spaces. The margin names Quillen without a precise locator.','VII, p. 113, edition p. 71, note 24 confirms withdrawal. The specific book or statement intended by the margin is not identified.','likely')]
dump('READING_FLAGS_candidate','cote page_file line transcription_has likely_reading why how_sure',[(ct,ct+'_scan'+str(p)+'.tex',ln,*etc) for ct,p,ln,*etc in flags])
with open('../../INVENTORY.tsv',newline='') as g:
 rows=csv.DictReader(g,delimiter='\t');hdr=rows.fieldnames;old={r['row_id']:r for r in rows}
status='false as stated, with the counterexample and the corrected statement'
entries=[
(4126,'prop:pog41-minimum',r'Neither the minimum weak localizer nor the minimum subject to \(\mathrm D_{W_\omega}\) is strictly below \(W_\infty\). The full axiom list leaves only the total class and is inconsistent with containment. Forward gluing alone restores the ordinary minimum. The reductions of \((7)\) to \(\mathrm D_{W_\omega}\) and of \((4)\) to the other conditions hold even without \((8)\).',['prop:pog41-minimum',a,'cor:xvi-absolute-eight','thm:wk27-perfect','prop:wk27-minimum'],'prop:pog41-minimum with '+a+', Montpellier 157-4, XVI, pp. 87–89, scans 363–365.','The earlier partial comparison omitted the exact minimum and the two reductions. The dichotomy proves both.','Grothendieck, XVI, §6.4(b). Cisinski, Theorem 6.1.18, p. 242. DER XVI-C036–041.'),
(4127,c,r'Elementary expansions are inverted. The proposed localization cannot distinguish simple types, even for marked finite orders. Inverting just weak point additions among all order maps already inverts all ordinary homotopy equivalences on realizations. Strict homotopy of face orders can fail even after arbitrary subdivisions. Whitehead torsion has an affine functorial interpretation on marked equivalences. No rule for the suggested higher invariant is given.',[c,b,d,e,'prop:paths-triangle','thm:rv-one','prop:rv-marked','prop:be41-simple'],'Chapter 46, '+c+', Montpellier 157-4, XVI, pp. 88–89 and 92–96, scans 364–365 and 368–372.','The graph obstruction and lens pair settle the proposed object distinction. The withdrawal and renewed speculation are recorded with no inference about undefined higher invariants.','Grothendieck, XVI, §§6.4–6.5. Stong, Barmak and Minian, Schwede, Hatcher, Whitehead, Davis and Kirk, Lurie. DER XVI-C042–045 and C049–056. Pointed transfer by '+who+'.'),
(4154,f,r'The withdrawn obstruction to strict associativity for loops is false. A reduced model of the component has a simplicial loop group inducing loop multiplication. The particular path comparison has a separate proof.',[f,'cor:reach23-manuscript'],'Chapter 4, '+f+', Montpellier 157-2, VII, pp. 112–113, scans 373–374.','The body objects even to a monoid. The margin retracts the inference. Kan supplies the stronger group model. The earlier path comparison remains independently proved.','Grothendieck, VII, p. 113, note 24. Kan as in Goerss and Jardine V.5.10–11, p. 285 and Stevenson, Theorem 21, p. 18. DER VIIb-C054–055 and VIIc-A016–017.')]
out=[];events=[]
for n,k,s,parts,loc,reason,credit in entries:
 x=old[f'B-0{n}']
 x.update(statement=s,place=loc,printed_label=k,status=status,checks=who+', '+now+'. Targeted proof and source comparison. '+rd,credited_to=credit+' Previous entry '+x['source_id']+', SA32, '+ai+', 27 November 2026.',reason=reason,processing_state='Checked at the specified scope.',printed_components='; '.join(parts))
 out.append([x[j] for j in hdr]);events.append([k,now,who,'targeted proof check',reason,x['source_id']])
dump('INVENTORY_candidate',hdr,out)
for k in (b,c,d,f):events.append([k,now,who,'computation or formal certificate',basis[k]+' See DECISIVE.md.','C2_XVI_SIMPLE/controls.py'])
dump('CHECK_EVENTS_candidate','statement_id date who type outcome original_statement_id',events)
receipt=[]
pdf={
 xvi:('XVI_OPEN/xvi','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/der-ch16.pdf'),
 vii:('XVI_LIMITS/vii','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChVII-456.pdf'),
 bm:('XVI_SIMPLE/barmak','https://mate.dm.uba.ar/~jbarmak/simplerevisedversion.pdf'),
 sw:('XVI_SIMPLE/schwede','https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/schwede-ttc.pdf'),
 lu:('XVI_SIMPLE/lurie','https://people.math.harvard.edu/~lurie/281notes/Lecture4-Whitehead2.pdf'),
 dk:('XVI_SIMPLE/davis','https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf'),
 gj:('XVI_SIMPLE/goerss','https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Goerss-Jardine2.pdf'),
 st:('XVI_SIMPLE/stevenson','https://arxiv.org/pdf/1112.0474v2')}
for k,path,url,scope in [(k,'reading/'+p+'.pdf',url,'') for k,(p,url) in pdf.items()]+[(cis,'input/B/library/Cisinski2006/Cisinski2006.txt','',''),(ha,'input/B/library/C2_Hatcher2002/C2_Hatcher2002.txt','',''),(xvi,'reading/XV41/157-4.pdf','https://grothendieck.umontpellier.fr/157-4.pdf','Scans 363–365 and 368–372.'),(vii,'reading/XVI_SIMPLE/scan2.pdf','https://grothendieck.umontpellier.fr/157-2.pdf','Scans 373–374.')]+[(key,f'input/B/his_french/{ct}/{ct}_scan{scan}.tex','',f'{ct}, scan {scan}.') for key,ct,scans in [(xvi,'157-4',[363,364,365,368,369,371,372]),(vii,'157-2',[373,374])] for scan in scans]:
 p=base/path
 receipt.append([k,url or path,p.suffix[1:].upper(),hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,len(fitz.open(p)) if p.suffix=='.pdf' else '',scope or ' '.join(loc for lab,id,role,loc,n in info if id==k)])
dump('SOURCE_RECEIPTS','key source format sha256 byte_count pdf_pages pages_or_locus',receipt)
