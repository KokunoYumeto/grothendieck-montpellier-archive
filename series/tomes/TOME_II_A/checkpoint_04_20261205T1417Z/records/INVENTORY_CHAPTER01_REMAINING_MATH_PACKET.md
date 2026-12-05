# Chapter 1: remaining target statements and exact row gates

This packet contains statements and scope boundaries only, not source proofs. All targets below are present in the successor identified in INVENTORY_CHAPTER01_SUCCESSOR_REVIEW.md; proof-ready is distinct from root/referee/build acceptance. No additional precise Chapter1 theorem was found beyond this list.

## Witt specialization

Printed labels: `cor:pd-witt-artinian`.

- **E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-005**: The displayed finite p-typical quotient, with residue k and prescribed truncation, is proposed as the initial truncated PD Artinian ring.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_claims.json:24033-24142`.
- **E:DOSSIER_CRISTAUX_DESCENTES:SA15-6**: The finite p-typical presentation is proposed as the initial ν-truncated divided-power Artinian ring with residue field k; its maximal ideal is the displayed J and it has residue k.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_items.json:10072-10110`.

## General real-valued valuation

Printed labels: `prop:pd-valuation-general`.

- **E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-018**: For a nonarchimedean valuation normalized by v_p(p)=1, v_p(π^n/n!)>0 for every n≥1 iff v_p(π)≥1/(p−1); these valuations tend to infinity iff the inequality is strict.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_claims.json:25334-25432`.
- **E:DOSSIER_CRISTAUX_DESCENTES:SA15-20**: Legendre’s digit formula implies sup_n v_p(n!)/n=1/(p−1). The valuation of π^n/n! is positive for all n≥1 at the weak threshold v_p(π)≥1/(p−1), but tends to infinity exactly at the strict threshold.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_items.json:10679-10733`.

## Classical finite multinomial and integer scalar formulas

Printed labels: `cor:pd-multinomial`.

- **E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-025**: The PD addition, scalar, multiplication and iteration identities imply n!γ_n(x)=x^n, the multinomial formula, and integer homogeneity on the positive ideal.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_claims.json:26024-26123`.
- **E:DOSSIER_CRISTAUX_DESCENTES:SA15-31**: The positive-degree PD identities are formulated first on a nonunital algebra, with extra ambient scalar compatibility for an ideal. The multinomial and factorial identities follow, and Z-scalar compatibility is automatic.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_items.json:11230-11274`.

## Classical coefficient refinement and exact reconstruction

Printed labels: `prop:pd-coefficient-refinement`, `prop:pd-law-reconstruction`.

- **E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-050**: A polynomial law yields coefficient maps compatible with permutations and refinement of finite sums; binary refinements generate arbitrary finite refinements by induction.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_claims.json:28480-28582`.
- **E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-051**: A suitable compatible family of homogeneous coefficient maps determines a polynomial law after arbitrary scalar extension.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_claims.json:28584-28686`.
- **E:DOSSIER_CRISTAUX_DESCENTES:SA15-69**: A polynomial law yields multihomogeneous coefficient maps compatible with refinement and permutations; binary refinement implies arbitrary finite refinement by induction. Reconstruction additionally needs scalar extension/naturality, not just additive identities.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_items.json:12880-12921`.

## Literal formula corrections

Printed labels: `eq:pd-digit-bound`, `rem:pd-historical-axiom-corrections`.

- **E:DOSSIER_CRISTAUX_DESCENTES:SA15-22**: Several literal valuation arguments omit factorial signs. The surviving bounds chif(n)≤1 and chif(n)≤(p−1)ν conflict with the base-p expansion indexed from 0 through ν.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_items.json:10803-10857`.
- **E:DOSSIER_CRISTAUX_DESCENTES:SA15-40**: Raised exponents, ideal letters I/J, overwritten pushout domain and canceled multiplication need preservation. The side condition x∈I,y∈A puts the PD argument y outside its domain.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_items.json:11631-11684`.
- **E:DOSSIER_CRISTAUX_DESCENTES:D12-626**: The divided-power reminders state γ₀(x)=1, ideal membership, factorial and addition relations, nilpotent and quasi-nilpotent qualifications, exp/log, and crystalline-site headings.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_claims.json:48010-48061`.

## Full cartesian Q scope

Printed labels: `thm:transport-cartesian`, `cor:transport-cartesian-sheaves`, `ex:transport-cartesian-ar`, `cor:transport-cartesian-differentials`.

- **E:DOSSIER_CRISTAUX_DESCENTES:SA15-205**: Principal-parts formalization sends finite-order differential operators M→N to O_X-linear maps of stratified pro-modules; stationary/horizontal sections recover M, and the shifted cosimplicial Q^i[M] has the indicated cartesian base-change identities.
  Source locator: `grothendieck_archive_transcription_20261110/research_returns/DOSSIER_CRISTAUX_DESCENTES_final_20261127T0005Z_unzipped/DOSSIER_CRISTAUX_DESCENTES_items.json:1255-1314`.

## All-prime finite detector

Exact source IDs: `E:RESEARCH_SA17:B:finite-PD` (699.233) and `E:VOL_III_B_CRYSTALS:lem-dieu-finite-detector` (252.2). Printed at `prop:pd-all-prime-detector` and `eq:pd-detector-polynomial`.

For every prime p, B=F_p[x,y,u,v]/(x^3,x²y,xy²,y³,xu,yu,xv,yv,u²,v²), K=(x²,xy,y²,u,v), has basis1,x,y,x²,xy,y²,u,v,uv. For z=a x²+bxy+c y²+d u+e v+fuv, the complete PD polynomial is 1+zT+de uv T²+(a^p u+c^p v)T^p+(a^p e+c^p d)uv T^(p+1)+a^p c^p uv T^(2p), with coincident degrees added. It satisfies K^[2p+1]=0 and gamma_p(x²)gamma_p(y²)-gamma_p(xy)^2=uv nonzero. No later Dieudonne application is included.

## Exact supplemental packets

- `CHAPTER01_REMAINING_SOURCE_STATEMENTS.md`: full coefficient/refinement statement, Roby every-endomorphism converse, real-valued valuation scope, I/J domain repairs; no proofs.
- `BLIND_STATEMENTS_CARTESIAN_Q.md`: full CQ1-4 definitions/statements, ordinary versus bounded-shift category and arbitrary sheaf scope; no proofs.
- `BLIND_STATEMENTS_PD_ENVELOPE_PRESENTATION.md`: complete PE1-3 statements and the clean5/033 question; no proofs. Literal overwritten5/035 remains a documentary reading issue.
