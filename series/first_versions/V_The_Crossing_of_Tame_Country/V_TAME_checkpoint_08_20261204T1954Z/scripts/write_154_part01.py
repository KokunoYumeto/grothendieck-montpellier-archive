"""Literal observations after actual primary reading of supplied scans001–015.
This is an incomplete cote checkpoint, not a coverage claim for the whole cote.
"""
from pathlib import Path
import csv
base=Path('/workspace/scratch/ee2aa507d31a/deliverables')
rows=[
('001','Institutional cover/logo leaf with a polyhedral emblem; no English counterpart is supplied.','No authorial mathematical proposition or deployment construction occurs.','Excluded from mathematical exposition; cover recorded for coverage'),
('002','A dated revision compares excluding supercritical positions with adding supercritical faces, and draws their local incidence patterns.','X0 retains a high-valence supercritical vertex; X1 admits short length-one specialization arcs and neighboring stable/sub-stable faces, with 2n_i replacing 2(n−1) in the nonstable case.','sec:deployment'),
('003','Counts free pseudoline ends by parity and proposes replacing each high-valence vertex by a disk to avoid the even-case surplus.','The first face model gives 6(n−1) free ends when n is even and 2(n−1) when odd; the disk replacement is intended to give 2(n−1) in both cases.','sec:deployment'),
('004','Completes the disk-replacement model X1-prime, introduces half-length gluing arcs and discusses defects of the first three surfaces.','Vertices on supercritical faces are trivalent; polygon transport remains ramified there, and a natural map to the original surface is still uncertain.','sec:deployment'),
('005','Introduces weight-two transitions sweeping below a supercritical line and indexes nearby vertices by incident vertex-edge pairs.','The X2 model has quadrivalent vertices and 2(n−1) such incidences in the stable case; a final X3 label appears before that model is introduced.','sec:deployment'),
('006','Printed computer-job banner and system notices on reused paper; all displayed text and block lettering were read.','No manuscript mathematical claim; the computing notices are material on the reused support.','Excluded from mathematical exposition; nonmathematical reused-paper content'),
('007','Describes X2 by replacing a disk with antipodal boundary identification, claims unramified polygon transport, and begins X3.','The source explicitly questions its own distinction between the polygon local system on X2 and ramification on X0; this is not a completed monodromy proof.','sec:deployment'),
('008','Printed job-control header on reused paper, without mathematical manuscript text.','No mathematical construction; literal control commands are archival content only.','Excluded from mathematical exposition; nonmathematical reused-paper content'),
('009','Constructs X3 using virtual intersections along a supercritical line and a Möbius-band replacement.','There are 2n_i marked supercritical positions; a map to X is proposed, but the exceptional faces no longer have the uniform polygon type used for internal transport.','sec:deployment'),
('010','Summarizes the five surface variants and their dihedral covers, then continues with printed system-news matter.','The ultimate deployments are associated principal D_2n covers, ramified in the first three models; gluing near supercritical face boundaries remains explicitly uncertain.','sec:deployment; printed support omitted from exposition'),
('012','An earlier dated sequence defines specialization arrows by triangles and argues that the source-target map is injective.','For a nontrivial base arrangement, the proposed directed graph has immediate specialization triangles and two generization choices at each old vertex on the moving line.','sec:deployment'),
('013','Orders specialization arcs and generization points on the side-cover polygon, then tries to show graph valence at least three.','The stable case uses at least three specialization triangles; the proposed sub-stable case is continued and refuted on the next page.','sec:deployment'),
('014','Finds a sub-stable counterexample to the previous valence argument and realizes that coincident, supercritical lines were omitted.','Specialization corridors from sub-stable positions to a base line must be added to the transition data; these are not ordinary specialization triangles.','sec:deployment'),
('015','Analyzes generizations of a coincident line using the orientation cover and corrects immediate versus composite transitions.','There are 2nu sub-stable immediate generizations; adding the 2nu stable composite ones gives 4nu, with the correction explicit in the margin.','sec:deployment'),
]
with (base/'reading_rows/154.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['cote','page_file','what_the_page_does','main_statement','section_or_why'])
 for n,*r in rows:w.writerow(['154',f'his_french/154/154_scan{n}.tex',*r])
flags=[
('003','27','Even case sub-stable faces contribute unsure1/0, stable faces1, total2(n−1)','Zero for the sub-stable contribution is required by the stated total','There are 2(n−1) of each neighboring face type; two contributions of one would double the displayed target.','high arithmetic; ink remains unsure'),
('005','13','D_i embedded in X3 while the paragraph constructs X2','Probably X2, pending the following separate definition of X3','The next surviving leaf identifies D_i inside X2, and X3 is introduced only as variant4.','medium source notation issue'),
('007','3,7','Polygon transport is a local system on X2; author then asks why same reasoning would not work on X0','Retain the explicit unresolved monodromy question','The marginal note says a point escapes the writer; no proof of the claimed transport distinction is supplied here.','high status qualification; no transcription change'),
('015','27-29','Immediate generizations counted as4nu; margin says2nu for immediate only','2nu immediate sub-stable;4nu when including stable composites','The same page explicitly says stable generizations factor through sub-stable ones.','high author-corrected distinction'),
]
with (base/'flags/154.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['cote','page_file','line','transcription','likely_reading','reason','confidence'])
 for n,*r in flags:w.writerow(['154',f'his_french/154/154_scan{n}.tex',*r])
