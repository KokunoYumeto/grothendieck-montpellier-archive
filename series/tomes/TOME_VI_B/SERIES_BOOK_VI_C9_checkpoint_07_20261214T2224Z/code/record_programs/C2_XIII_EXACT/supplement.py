from datetime import datetime,timezone
from pathlib import Path
import csv
stamp=datetime.now(timezone.utc).isoformat()
who="GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, worker bpcheck"
pr='par:xiii-parity';co='par:xiii-countable';ze='par:xiii-zero';ad='par:xiii-additive';pt='par:xiii-pointed'
def write(name,header,rows):
    with open(name,'w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
methods=[];prov=[];events=[]
def src(label,key,names,loc,method,role='uses',credit=True):
    if credit:methods.append([label,key,loc,method,'Verified at cited locus. See records/C2_XIII_EXACT/COUNTABLE_REVIEW.md.'])
    prov.append(['Chapter 36 ['+label+']',role,names,key,loc,method,'See records/C2_XIII_EXACT/COUNTABLE_REVIEW.md and COUNTABLE_SOURCE_RECEIPTS.tsv. Same model.',who,stamp])
def evt(label,orig,msg,how='targeted proof check'):
    events.append([label,stamp,who,how,msg+' See records/C2_XIII_EXACT/COUNTABLE_REVIEW.md.',orig])
src(pr,'MeierXIII','Lennart Meier, crediting a discussion with Karol Szumiło','Answer 250824, 27 September 2016, opening acknowledgment and paragraphs on the cone and final retract',r'The reduced class of the cone and the summand of a free module are the human precedent. This run supplies the finite matrix-ring instance and the two Quillen pairs with the stated polar tests.')
src(pr,'WeibelKBook','Charles A. Weibel','II, Example 2.1.2, chapter PDF p. 6',r'The simple and regular modules over \(M_2(k)\) have classes \(1,2\). In degree zero this gives exactly the parity obstruction.')
src(pr,'BartonXIII','Reid Barton','Question 383362 and clarification of 10 February 2021',r'The question specifies two out of three and asks which extra maps are inverted. All maps are inverted here.','idea',False)
src(co,'WeibelKBook','Samuel Eilenberg, as recorded by Charles A. Weibel','II, Example 9.1.4, chapter PDF p. 88',r'Use the countable coproduct and its shift under \(A\). This run tests the shift by a path and two pushouts without assuming preservation of infinite coproducts by weak maps.')
src(co,'QuillenLinear33','Daniel Quillen','Definition 1.1.1 pp. 14–15, Definition 1.1.4 p. 19, covering homotopy corollary p. 20, Lemma 1.5.1 pp. 67–68 and Proposition 1.5.1 p. 70',r'Paths detect the shift. A relative cylinder gives the left lifting test without a bifibrancy hypothesis. Apply the closed saturation theorem after taking retract closures.')
src(co,'Hovey1999','Mark Hovey','Lemma 1.1.9 p. 5',r'A map in \(r(C)\) is a retract of a member of \(TF\). Thus \(l(F)\) lifts against it. The same method identifies the enlarged intersections.')
src(co,'CurienXIII','Pierre-Louis Curien','Proposition 2.4 p. 4, Proposition 4.10 p. 14 and Proposition 4.14 with subsequent discussion p. 17',r'Curien discusses possible failures after removing the retract axiom. Countable sums suffice to rule them out under his ambient completeness assumptions.','idea',False)
src(ze,'RadulescuWk27','Andrei Rădulescu-Banu','Definition 7.2.6 p. 83 and Theorem 7.2.7 p. 84',r'The unrestricted split-pair test is his theorem. Correct \(ri=1_A\) for \(i:A\to B\). This run reduces to fibrant bases and sections in \(C\cap l(F)\).')
src(ze,'QuillenLinear33','Daniel Quillen','Definition 1.1.4 p. 19',r'Lift a section over a fibrant base against a path to compare the zero endomorphism with the identity.')
src(ad,'RadulescuWk27','Andrei Rădulescu-Banu','Definition 7.2.6 p. 83 and Theorem 7.2.7 p. 84',r'From the split-pair test to the test over zero by splitting off the kernel and applying stability of trivial cofibrations under pushout. Additive refinement by this run.')
src(pt,'MeierXIII','Lennart Meier, crediting a discussion with Karol Szumiło','Answer 250824, reduced class of the cone and final retract',r'The finite parity test of par:xiii-parity is imposed over each nonbasepoint. This run uses the family category to isolate failure over a nonzero base.')
src(pt,'WeibelKBook','Charles A. Weibel','II, Example 2.1.2, chapter PDF p. 6',r'The fibrewise parity invariant uses the same simple-module length as the finite example.')
evt(pr,'XIIIa-B051',r'Meier and Szumiło supply the reduced-class method and the retract obstruction. Restrict to perfect complexes for the ring-theoretic group. The matrix-ring calculation identifies parity. Both factorization pairs and the extra polar equalities have been checked separately.')
evt(pr,'BartonXIII',r'Every zero endomorphism is weak and idempotent. Every map is therefore inverted. This resolves the clarified two-out-of-three question and supplies a homotopy equivalence between bifibrants that is outside \(W\) in the finite convention.')
evt(co,'XIIIa-B051',r'The arbitrary-colimits reading holds. Countable coproducts give the shift in the category under \(A\), and the unmodified path at \(D\) proves it weak. The finite example does not meet this hypothesis.')
evt(co,'XIIIa-B051',r'The implication for the relative cylinder uses that \(r(C)\) consists of retracts of \(TF\). This supplies the implicit lift even in a nonclosed category. Both applications also justify it separately.')
evt(co,'XIIIa-B051',r'Checked the coordinator’s second proof for \(q=pj\) using \(dj=1,\ qd=p\). The relative ends \(jd,1\) agree over \(p\). Restricting the second lift gives the required left lifting property for \(j\).')
evt(co,'CurienXIII',r'Taking both retract closures preserves \(W\) and gives two closed pairs. Quillen saturation now applies. Under Curien’s complete and cocomplete convention all three potential failures are ruled out.')
evt(co,'RadulescuWk27',r'Lemma 7.2.2 assumes stability under countable composites as in CF6 or its dual. Definition 2.2.2 includes retract closure. The coproduct proof needs neither condition.','used and rechecked in this run')
evt(ze,'XIV.052',r'The unrestricted split-pair criterion has correctly typed identities \(ri=1_A\) and \(hg=1_{A_1}\). For the restricted test one can change to a fibrant base by pushout of a trivial cofibration. Testing \(C\cap l(F)\) suffices.')
evt(ad,'XIV.052',r'After replacing the base by a fibrant one, split off the kernel using \(1-ir\). Pushout to zero and then back to the base identifies the single zero-object test with saturation in the additive case.')
evt(pt,'XIV.052',r'Only the zero family becomes zero, while the parity obstruction remains over a pointed pair. Both lifting tests, both factorizations and both intrinsic tests were checked at the stated scope.')
evt(pt,'XIV.052',r'Finite pointed controls over \(\mathbb F_2\) check \(289\) maps, \(15589\) composites, \(7805\) pushouts, \(7809\) pullbacks and \(31427\) lifting squares.','computation or formal certificate')
write('COUNTABLE_CHECK_EVENTS.tsv','statement_id date who type outcome original_statement_id',events)
write('COUNTABLE_METHOD_CREDITS.tsv','label precedent locator method status',methods)
write('COUNTABLE_PROVENANCE.tsv','statement role names sources locators new_and_whose read checked_by checked_at',prov)
