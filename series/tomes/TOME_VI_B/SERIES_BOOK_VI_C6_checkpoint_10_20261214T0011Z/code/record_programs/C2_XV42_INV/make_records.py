from datetime import datetime,timezone
import csv,re
from pathlib import Path

now=datetime.now(timezone.utc).isoformat(timespec='seconds')
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, Tome B, inverse42'
inv='lem:xv-inverse-class'
elt='cor:xv-elements-rank'
obs='ex:xv-inverse-rank'
cat='lem:xv-small-cat'
doc='subsec:xv-elements'
gn='GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV, Montpellier and Paris edition, 5 November 2010.'
gv='SGA4IAction — A. Grothendieck and J.-L. Verdier, Préfaisceaux, SGA 4 I (1972).'
bt='Beke2000 — Tibor Beke, Sheafifiable homotopy model categories, 2000.'
ref='records/C2_XV42_INV/COMPARISON.md'
src=Path('inverse.tex').read_text()
stat=lambda env:re.search(r'\\begin\{'+env+r'\}\[[^\n]+\]\s*\\label\{[^\n]+\}\s*(.+?)\s*\\end\{'+env+'\\}',src,re.S).group(1)
data=[
('B-02608',[inv,cat,elt],r'The stages \(|\operatorname{Mor}X|\leq\pi\) in small categories satisfy the cardinal filtration axioms and filtered colimits commute with finite limits. '+stat('lemma'),'XV, (8.3)–(8.4), pp. 100–102, scans 226–228, and Lemma 8.1 pp. 102–103, scans 228–229','The two parts are printed separately. Lemma 39.7 already proves the categorical estimates. SGA 4 I 9.14 gives the cardinal estimate, while Grothendieck gives the inverse-image statement in XV, with the transport of the adapted cofinality test supplying its proof.'),
('B-03417',[elt,'prop:xv-size-diagrams'],r'For \(\widehat A\) the relevant pointwise filtration is the one of SGA 4 I, Corollary 9.24, pp. 176–178, especially p. 177. The starting bound \(2^{c_0}\) there can be lowered to \(c_0=\max(\aleph_0,|\operatorname{Mor}A|)\) for presheaves.','XV, pp. 74 and 100, scans 200 and 226','The supplied page 172 does not locate the corollary. Its statement begins on p. 176, concludes on p. 177 and its proof ends on p. 178. The earlier manuscript citation and edition p. 55 disambiguate the reference.'),
('B-03418',[elt,cat,'prop:xv-bounded-union'],r'The cardinal filtration uses SGA 4 I Definition 9.12. The closure conditions \((d_0),(d_1),(d_2),(e)\) occur on XV, pp. 45–46. Proposition 5.3 begins on p. 46. Formula (5.3) on p. 51 tests membership against closed cofinal subsets of the bounded subobjects.','XV, pp. 45–46, 51 and 101, scans 171–172, 177 and 227','Disambiguate the index notation 5.3 at scan 177. It is the numbered formula, distinct from Proposition 5.3 on scan 172. The categorical bounds follow from Lemma 39.7 without an abstract inference from image closure to subobject closure.'),
('B-03419',[doc,elt],r'The presheaf convention is \(\widehat A=\operatorname{Fun}(A^{\mathrm{op}},\mathrm{Set})\). An arrow of \(A/X\) over \(u:a\to b\) with target \((b,y)\) has source \((a,X(u)y)\).','XV, p. 100, scan 226, (8.1) and line 27, also p. 105, scan 231','The image shows no distinct opposite marker and the electronic edition gives the same unmarked argument. Presheaves and the category of elements fix the mathematical variance independently of the glyph.'),
('B-03422',[inv,obs,elt],stat('lemma'),'XV, Lemma 8.1, pp. 102–103, scans 228–229, edition p. 56',r'At a common bound, transport each bounded directed supremum and then the entire colimit. At an unspecified rank use SGA 4 I 9.14 together with 9.17 and the same small generating family in Theorem 39.12. The slice example shows why preserving filtered colimits alone cannot preserve a specified rank.')]
with open('../../INVENTORY.tsv',newline='') as f:
 reader=csv.DictReader(f,delimiter='\t')
 header=reader.fieldnames
 orig={r['row_id']:r for r in reader if r['row_id'] in {e[0] for e in data}}
def dump(name,head,rows):
 with open(name+'_candidate.tsv','w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(head);w.writerows(rows)
inventory=[]
events=[]
for rid,labs,s,loc,why in data:
 r=orig[rid]
 r.update(statement=s,place='Chapter 42 with earlier cross-references, Montpellier 157-4, '+loc,printed_label=labs[0],status='proved' if rid in ('B-02608','B-03422') else 'known, cited',checks=who+', '+now+'. Same-model derivation and direct source comparison, '+ref+' and checks.out.',credited_to='Alexander Grothendieck, Montpellier 157-4, '+loc+'. Grothendieck and Verdier, SGA 4 I. Earlier checks by SA32 agent b, 27 November 2026 and DER XV-b commentary by GPT-6 Astra (OpenAI), ChatGPT Pro mode.',reason=why,processing_state='Adjudicated at the printed scope.',printed_components='; '.join(labs))
 inventory.append([r[k] for k in header])
 events.append([labs[0],now,who,'targeted proof and source check' if r['status']=='proved' else 'source comparison',why,r['source_id']])
events.append([cat,now,who,'additional same-model proof check',r'Independent derivation matched the existing proof of 39.7 for categories. Generated subcategories require closure under finite paths, while the directed union needs no added composites. Checked all generator sets in the four-object chain.','E:SA32:B-item-200771'])
dump('INVENTORY',header,inventory)
dump('CHECK_EVENTS','statement_id date who type outcome original_statement_id'.split(),events)
items=[
(inv,'Grothendieck',gn,'Montpellier 157-4, XV, Definition 5.12 p. 66 and Lemma 8.1 pp. 102–103, scans 192 and 228–229, edition p. 56.',r'Grothendieck states the two conclusions. The proof transports perfectly adapted presentations as in the DER XV-b commentary p. 103 by GPT-6 Astra (OpenAI), ChatGPT Pro mode. This run verifies the common rank using Theorem 39.12.'),
(inv,'Grothendieck;Verdier',gv,'I, Definition 9.2 p. 140, Definition 9.12 pp. 149–150, Proposition 9.14 pp. 153–154 and Proposition 9.16 and Corollary 9.17 pp. 155–156.',r'Bound a small stage and count its presentation indices. Large powers of two give a simultaneous bound and a matching target rank.'),
(inv,'Beke',bt,'Definition 1.14 p. 12 and Proposition 1.18 p. 13, author manuscript dated 17 September 2000.',r'Comparison for accessibly embedded arrow classes. Its closure hypothesis at some regular cardinal differs from closure under all small filtered colimits.'),
(elt,'Grothendieck',gn,'Montpellier 157-4, XV, (8.1)–(8.4), pp. 100–102, scans 226–228, edition pp. 55–56. See also p. 74, scan 200.',r'Grothendieck applies the inverse image to a localizer. The count by the target element, also given in the DER XV-b commentary by GPT-6 Astra (OpenAI), ChatGPT Pro mode, yields the fixed bound for every replete class.'),
(elt,'Grothendieck;Verdier',gv,'I, Definition 1.2 p. 6, Proposition 1.4 p. 8, Proposition 3.1 and Corollary 3.3 p. 18, (3.4.0) p. 19, (9.22.1) p. 175, Corollary 9.24 pp. 176–178.',r'The category of elements and objectwise colimits give filtered preservation. The smaller presheaf stage follows from Proposition 38.4.')]
names={inv:"Lemma 42.1 (Grothendieck's inverse-image lemma)",elt:"Corollary 42.2 (The bound for the category of elements)"}
dump('PROVENANCE','statement role names sources locators new_and_whose read checked_by checked_at'.split(),[[names[k]+' ['+k+']','uses',n,t,l,m,'Primary text inspected and matched. '+ref,who,now] for k,n,t,l,m in items])
dump('METHOD_CREDITS','label precedent locator method status'.split(),[[k,t,l,m,'Verified at the named statement.'] for k,n,t,l,m in items if n!='Beke'])
dump('READING_FLAGS','cote page_file line transcription_has likely_reading why how_sure'.split(),[
['157-4','157-4_scan226.tex','27',r'\(\operatorname{Hom}(A,\mathrm{Ens})\)',r'\(\operatorname{Fun}(A^{\mathrm{op}},\mathrm{Set})\) in the application','No distinct opposite mark is visible. The same unmarked argument occurs on edition p. 55. This is a variance clarification from the category of elements and the sieves on scan 231, without altering the transcription.','possible'],
['157-4','157-4_scan226.tex','27','SGA 4 I 9.24 or 9.2.4 p. 172','SGA 4 I Corollary 9.24, concluding on p. 177','The page in the manuscript resembles 172. Scan 200 and edition p. 55 identify p. 177. The statement starts on p. 176. This is the intended locator, leaving the digit on the manuscript as supplied.','likely'],
['157-4','157-4_scan226.tex','21',r'\(W(6)\) or \(W(5)\)',r'\(W(6)\)','The margin joins accessibility and filtered closure. Formula (8.2), the use on scan 228 and edition p. 55 all assign filtered closure to the sixth condition.','likely']])
