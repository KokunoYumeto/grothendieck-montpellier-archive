"""Record source readings actually completed by root; do not infer readings."""
from pathlib import Path
import csv, hashlib, json

D = Path(__file__).resolve().parents[2]
W = D.parent

entries = [
 ('external_sources/classical_root/Brown1962.pdf', 'https://www.maths.gla.ac.uk/~mpowell/Brown%20collars.pdf', 'Printed pp.332–338, definitions, Lemmas0–4 and Theorem1 with complete proof; independent collar audit.'),
 ('external_sources/classical_root/SturmfelsZiegler1993.pdf', 'https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/020PREPRINT.pdf', 'Author-preprint text lines1–780, through printed p.16, including Lemma3.2, Proposition3.9/Corollary3.12, Lemma4.1/Proposition4.2 and Corollary4.5. Figure1 area on p.4 was viewed but is blank in this PDF; no figure authentication claimed.'),
 ('external_sources/classical_root/RichterGebertZieglerOrientedMatroids.pdf', 'https://science-to-touch.com/Articles/jrg/21_OrientedMatroids.pdf', 'Author chapter §§7.1.4–7.2.3, printed pp.5–11, text lines223–489: projective representation statement, arrangement equivalence, covector/cocircuit/chirotope axioms and translation. General topological-representation proof is an imported classical foundation, not independently reconstructed here.'),
 ('external_sources/classical_root/FelsnerWeil2001.pdf', 'https://page.math.tu-berlin.de/~felsner/Paper/sas-dam-rev.pdf', 'Author version printed pp.2–5, text lines70–250: marked Euclidean arrangements and complete Sweeping Lemma1 with ClaimsA–B. Minimal directed cycle and source-first fan construction read.'),
 ('external_sources/classical_root/WelkerZieglerZivaljevic1999.pdf', 'https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/041PREPRINT.pdf', 'Author version §2.3 pp.8–9, text lines333–395: exact Gluing Lemma2.4 and cofibration hypotheses. This source states the lemma with earlier proof references; those references are imported, not claimed read.'),
 ('external_sources/classical_forms/Harding1991.pdf', 'https://math.nmsu.edu/people/personal-pages/files/1991-OMLs-whose-MacNeille-Comps-are-not-OML.pdf', 'Printed pp.93–100, complete Proposition2.1 pp.96–97 and ladder/completion comparisons; both operative proposition pages visually inspected.'),
 ('external_sources/classical_forms/HardingKornell2024.pdf', 'https://math.nmsu.edu/people/personal-pages/files/Harding%20Completely-hereditarily-atomic-OMLs.pdf', 'Original §3, definitions and complete proofs through Proposition3.14; extracted lines340–600.'),
 ('external_sources/classical_forms/Winskel1989.pdf', 'https://www.cl.cam.ac.uk/~gw104/An_Introduction_to_Event_Structures.pdf', 'Scanned pp.7–9 and16–21 (printed6–8,15–20): prime representation and event/configuration reconstruction proofs; printed p.18 viewed as image.'),
 ('external_sources/classical_forms/PasekaVetterlein2025.pdf', 'https://link.springer.com/content/pdf/10.1007/s10773-025-06031-4.pdf', 'Original extracted lines90–320,420–505,562–745,1370–1510: definitions, polarity lemmas, adjoint maps and complete Theorems6.7–6.9 in their restricted Fréchet/atomistic scope.'),
 ('external_sources/classical_forms/Ploscica1995_author.pdf', 'https://ploscica.science.upjs.sk/clanky/p08.pdf', 'Complete operative §§1–2, author pp.1–6, Lemmas1.1–1.6 and Theorems1.7,2.1,2.2. Urquhart compactness input explicitly distinguished from the direct proof supplied in exposition.'),
 ('external_sources/classical_forms/CraigHaviarSaoJoao2025.pdf', 'https://arxiv.org/pdf/2509.04417v2', 'Version2 dated5April2026; complete §§2–3, pp.4–14, including maximality, separation and both representation arguments. Section4 is outside this reading.'),
 ('external_sources/classical_forms/CraigHaviar2026.pdf', 'https://link.springer.com/content/pdf/10.1007/s11083-026-09748-x.pdf', 'Complete operative definitions and Lemma2.5, §3 involution construction, §4 two duality arguments; Examples5.1–5.2 also read. Root-authored completed comparison independently audited by read_forms.'),
 ('external_sources/classical_forms/PinheiroSampaioSilva2026.pdf', 'https://arxiv.org/pdf/2611.24879', 'All24 original pages, 1201 extracted lines, read independently for the PSS theorem and its complete proof; see PART_E_root_pss.md.'),
 ('external_sources/classical_forms/KirbySiebenmann1977.pdf', 'https://www.maths.ed.ac.uk/~v1ranick/papers/ks.pdf', 'Additional root reading: EssayV(1.5) p.229 and relative version; §§2–3 pp.233–241; Theorem5.5 and §5.6 pp.251–253; AnnexC Theorem5.3 pp.317–318. Printed229,240,251–253,317 also visually inspected. Earlier forms-reader scope separately recorded.'),
]
out=[]
for path,address,scope in entries:
 p=W/path
 out.append(dict(path=path,address=address,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,portions_actually_read=scope,reader='GPT-6 Astra Pro /root, independent of the corresponding section author except the explicitly delegated M7 expansion'))
with (D/'logs/ROOT_ADDITIONAL_SOURCE_READINGS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]),delimiter='\t');w.writeheader();w.writerows(out)

(D/'READING/root_KS_relative_orbit.md').write_text('''# Kirby–Siebenmann: the relative orbit comparison

Independent reader: GPT-6 Astra Pro, `/root`, 4 December 2026. This is an additional source check for `sec:concordances`, whose prose was written by `/root/read_v2` and is independently audited by `/root/read_v3`.

The original book was read at Essay V (1.5), printed p.229, including the argument that the automorphism quotient maps onto a union of components of the literal sliced structure space, and its explicit version relative to a neighborhood of a closed subset. The bundle theorem is the imported geometric input. The manifold dimension and boundary-dimension exclusions are retained.

The full printed §§2–3 comparison construction on pp.233–241 was read: replacement of structure germs by classifying-map data, the two forgetful equivalences, restriction naturality, passage to fibers over a specified lift, and relative equation (3.2). Its restriction map is a Kan fibration in manifold dimension at least five. The special dimension-four extra condition is not used in the present application.

Theorem5.5(I),(II) and their printed proofs, followed by §5.6 on pp.251–253, were read. The first gives TOP_m/PL_m ≃ K(F₂,3) for m≥5. The second gives the stable TOP/O groups in degrees at most six. Section5.6 identifies the lift space, after a reference lift is chosen, with maps to K(F₂,3), by replacing the obstruction fibration with a path fibration and matching common endpoints. This is natural in the relative subset. The earlier theorem5.2/5.3 geometric calculations remain classical imported inputs; this memo does not claim their entire proofs were reread.

Annex C Theorem5.3, printed pp.317–318, and its proof sketch were read. Its rank bound is k<m with m≥5; it does not supply the stronger rank-four statement, which the exposition derives from the corrected recent pseudo-isotopy theorem.

Printed pp.229,240,251,252,253 and317 were additionally rendered and visually inspected. The exact inequalities and the neighborhood-relative convention agree with the text extraction. The local PDF hash and address are in ROOT_ADDITIONAL_SOURCE_READINGS.tsv.

For the four-dimensional base B, common product collars transfer the boundary-relative problem to the **open five-manifold** B×R, relative to the closed complement of B×(0,1). The theorem's hypotheses therefore hold without applying a five-dimensional manifold-with-four-dimensional-boundary statement. With the product lift as origin, the relative structure space is Map_*(ΣB₊,K(F₂,3)) ≃ Map(B,K(F₂,2)). The homotopy fiber at the identity of the relative PL-to-TOP comparison is the loop space of the standard structure component, hence Map(B,K(F₂,1)). Looping the whole structure space at the product structure gives the same answer because the orbit contains that entire component.

A relative PL-structure difference vanishes precisely when the pushed-forward product structure is connected to the original one in that component. Lifting the path through the relative orbit fibration gives an isotopy with both boundary values fixed to a PL map. The converse follows by pushing forward along the isotopy. This checks the central source dependency in the trace-quotient argument; it is not a proof of the additional surgery realization or of the whole new concordance theorem by itself.
''')
print('Recorded',len(out),'additional original-source scopes and the relative-orbit memo.')
