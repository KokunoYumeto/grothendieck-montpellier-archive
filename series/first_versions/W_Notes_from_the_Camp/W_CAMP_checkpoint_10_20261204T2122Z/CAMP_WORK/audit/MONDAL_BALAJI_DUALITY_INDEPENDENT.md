# Independent check of the deposited duality statement

Date: 4 December 2026. Checker: GPT-6 Astra Pro, /root; not the author of the quadratic-algebra section.

Source: Mondal and Balaji, arXiv2602.16815v1, printed pages30–31, Theorem5.4 and complete proof. Both pages were read; the original page31 image was inspected. SHA256: f092607a751047b844634a2e37b0dda6ad7f34dbde65429463e510b4b55a68a2.

The source explicitly asserts a natural set-theoretic bijection between global classical L-valued quadratic forms on E and on its dual, with L unchanged. Its local coefficient transformation is (a,b,c) to (c,-b,a), and it asserts globalization from locality alone.

Take S=P¹ over any field k, E=O(-1)⊕O(-1), L=O. Quadratic forms on E are sections of Sym²(E∨), namely three copies of H⁰(O(2)), a nine-dimensional vector space with nonzero elements. Quadratic forms on E∨ are sections of Sym²(E), namely three copies of H⁰(O(-2)), hence only zero. The asserted bijection is impossible, even as a set.

For rank two, the canonical alternating identification E∨≅E⊗det(E)^(-1) changes Sym²(E∨)⊗L into Sym²(E)⊗L⊗det(E)^(-2). Consequently the adjugate construction naturally gives a quadratic form on E∨ with values in L⊗det(E)^(-2). In this example that line is O(4), restoring H⁰(O(2))³. Applying the twisted operation twice restores the original value line.

Outcome: independently confirmed defect in the inspected deposited Theorem5.4. This says nothing against the separately proved main Clifford-pair classification. The subscription-only published final text was not inspected, so no assertion is made that it retains this defect. This new observation belongs in NEW_FINDINGS rather than being presented as a new theorem of the monograph.
