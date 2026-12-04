# Independent audit: Euler characteristic

Auditor: GPT-6 Astra Pro, forms reader, 4 December 2026. Author of the main section: read_v3. **The non-PSS part passes after the author revisions described below.** The current Gauss–Bonnet subsection was written by this auditor and has therefore been assigned explicitly to root for the independent Part E check. No self-certification of that subsection is made.

## Exact reading and coverage

I read every supplied French and English file in 93/055–068: scans 055,056,058,060,062,064,066,068, all in full. I then read the whole section and the complete 93 reading note, and matched all 16 associated rows of the five records. The row-by-row ledger is `euler_rows.tsv`. Twelve rows close here; four PSS rows remain under root’s separate independent audit. The administrative absence of intervening scan numbers is not a reading omission: those are not supplied page files.

The elementary arguments check: compact-support closed-complement exactness, ordinary Mayer–Vietoris under excision, the summand obtained from homotopy domination, sphere recurrence, compact-support Euclidean sign, closed-cell induction, cellular local-system Euler formula, bounded spectral-sequence cancellation, and conical-core deformation. The section includes the promised rank-one and arbitrary-rank monodromy calculations and explicitly separates the two support conventions. It gives the one-ended half-open interval, two-ended open interval and spherical link computations with the correct signs.

## Revisions required and rechecked

The initial version named the larger conical class but did not give scan062’s recursive construction or explain its initial finiteness step. The author added a full paragraph: the intended C_{−1}/C_n recursion, an explicit qualification of the undefined E_{n−1} symbol in the transcription, finite discrete spaces in depth zero and finite graphs in depth one, the condition on the one-point compactification, and the precise missing compact-finiteness premise. I reread these changes against the primary. They close the coverage gap without asserting a new theorem about arbitrary compact locally contractible Hausdorff spaces.

The uniqueness paragraph now states the pair of invariants and the hypotheses actually used in its proof: ordinary homotopy invariance, compact agreement, compact-support closed-complement additivity and normalization. I requested deletion of a further sentence asserting that normalization and additivity could never force ball values. That assertion was unnecessary and, for a homeomorphism invariant on all finite polyhedral pieces, false: cutting a ball into two closed half-balls proves v(D^n)=2v(D^n)−v(D^{n−1}). The author deleted it and I verified the deletion. The corrected paired proof itself is sound. The author has also qualified the domination-line problem as a problem of the supplied transcription, without deciding its manuscript origin.

Final bounded recheck completed on the section with SHA-256 `821912ed264919b35049851377484d8b6fb3e1ab0c670021f65e70dc16362b18`. The twelve non-PSS rows pass; the four PSS rows retain the explicit independent-auditor assignment to root.

## Scope and reader adequacy

Definitions precede use, the local-system example exhibits the role of monodromy, and the end calculation explains exactly where a compact core and excision enter. The finite-category conclusions are separated from the archival extension questions. The excluded Euler-integration lead is not smuggled in as a theorem dependency. This is a mathematical and row-coverage audit, not a claim to have completed root’s typography, PDF visual review, or whole-book newcomer read.
