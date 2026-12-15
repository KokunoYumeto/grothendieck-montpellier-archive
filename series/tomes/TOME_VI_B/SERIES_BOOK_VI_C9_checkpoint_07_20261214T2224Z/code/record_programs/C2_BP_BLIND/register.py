"""Reproduce the check record from the dated seal and comparison."""
from pathlib import Path
from datetime import datetime, timezone
import csv
root=Path(__file__).resolve().parent
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, bpcheck'
seal=(root/'BLIND_SEAL.txt').read_text().splitlines()[0]
checked='2026-12-11T15:35:06Z'
test=datetime.fromtimestamp((root/'finite_bp.txt').stat().st_mtime,tz=timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
L,P,R,D='lem:f14-bp-multiply','prop:f14-bp-path','cor:f14-bp-reorder','cor:f14-bp-pending'
rows=[]
def add(label,kind,t,comment,file):
    rows.append([label,t,who,kind,comment+' See records/C2_BP_BLIND/'+file+'.','E:POLES:F.14'])
for label,comment in [
(L,r'Ordinary smash detected directly by the class of \(1\wedge x\) and the module action.'),
(P,r'Disjoint supports, cofiber triangles, quotient filtration and regraded Postnikov bound prove both implications.'),
(R,r'Partially ordered pairs of a stage and a finite set of factors give the same telescope by cofinal interleaving.'),
(D,r'Independent construction by delaying each truncation until last use. The comparison kernel dies on finite support.')]:
    add(label,'independent re-proof',seal,'Separate worker of the same model, sealed before opening proposed proofs. '+comment,'DERIVATION.md')
for label,comment in [
(L,r'Ravenel gives the invariant initial ideal via Morava and Landweber. The relative bar implication agrees with Pützstück. The coherent structure is supplied by Recollection 2.1(1) and Lurie.'),
(L,r'Bass Lemmas 1.1–1.2 give the multiplication and survival precedent. The spectral witness additionally needs the Hurewicz calculation.'),
(P,r'All filtered lifts and exhaustion checked, including nonuniform ranks. Bass Theorem P proof on p. 470 gives an ordinal precedent. The spectral layers need only be bounded above after regrading.'),
(P,r'Dwyer–Palmieri Lemma 4.1 p. 420 uses a misprinted factor. Tensor with \(\Lambda(S\cup\{i\})\) as in the next line. The endpoint and exactness tests recover the lemma, its use in Lemma 4.9 and the direct spectral argument.'),
(R,r'An arbitrary original block schedule works by retaining its blocks and discarding finitely many exceptional stages. The powers-triangle correction does not alter this conclusion.'),
(D,r'Empty closing blocks have top monomial one. Once the earlier labels expire, the composite on homotopy factors through evaluation, also on arbitrary external coefficients. The powers-triangle correction leaves the comparison unchanged.')]:
    add(label,'targeted proof check',checked,comment,'COMPARISON.md')
for label,comment in [
(L,r'All \(56\) selected Pützstück coordinate comparisons agree. Finite exponent control only.'),
(P,r'Cayley–Hamilton and full basis histories reproduce \(40\) good pairs, \(216\) bad and \(4{,}248\) cancellations over \(47{,}616\) words.'),
(R,r'The \(4{,}096\) reordered finite schedules agree. Omitting early or late occurrences respectively fails \(2{,}783\) and \(3{,}151\) controls.'),
(D,r'Full polynomial expansion agrees in \(788\) squares and \(784\) additional scalar checks. The earlier lifts differ in \(318\) cases.')]:
    add(label,'computation or formal certificate',test,comment,'finite_bp.txt')
with (root/'CHECK_EVENTS.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('statement_id date who type outcome original_statement_id'.split())
    w.writerows(rows)
