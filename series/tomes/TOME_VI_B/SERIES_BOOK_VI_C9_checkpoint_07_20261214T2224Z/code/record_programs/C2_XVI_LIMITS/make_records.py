import csv,re,hashlib,datetime,fitz
from pathlib import Path
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=ai+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, right43'
src=Path('limits.tex').read_text()
a,b,c,d='prop:xvi-perfect-colimits lem:xvi-bounded thm:xvi-fibre-size cor:xvi-perfect-size'.split()
titles={}; names={}; stm={}
for kind,title,k,s in re.findall(r'\\begin\{(proposition|lemma|theorem|corollary)\}\[(.*?)\]\s*\\label\{(.*?)\}\s*(.*?)\\end\{\1\}',src,re.S):
    titles[k]=title;names[k]=f'{kind.capitalize()} ({title}) [{k}]';stm[k]=s.strip()
assert list(names)==[a,b,c,d]
def dump(name,header,rows):
    with open(name+'.tsv','w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split() if isinstance(header,str) else header)
        w.writerows(rows)
xvi='GrothendieckDerivateursXVI'
xviii='DerXVIIISup'
vii='GrothendieckPaths'
xii='GrothendieckDerivateursXIIc33'
book='Cisinski2006'
ma='Maltsiniotis2020'
q='Quillen1973'
AG='Alexander Grothendieck'
DC='Denis-Charles Cisinski'
GM='Georges Maltsiniotis'
DQ='Daniel Quillen'
hum={xvi:(AG,'Les Dérivateurs XVI, Montpellier and Paris, 18 March 2019'),
xviii:(AG,'Les Dérivateurs XVIII, Montpellier and Paris, 17 December 2025'),
vii:(AG,'Les Dérivateurs VII, Montpellier and Paris, 22 December 2001'),
xii:(AG,'Les Dérivateurs XII, part VI, Montpellier and Paris, 30 March 2003'),
book:(DC,'Les préfaisceaux comme modèles des types d’homotopie, Astérisque 308 (2006)'),
ma:(GM,'La théorie de l’homotopie de Grothendieck, provisional augmented edition (March 2020)'),
q:(DQ,'Higher algebraic K-theory I, Lecture Notes in Mathematics 341 (1973)')}
info=[
(a,xvi,'completes','Montpellier 157-4, XVI, pp. 71–74, scans 347–350. Proposition 5.1, edition pp. 40–41.',r'The perfect replacement reduces closure to strict fibres after choosing a representative of the point. Only the fibre consequence of the universal test is needed.'),
(a,xvi,'corrects','XVI, p. 73, scan 349, parenthesis after the canonical factorization. Edition p. 40.',r'The manuscript denies filtered stability to both the minimum and the perfect maps for it. Both are stable by the minimum theorem and the filtered stability of proper and smooth maps.'),
(a,vii,'uses','Montpellier 157-2, VII, pp. 170–171, scans 431–432. Edition pp. 106–107.',r'The mapping path comparison has ordinary perfect projection. The finite support construction at prop:paths-map-factor gives filtered preservation and every infinite cardinal bound.'),
(a,book,'uses','Theorem 6.1.18, p. 242.',r'The minimum for the weak axiom is the class of nerve weak equivalences.'),
(a,q,'uses','Section 1, Proposition 3, p. 92 in the book. The corresponding scan is numbered 84.',r'The based homotopy groups at compatible representatives commute with the filtered colimit. Components are checked by finite zigzags.'),
(a,ma,'uses','Proposition 3.2.18 and Remark 3.2.19, p. 165. Proposition 3.2.3(d), pp. 159–160.',r'The 2020 version directly supplies filtered stability of both classes. The same text supplies the triangle criterion and its dual for the verification.'),
(b,xvi,'extends','XVI, Proposition 5.3.1, Corollary 5.3.2, pp. 74–79, scans 350–355. Edition pp. 41–42.',r'The criterion at the specified bound already holds for presentations preserving sequences. The two cross-comparisons on p. 78 must instead compare the sources to one another and the targets to one another.'),
(b,xviii,'uses','Montpellier 157-5, XVIII, Proposition 4.8.1, pp. 187–188, scans 271–272. Definition 4.13.35, Proposition 4.13.36, pp. 358–359, scans 446–447. Edition pp. 64–65 and 135–136.',r'The earlier cardinal convention is sharpened here to generation from bounded stages under all filtered colimits. The test on one presentation retains continuity.'),
(b,xviii,'idea','XVIII, Lemmas 4.13.37 and 4.13.38, pp. 359–362, scans 447–450. Edition pp. 136–137.',r'Use a bounded filtered subdiagram. The construction in this volume permits the ambient index merely filtered and tracks equality witnesses until the chosen subdiagram embeds in the colimit.'),
(c,xvi,'extends','XVI, Lemma 5.5(b), pp. 80–81, scans 356–357. Edition p. 43, note 40.',r'Grothendieck proposes the same-bound reduction for localizers. '+who+r' treats replete classes and functors preserving filtered colimits and bounds that fix maps to a point. No cancellation is assumed.'),
(c,xviii,'idea','XVIII, Remark 4.13.10.2, p. 302, scan 386. Edition p. 113.',r'The fixed list of recurring tests suggests visiting the fibre tests repeatedly. Here a single cocone incorporates a separate successful extension per point. Each point has its own recurring subsequence.'),
(d,xvi,'completes','XVI, Lemma 5.5(a) and (b), pp. 80–81, scans 356–357. Edition p. 43, note 40.',r'The perfect projection test and the aspherical-object test at a fixed bound need no extra assumption in the unfinished clause. Restriction to connected categories requires containment, which holds under the component axiom.'),
(d,vii,'uses','VII, pp. 170–171, scans 431–432. Edition pp. 106–107.',r'The eventual integer fence yields exactly the terminal category over a point and the perfect replacement preserves the bound.'),
(d,xvi,'uses','XVI, Theorem 5.4 and Lemma 5.6, pp. 79–83, scans 355–359. Edition pp. 43–44.',r'The following countability application uses the existing bounded witness proofs. The auxiliary list still fails on reverse gluing.'),
(d,xii,'uses','Montpellier 157-3, XII, corollary on p. 190, scan 240. Edition p. 126.',r'For the subsequent application include connectedness at iteration zero and test the positive iterates at the selected point.'),
(d,xvi,'question','XVI, pp. 83–87, scans 359–363, Theorem 6.1, Corollary 6.3 and §6.4(a)–(b), edition pp. 44–45.',r'The subsequent question about a finer localizer is settled by the weak minimum theorem. A predicate left unformulated can only affect existence after the other two tests.')]
rd='Direct source review in records/C2_XVI_LIMITS/COMPARISON.md and SOURCE_RECEIPTS.tsv. Checks in DECISIVE.md.'
def source(id):return id+' — '+hum[id][1]
dump('PROVENANCE_candidate','statement role names sources locators new_and_whose read checked_by checked_at',[(names[k],role,hum[id][0],source(id),loc,n,rd,who,now) for k,id,role,loc,n in info])
meth=[(k,hum[id][0]+' — '+source(id),loc,n,'Source checked at this scope.') for k,id,role,loc,n in info]
meth+=[
(a,ai+', SA32 agent c and DER XVI','SA32-300311, 300313, XVI-C001–009 and commentary lines 603–617.',r'Choose a stage representing the point. The direct proof uses its undercategory without changing the whole index.','The same calculation also commutes with the finite lift data.'),
(a,ai+', prior volume arguments','prop:paths-map-factor, thm:wk27-perfect, thm:de32-alternation.',r'Finite intervals control both the paths and their transformations. Ordinary perfect maps compare strict fibres with slices.','An interval of support is not part of the data.'),
(b,ai+', SA32 agent c and DER XVI','SA32-300314–315 and XVI-C010–018, DER XVIII-d, B028–033.',r'Use the simultaneous bounded pair, retain continuity and distinguish the manuscript bound from the successor rank.','The input title for 04119 has the right scope.'),
(b,ai+', earlier Tome B and this run','Chapter 7, par:c006-pairs, records/C2_006. Records C2_XVI_LIMITS/FIRST.md.',r'The alternating presentations are the earlier argument. Closure under arbitrary iterated filtered colimits uses the additional equality witnesses.','The coordinator independently recovered the size argument in C2_XVI_OPEN/FILTERED_FIRST.md.'),
(c,who,'C2_XVI_LIMITS/FIRST.md and limits.tex',r'The sealed plan intersects the requirements over the old points. The final proof replaces each intersection by a cocone and remembers the successful intermediate stages separately at each point.','Independent ordinal scheduling by the coordinator in C2_XVI_OPEN/FILTERED_FIRST.md. The simultaneous version only needs sequential continuity.'),
(d,ai+', SA32 agent c and DER XVI','SA32-300316–320, XVI-C019–035, commentary lines 621–699.',r'The total localizer defeats literal containment in the connected part. The countable witness argument and known correction of the list are retained.','Adjudicated rows remain at their printed anchors in Chapter 7.'),
(d,ai+', earlier Tome B arguments','par:c006-witness, par:c006-loops, par:c006-list, thm:pog41-count, ce:pog41-covers, prop:pog41-minimum.',r'The supplementary argument realizes the iterated loop tests by categorical path fibres and identifies the ordinary and total alternatives.','The extra descent predicate is treated at par:xvi-descent.')]
dump('METHOD_CREDITS_candidate','label precedent locator method status',meth)
basis={a:'A chosen point makes the fibre diagram live on its undercategory. Incoming and outgoing lift categories also use finite data. The path projection commutes with filtered colimits.',b:'Cocones and equality witnesses produce a filtered bounded subdiagram whose colimit embeds. The two alternating subsequences have the same colimit.',c:'At each stage choose one successful later fibre per point and then a common cocone. The separate sequence of intermediate fibres for any point computes its colimit fibre.',d:'The indices passing the test are unchanged by the perfect projection. Terminal maps are fixed up to isomorphism. The total class refutes the connected restriction without a further premise.'}
dump('SOURCE_TIERS_candidate','printed_label tier scope human_inputs_access basis search_record',[(k,'d',titles[k],' / '.join('a. '+source(id)+' '+loc for lab,id,role,loc,n in info if lab==k),basis[k],rd) for k in names])
flags=[
(349,'7',r'\(8_{\alpha}\) or \(8_{\mathrm a}\)',r'\((8)\).','The axiom heading and the sequential alternative match edition p. 40. No separate subcase is used here.','likely'),
(352,'11',r'\(13.3.5\) or \(13.35\)',r'XVIII, Proposition \(4.13.36\), preceded by Definition \(4.13.35\).','Edition p. 41, note 38. The criterion itself occurs at XVIII, pp. 358–359, 157-5, scans 446–447. This identifies the reference, not the precise handwritten numeral.','likely'),
(355,'14','Uncertain adjective in the definition of ordinary equivalences.','cohomologique','Edition p. 43 note 39 and the cohomological criterion at XII, p. 190. The reading is editorial.','likely'),
(362,'11',r'The exception is written \(\mathrm D_{W_\omega}\).',r'\(W_\infty\).','XVI, edition p. 45 also uses the condition where the localizer is required. The theorem just given and the type of the exception determine the meaning.','sure'),
(363,'4',r'\(W^{\mathrm{ni}}\) or \(W^{\mathrm{ui}}\)',r'\(W^u\).','The pullback test agrees with Lemma 5.5(b), p. 80, and the formula on edition p. 45.','sure')]
dump('READING_FLAGS_candidate','cote page_file line transcription_has likely_reading why how_sure',[('157-4',f'157-4_scan{p}.tex',*rest) for p,*rest in flags])
with open('../../INVENTORY.tsv',newline='') as f:
    r=csv.DictReader(f,delimiter='\t');hdr=r.fieldnames
    old={x['row_id']:x for x in r}
entries=[
(4118,a,'proved',stm[a],[a,'eq:xvi-colimit-fibre','prop:paths-map-factor','thm:wk27-perfect'],'XVI, pp. 71–74, scans 347–350.','The fibre criterion only needs the point consequence of universal weakness. The two negative remarks on filtered stability are separately corrected.','Grothendieck, XVI, Proposition 5.1 and VII, pp. 170–171. Quillen, Proposition 3, p. 92. Cisinski, Theorem 6.1.18. Maltsiniotis 2020, Proposition 3.2.18 and Remark 3.2.19.'),
(4122,d,'false as stated, with the counterexample and the corrected statement',stm[d]+'\n'+r'The total class passes the displayed assumptions and has both the empty category and a discrete pair aspherical. Component bijections and nonempty connected categories admit the claimed countable bound.',[d,c,b,a,'par:xvi-count','par:c006-witness','par:c006-loops'],'XVI, pp. 80–82, scans 356–358.','The two size tests work under the displayed assumptions. The literal placement of all aspherical objects inside connected categories fails without a restriction. The earlier witness proof supplies Lemma 5.6.','Grothendieck, XVI, Lemmas 5.5 and 5.6, XVIII, 4.13.10.2, 4.13.36–38. The general family argument is by '+who+'.'),
(4125,'par:xvi-finer','proved',r'No weak localizer is strictly below \(W_\infty\). The component and ordinary perfect fibre conditions characterize it. Adding a predicate leaves it as the unique solution if it passes the predicate, and leaves no solution otherwise. A strictly larger component-preserving localizer fails \(\mathrm D_{W_\omega}\).',['par:xvi-finer','par:xvi-descent','prop:wk27-minimum','thm:wk27-perfect','prop:pog41-minimum'],'XVI, pp. 85–87, scans 361–363.','The project entry combines a question about strict inclusion with an unspecified descent condition. The former is settled and no definition is supplied for the latter. The text names the condition where the exception must be a localizer.','Grothendieck, XVI, Corollary 6.3 and §6.4(a)–(b). Cisinski, Theorem 6.1.18, p. 242. DER XVI-C033–035, '+ai+'.')]
out=[];events=[]
for n,k,status,s,parts,loc,reason,credit in entries:
    x=old[f'B-0{n}']
    sa=x['source_id'].split('-')[-1]
    x.update(statement=s,place='Chapter 45, '+k+', Montpellier 157-4, '+loc,printed_label=k,status=status,checks=who+', '+now+'. Targeted proof and source check. '+rd,credited_to=credit+' Previous record SA32-'+sa+', SA32 agent c, '+ai+', 27 November 2026.',reason=reason,processing_state='Checked at the indicated scope.',printed_components='; '.join(parts))
    out.append([x[j] for j in hdr])
    events.append([k,now,who,'targeted proof check',reason,x['source_id']])
dump('INVENTORY_candidate',hdr,out)
routes=[
(4116,'par:xvi-colimits','The two colimit conditions are explicit on pp. 71–72, scans 347–348, edition p. 40. The countable condition is the sequence condition.'),
(4119,b,'The same bound survives arbitrary repeated filtered-colimit generation and can be tested using only sequential continuity in the adapted presentation.'),
(4120,b,'The correctly ordered pairs give the canonical presentation. The two crossed tests on p. 78 fail the 729-case discrete check.'),
(4121,'par:xvi-count','The ordinary equivalences are countably generated. The independent reverse-gluing obstruction remains in force.'),
(4123,'par:xvi-count','A chosen representative stage gives categorical iterated loops preserving all the required colimits and sizes. The reference to XVIII is Remark 4.13.10.2 on manuscript p. 302.'),
(4124,'par:xvi-descent','The upper bound from the source becomes uniqueness by the minimum theorem. The nontotal alternative is checked by the strict fibre argument.')]
rr=[]
for n,k,reason in routes:
    x=old[f'B-0{n}']
    rr.append([x['row_id'],x['source_id'],x['printed_label'],k,reason])
    events.append([x['printed_label'],now,who,'targeted proof check',reason,x['source_id']])
for k in names:
    events.append([k,now,who,'computation or formal certificate',basis[k]+' Finite checks and limitations are recorded in DECISIVE.md.','C2_XVI_LIMITS/controls.py'])
dump('CHECK_EVENTS_candidate','statement_id date who type outcome original_statement_id',events)
dump('RETAINED','row_id source_id existing_label complementary_label review',rr)
base=Path('../../../../')
receipt=[]
for key,path,url,scope in [
(xvi,'reading/XVI_OPEN/xvi.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/der-ch16.pdf','Edition pp. 40–45 with notes 38–40.'),
(xviii,'reading/XVI_LIMITS/xviii.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/der-ch18.pdf','Edition pp. 64–65, 113 and 135–137.'),
(vii,'reading/XVI_LIMITS/vii.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChVII-456.pdf','Edition pp. 106–107.'),
(xii,'reading/XVI_LIMITS/xiic.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIc-30-03-03.pdf','Edition p. 126.'),
(book,'input/B/library/Cisinski2006/Cisinski2006.txt','',''),
(ma,'input/B/library/Maltsiniotis2020/Maltsiniotis2020.txt','',''),
(q,'input/B/library/D11_C2_Quillen1973/D11_C2_Quillen1973.txt','','')]+[(key,f'input/B/his_french/{cote}/{cote}_scan{scan}.tex','',f'{cote}, scan {scan}.') for key,cote,scans in [(xvi,'157-4',range(347,364)),(xviii,'157-5',[271,272,386,387,446,447,448,449,450]),(vii,'157-2',[431,432]),(xii,'157-3',[240])] for scan in scans]:
    p=base/path
    receipt.append([key,url or path,p.suffix[1:].upper(),hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,len(fitz.open(p)) if p.suffix=='.pdf' else '',scope or ' '.join(loc for lab,id,role,loc,n in info if id==key)])
dump('SOURCE_RECEIPTS','key source format sha256 byte_count pdf_pages pages_or_locus',receipt)
