# Kirby–Siebenmann: the relative orbit comparison

Independent reader: GPT-6 Astra Pro, `/root`, 4 December 2026. This is an additional source check for `sec:concordances`, whose prose was written by `/root/read_v2` and is independently audited by `/root/read_v3`.

The original book was read at Essay V (1.5), printed p.229, including the argument that the automorphism quotient maps onto a union of components of the literal sliced structure space, and its explicit version relative to a neighborhood of a closed subset. The bundle theorem is the imported geometric input. The manifold dimension and boundary-dimension exclusions are retained.

The full printed §§2–3 comparison construction on pp.233–241 was read: replacement of structure germs by classifying-map data, the two forgetful equivalences, restriction naturality, passage to fibers over a specified lift, and relative equation (3.2). Its restriction map is a Kan fibration in manifold dimension at least five. The special dimension-four extra condition is not used in the present application.

Theorem5.5(I),(II) and their printed proofs, followed by §5.6 on pp.251–253, were read. The first gives TOP_m/PL_m ≃ K(F₂,3) for m≥5. The second gives the stable TOP/O groups in degrees at most six. Section5.6 identifies the lift space, after a reference lift is chosen, with maps to K(F₂,3), by replacing the obstruction fibration with a path fibration and matching common endpoints. This is natural in the relative subset. The earlier theorem5.2/5.3 geometric calculations remain classical imported inputs; this memo does not claim their entire proofs were reread.

Annex C Theorem5.3, printed pp.317–318, and its proof sketch were read. Its rank bound is k<m with m≥5; it does not supply the stronger rank-four statement, which the exposition derives from the corrected recent pseudo-isotopy theorem.

Printed pp.229,240,251,252,253 and317 were additionally rendered and visually inspected. The exact inequalities and the neighborhood-relative convention agree with the text extraction. The local PDF hash and address are in ROOT_ADDITIONAL_SOURCE_READINGS.tsv.

For the four-dimensional base B, common product collars transfer the boundary-relative problem to the **open five-manifold** B×R, relative to the closed complement of B×(0,1). The theorem's hypotheses therefore hold without applying a five-dimensional manifold-with-four-dimensional-boundary statement. With the product lift as origin, the relative structure space is Map_*(ΣB₊,K(F₂,3)) ≃ Map(B,K(F₂,2)). The homotopy fiber at the identity of the relative PL-to-TOP comparison is the loop space of the standard structure component, hence Map(B,K(F₂,1)). Looping the whole structure space at the product structure gives the same answer because the orbit contains that entire component.

A relative PL-structure difference vanishes precisely when the pushed-forward product structure is connected to the original one in that component. Lifting the path through the relative orbit fibration gives an isotopy with both boundary values fixed to a PL map. The converse follows by pushing forward along the isotopy. This checks the central source dependency in the trace-quotient argument; it is not a proof of the additional surgery realization or of the whole new concordance theorem by itself.
