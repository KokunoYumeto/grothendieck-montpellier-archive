from pathlib import Path
from datetime import datetime,timezone
import csv,collections
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat()
def rows(n):
 with (A/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))
inv=rows('INVENTORY.tsv');ev=rows('CHECK_EVENTS.tsv');by={r['row_id']:r for r in inv}
ids=['A-f569535edb417ecdba38','A-0bbc35c20307f0aa34c1','A-cc90cb362255262a33bd']
s=r'''# SERIES_BOOK_III_C6 — checkpoint05 outgoing note

Preparation: AT. The scheduled checkpoint was due19:37UTC. The required corrected dual build and page review delayed capture; actual build and capture times are recorded below. This is a working continuation. Tome III.A remains active in Chapter1. Tome III.B retains its legitimate C5 two-review stop, incomplete, with1,416/1,417-page editions; it has not been restarted.

## Messages and retention

Incoming C6 messages001–005 are read and applied. Message005 supersedes the earlier restriction on working records: all useful derivations, drafts, programs and their mathematical outputs, proof checks/reproofs and source-reading notes are retained, irrespective of age. The useful payloads cited by the check history were selectively restored from the already verified local C5 checkpoint34. The exact resolution is in `records/RECOVERED_CHECK_WRITEUPS.md`; apparent missing row-specific writes were checked against their relocated or consolidated complete writeups. Only attached/source copies and obsolete or duplicate build/operational bulk are excluded. There are exactly four current canonical tome PDFs and four latest compiler logs in the transport. No earlier saved checkpoint is deleted or replaced.

The authenticated telegram folder was rechecked at19:36UTC;005 was still the latest message. The first fresh progress review at18:52:39UTC recorded qualifying movement and zero no-movement streak. The next review is19:52UTC. The next scheduled checkpoint is20:22UTC. Restoration, build repairs, packaging and correction of the checking history do not receive movement credit.

## Exact current state

The inventory has10,545 rows:191 proved,23 known/cited and10,331 blank/unprocessed. C6 has integrated48 native occurrences and34 supporting statements above the109-proved restored baseline. There are450 check events,195 access-tier rows,279 provenance rows,91 library links,82 literature rows and45 bounded source findings. Blank states remain unprocessed. A whole native conclusion is credited only at its actual checked domain.

Since checkpoint04, three complete native occurrences and one supporting marked-arithmetic lemma have been integrated in `01an_formal_tame_obstructions.tex`. Both distinct formal constructions are printed in full, together with the actual harmonic finite-word/field gate and the finite/profinite diagonal discrepancy examples. The native decisions are:

| Catalogue | Inventory row | Source identifier | Printed label |
|---|---|---|---|
NATIVE_ROWS

The additional supporting result is `lem:c6obs-arithmetic-exponent`, an explicitly source-aware arithmetic lemma. The received native statements remain unchanged in their source cells.

The harmonic test is the actual signed word in the cyclic norm-one residue torus. Its pointwise equivalence with rational-quartic compatibility retains every coefficient and the dyadic and coefficient-three arguments. The ordinary relative abelian quotient of the finite diagonal example is zero, while its cyclotomically crossed discrepancy is nonzero. Its full profinite-multiplier version has the same mechanism, not a second unrelated proof method.

For the formal beta obstruction, the coefficient-idempotent construction works at every prescribed coefficient prime \(\ell\ge5\): the retained coefficient beta has all integral Kummer coordinates zero, every dyadic multiplication identity and every local formal logarithmic derivative, but
\[
 b^{(\ell-\chi_{-3}(\ell))/3}=\omega^{-2\ell}\ne1.
\]
The separate, statement-led Fourier–Teichmuller construction works integrally in all finite-character components, with a failing cubic test at coefficient five. It proves the whole native nonimplication. Its scope is not silently enlarged to the source construction's stronger every-prescribed-prime assertion. Root read both full frozen derivations, the canonical conversion and the entire new control program, and reran all33 bounded controls. The formal units and abstract group examples are not asserted to be GT elements.

## Corrected error in this session's comparison

The first post-freeze comparison incorrectly identified the original Ihara word with the canonical Nakamura–Schneps word. This was our error, introduced into the initial canonical conversion; the source-aware frozen draft already had the correct canonical negative exponent. In the fixed canonical embedding,
\[
 c_0^{\mathrm{NS}}=\ell_n(f)=\rho_n,\qquad
 \mathcal E_n^{\mathrm{NS}}(X)=X^{-n\rho_n}.
\]
In the original Ihara embedding, \(c_0^{\mathrm{Ih}}=\Psi_n^{(0)}=-\rho_n\) and \(\mathcal E_n^{\mathrm{Ih}}(X)=X^{n\rho_n}\). Simultaneous inversion of both generators relates the embeddings. Its direct tests are
\[
 J(Y_j)=Y_{-j}^{-1},\quad
 D_y(Jf)(X,Y)=-Y^{-1}D_yf(X^{-1},Y^{-1}),\quad
 \mathcal E_n^{\mathrm{NS}}(X)=\mathcal E_n^{\mathrm{Ih}}(X^{-1}).
\]
The corrected lemma and idempotent construction now use canonical NS data directly. The dated event `C6-A-FORMAL-NS-MARKING-REPAIR` explicitly supersedes the mistaken marking portions of the earlier checks, preserving their historical wording with a qualification. Both frozen notes remain untouched. No new independence credit is claimed. The independent zero-coordinate construction and all three native conclusions are unaffected. No Furusho sign error is asserted by this repair.

## Five bounded human-source findings added

The author PDF of Furusho, *Geometric and Arithmetic Subgroups of the Grothendieck–Teichmüller Group* (2003), is identified by SHA256 `c47accf0da1808237ba329b3ee6dffa1d98b522b9418451b2eb55937064f4673`, URL `https://www.math.nagoya-u.ac.jp/~furusho/paper/GTA-mrl.pdf`. The full correction arguments are printed in the source-findings appendix and retained in the reading note. Root checked the relevant original pages, the complete350-line derivation and the entire finite Fox program; all bounded controls were rerun.

FINDINGS

The formal Fox witness is deliberately not a GT or \(K_2\) witness. The two discrepancies in equations(8) and(10) cancel in one subsequent substitution. These findings do not claim that Furusho's conditional GT theorem is false. Equation(14)'s sign had already been repaired in the canonical cubic derivation; registering that existing repair is not a new native mathematical result. The actual dependency propagation was inspected: the canonical argument uses its corrected derivative, and the newer formal construction derives its own direct Fox formulas.

## Work retained and continuing

Both the source-aware odd-Anderson derivation and the separate1,016-line statement-led reconstruction are retained with their complete programs and outputs. Root has read both complete proofs and rerun the fresh12 groups of bounded controls. The distinct elementary orientation and profinite surface-pair duality methods are being combined without dropping either full proof. The new primary input is Wilkes's relative cup-product naturality and surface-pair duality, precisely Proposition3.1 p24 and Proposition6.16 p54 of arXiv:1710.00730v1. Those statements, their printed proofs and the actual page images were read; no reading of every underlying duality/separability proof is claimed. Canonical integration and row decisions remain pending at this checkpoint's source cutoff; no extra completed native rows are counted here.

The full-GT duplication and dyadic multiplication source proofs are the next connected targets. Work is continuing with explicit separation between canonical NS and original Ihara markings, and between actual arithmetic monomiality and claims on all of GT. The full remaining radical–CM discrepancy still lies in
\[
 \prod_{q\ne2,3}\mathbb Z/6,
\]
with \(d_2=d_3=0\) proved on the full group. Its universal vanishing, the remaining tame cubic/quadratic tests and the ordinary relative quotient remain undecided. No full GT/Galois equality is claimed.

A source that could move those open questions would be a full nonabelian construction realizing a nonzero odd-Anderson character in GT, or an exact theorem forcing its vanishing on all GT with its complete hypotheses and proof. Formal beta/gamma values alone do not supply such an element. This request does not suspend any work.

## Build and save scope

BUILD_SCOPE_PENDING

The transport is generated by streaming into parts of at most95MiB. Its helper records each part hash, the complete concatenated ZIP hash and member count; every ZIP member CRC is checked before upload. The complete part(s), reassembly helper and this note are saved on both requested durable destinations. The exact save results are recorded after success. No checkpoint is treated as a final answer or as completion of either tome.
'''
rowsmd=[]
for num,rid in zip(['152.67','152.65','152.220'],ids):
 r=by[rid];rowsmd.append('| '+num+' | `'+rid+'` | `'+r['source_id']+'` | `'+r['printed_label']+'` |')
find=[]
for r in rows('SOURCE_FINDINGS.tsv'):
 if r['finding_id'].startswith('C6-A-FURUSHO'):
  find.append('### '+r['finding_id']+'\n\n**Locator:** '+r['locator']+'.\n\n**Issue:** '+r['source_claim']+'\n\n**Correction/test:** '+r['corrected_statement']+' '+r['evidence']+'\n\n**Limit:** '+r['unaffected_results']+'\n')
s=s.replace('AT',now,1).replace('NATIVE_ROWS','\n'.join(rowsmd)).replace('FINDINGS','\n'.join(find))
(B/'SERIES_BOOK_III_C6_checkpoint_05_out.md').write_text(s)
print('Prepared CP05 note; explicit build placeholder must be replaced before packing.')
