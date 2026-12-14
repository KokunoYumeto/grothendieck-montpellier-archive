from pathlib import Path
import csv, re, hashlib, datetime, fitz
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, right43'
src=Path('right.tex').read_text()
a='cor:xv-presheaf-properness'
b='thm:xv-reverse-right'
names={}; stm={}; titles={}
for j,(kind,title,lab,s) in enumerate(re.findall(r'\\begin\{(theorem|corollary)\}\[(.*?)\]\s*\\label\{(.*?)\}\s*(.*?)\\end\{\1\}',src,re.S),1):
    names[lab]=f'{kind.capitalize()} 43.{j} ({title}) [{lab}]'
    stm[lab]=s.strip()
    titles[lab]=title
assert set(names)=={a,b}
def dump(name,header,rows):
    with open(name+'.tsv','w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split() if isinstance(header,str) else header)
        w.writerows(rows)
gro='GrothendieckDerivateursXVwk'
book='Cisinski2006'
thesis='CisinskiThesis2002'
hb='Hatcher2002'
ab='Bousfield1975Integral'
hum={
'Malt2005CatXV':('Georges Maltsiniotis','La théorie de l’homotopie de Grothendieck, Astérisque 301 (2005)'),
gro:('Alexander Grothendieck','Les Dérivateurs XV, Montpellier and Paris edition, 5 November 2010'),
book:('Denis-Charles Cisinski','Les préfaisceaux comme modèles des types d’homotopie, Astérisque 308 (2006)'),
thesis:('Denis-Charles Cisinski','Les préfaisceaux comme modèles des types d’homotopie, Paris VII thesis (2002)'),
hb:('Allen Hatcher','Algebraic Topology (2002)'),
ab:('A. K. Bousfield','The localization of spaces with respect to homology, Topology 14 (1975)')}
info=[
(b,'Malt2005CatXV','uses','Proposition 1.3.9, p. 38.',r'Weakness of the counit on the slice gives the second transfer.'),
(b,book,'uses','Proposition 4.1.10, Definition 4.1.12 pp. 177–178.',r'The weak test condition and the local test condition identify the adjunction on each slice.'),
(a,gro,'uses','Montpellier 157-4, XV, pp. 100, 103–104, scans 226, 229–230, (8.2) and Corollary 8.3, edition pp. 55, 57.',r'Properness tests the model with presheaf class \(W_A\). The source poses a question.'),
(a,thesis,'uses','Theorem 5.2.18 p. 154, Corollary 5.2.20 and Theorem 5.2.21 pp. 157–158, Theorem 5.3.29 pp. 167–168 and following remark. Proposition 7.3.6 p. 223.',r'The thesis states comparison for nonempty local test categories under accessibility. Its rational example already disproves general properness.'),
(a,book,'uses','Definition 1.5.3 p. 65, Corollary 4.2.18 p. 187, Definition 4.3.21, Example 4.3.22 and Theorem 4.3.24 pp. 195–196, Theorem 4.4.30 p. 210 and Remark 4.4.31 p. 211, Theorem 6.1.11 p. 240.',r'Cisinski supplies the exact criterion by combining right properness, the comparison for local test categories and generation by a set of projections. No new general criterion is claimed.'),
(a,book,'uses','Example 4.3.6 p. 191, Proposition 4.3.16 pp. 193–194, Theorem 9.4.2 and Corollary 9.4.3 p. 373, Proposition 9.4.6 p. 374, Scholium 9.4.7 pp. 374–375.',r'Cisinski states the integral obstruction in the scholium. The preceding proposition concerns rational coefficients.'),
(a,ab,'uses','10.1, Theorem 10.2 pp. 145–146, Theorem 11.1 and Lemma 11.2 p. 146.',r'Bousfield supplies the simplicial homology model and its weak monomorphism lifting test.'),
(b,gro,'completes','Montpellier 157-4, XV, p. 100, scan 226, (8.2) and p. 104, scan 230, (8.3.2)–(8.3.3), edition pp. 55 and 57.',r'The earlier Cisinski results settle the general criterion and integral example. GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, coherent37 and right43, give the uniform strict square and nonempty reversible conclusion, checked independently by a separate same-model worker.'),
(b,book,'uses','Example 3.3.6 pp. 144–145, Theorem 4.1.19 p. 180, Corollary 4.2.19 p. 187, Example 4.3.6 p. 191, 4.3.13 and Corollary 4.3.14 p. 193, Proposition 4.3.16 pp. 193–194.',r'The right adjoint preserves and detects weak equivalences for nonempty local test categories. Adjunction transports the explicit lifting test without assuming small generation.'),
(b,hb,'uses','Example 1B.7 pp. 89–90, Proposition 1B.9 p. 90, Theorems 2A.1 p. 166, 3.2 p. 195 and 3.5 p. 203.',r'The bar construction, degree-one characters and cellular cochains give the covering and the relative obstruction test. The strict simplicial lifting argument is supplied here.'),
(b,hb,'uses','Theorem 1B.11 and Example 1B.13 pp. 92–93, Exercise 5 p. 96, Example 2.48 p. 151.',r'The graph of groups and mapping torus sequence compute the free-by-cyclic example. Exercise 5 is the separate degree-two case used in Lemma 3.10.'),
(b,book,'uses','Theorems 4.4.30 and 6.1.11 pp. 210 and 240, Scholium 9.4.7 pp. 374–375.',r'The published integral result and accessible comparison precede this common obstruction. The strict witness applies also without assuming accessibility.')]
rd='Named passages read and matched. Source locators, distinctions and prior exposure in records/C2_XV43_RIGHT/COMPARISON.md and SOURCE_RECEIPTS.tsv.'
def source(id): return id+' — '+hum[id][1]
dump('PROVENANCE_candidate','statement role names sources locators new_and_whose read checked_by checked_at',[(names[k],role,hum[id][0],source(id),loc,m,rd,who,now) for k,id,role,loc,m in info])
methods=[(k,hum[id][0]+' — '+source(id),loc,m,'Human source matched at the cited place.') for k,id,role,loc,m in info]
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
methods += [
(b,ai+', earlier Tome B proofs','Proposition 15.8 [prop:po35-poles] and Theorem 8.50 [thm:fib30-proper].',r'The character obstruction and the failure of intrinsic factorization are already proved. The uniform square supplies a common witness and the direct transfer avoids an accessibility assumption.','Compared with both earlier proofs.'),
(a,ai+', SA32 agent b and DER XV-b','C-SA32-200150, item SA32-200795, XVb-B066 and commentary line 499.',r'Test category comparison sharpened to local test comparison, with the empty case retained.','Earlier credit checked against both human texts.'),
(b,ai+', SERIES_BOOK_VI_C2 coherent37','records/C2_XV42/RIGHT_FIRST.md',r'Circle retract, relative integral character test and rank-two free group action.','The group nerve version gives a strict pullback.'),
(b,ai+', SERIES_BOOK_VI_C2 right43','records/C2_XV43_RIGHT/FIRST.md and STRONGER.md',r'Degree-two witness before comparison. A seven-sided attaching word and explicit lift of its disk after comparison.','The dual cochain on the cover detects a class not detected by the degree-two choice.'),
(b,ai+', SERIES_BOOK_VI_C2 separate verifier','records/C2_XV43_STRONG/FIRST.md',r'A different free group action and pullback along the splitting.','Same-model re-proof with exposure recorded there.')]
dump('METHOD_CREDITS_candidate','label precedent locator method status',methods)
basis={a:r'The empty category has terminal presheaf category. In the nonempty case the comparison passes to a slice over a representable and generation by aspherical projections gives the precise condition.',b:r'Reverse excision excludes a circle retract of a weak cofiber, which gives the lifting property of the universal cyclic covering. A mapping torus has a weak height map but its cyclic cover retracts onto a circle up to homotopy. The right adjoint carries this failure to every nonempty local test category.'}
dump('SOURCE_TIERS_candidate','printed_label tier scope human_inputs_access basis search_record',[(k,'d',titles[k],' / '.join('a. '+source(id)+' '+loc for lab,id,role,loc,m in info if lab==k),basis[k],rd) for k in (a,b)])
dump('READING_FLAGS_candidate','cote page_file line transcription_has likely_reading why how_sure',[])
with open('../../INVENTORY.tsv',newline='') as f:
    r=csv.DictReader(f,delimiter='\t')
    header=r.fieldnames
    old={x['row_id']:x for x in r if x['row_id'] in ('B-02612','B-03429')}
events=[];records=[]
for k,rid in [(a,'B-02612'),(b,'B-03429')]:
    x=old[rid]
    st=stm[k]
    if k==a: st+=r' Integral homology provides an accessible counterexample to automatic right properness.'
    else: st+=r' Under XV, (8.2) and (8.3.2), the component condition excludes totality, so (8.3.3) fails on every nonempty such base.'
    x.update(statement=st,place='Chapter 43, '+k+', Montpellier 157-4, XV, pp. 100 and 104, scans 226 and 230.',printed_label=k,status='proved',checks=who+' '+now+'. '+rd,credited_to='Alexander Grothendieck, XV (8.3.3). Denis-Charles Cisinski, Theorems 4.4.30 and 6.1.11, Scholium 9.4.7. '+('A. K. Bousfield, Theorem 10.2.' if k==a else 'Cisinski, Corollary 4.3.14. Allen Hatcher, Theorem 1B.11, Example 2.48. Uniform square by '+ai+', SERIES_BOOK_VI_C2, coherent37 and right43.')+' SA32 agent b and DER XV-b, '+ai+'.',reason=basis[k],processing_state='Adjudicated at the printed scope.',printed_components='; '.join([k,b if k==a else a,'cor:xv-proper','prop:xv-pushout','cor:xv-presheaf-model']))
    records.append([x[col] for col in header])
    events.append([k,now,who,'targeted proof and source check',basis[k],x['source_id']])
events += [[b,now,who,'same-model re-proof','The independent free group construction in C2_XV43_STRONG has a different automorphism and pulls back over the splitting. The two methods and their scope agree.','C2_XV43_STRONG/FIRST.md'],[b,now,who,'computation or formal certificate','Word inverses, Smith forms, lifted polygons, triangular lifts, negative cases and parameter ranges in DECISIVE.md. Finite checks only.','C2_XV43_RIGHT/controls.py']]
dump('INVENTORY_candidate',header,records)
dump('CHECK_EVENTS_candidate','statement_id date who type outcome original_statement_id',events)
base=Path('../../../../')
receipts=[]
for key,path,url,scope in [
('Malt2005CatXV','reading/XV42proper/M.pdf','https://www.numdam.org/item/AST_2005__301__R1_0.pdf','Proposition 1.3.9, p. 38.'),
('Grothendieck157_4_XV','reading/XV41/157-4.pdf','https://grothendieck.umontpellier.fr/157-4.pdf','Scan 230, ms. p. 104. Corollary 8.3, (8.3.3).'),
(gro,'reading/XV41/Der-ChXV-05-11-10.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXV-05-11-10.pdf','Edition p. 57. Corollary 8.3.'),
(book,'input/B/library/Cisinski2006/Cisinski2006.txt','',''),
(book,'reading/XV43/AST.pdf','https://www.numdam.org/item/AST_2006__308__R1_0.pdf','Optical comparison pp. 193, 210, 240, 374, PDF 218, 235, 265, 399.'),
(thesis,'input/B/library/CisinskiThesis2002/CisinskiThesis2002.txt','',''),
(hb,'reading/XV42proper/Hatch.pdf','https://pi.math.cornell.edu/~hatcher/AT/AT.pdf',''),
(ab,'reading/XV43/AKB-Spaces.pdf','https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/AKB-Spaces.pdf','')]:
    p=base/path
    receipts.append([key,url or path,p.suffix[1:].upper(),hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,len(fitz.open(p)) if p.suffix=='.pdf' else '',scope or ' '.join(loc for lab,id,role,loc,m in info if id==key)])
dump('SOURCE_RECEIPTS','key source format sha256 byte_count pdf_pages pages_or_locus',receipts)
