from pathlib import Path
import csv
B=Path('deliverables')
rows=[
(104,'Defines a rotation operation on an oriented relative position with a transition arc.','Cross the transition, reverse the transported orientation, then take the successor of the transported arc; four local specialization/generization cases compare this with transporting the preceding successor.'),
(105,'Completes the restricted transition correspondence and draws the ordinary four-step cycle.','The canonical polygon map matches transition arcs away from the adjacent exceptional pieces; the displayed cycle returns to its first state, but the exceptional corridor-sweep case is explicitly left to check.'),
(106,'Draws five oval chord configurations, including a chain of adjoining disks.','The diagrams show possible continuations of curves through joined boundaries; no text specifies an additional theorem.'),
(107,'Explains the gluing boundary between generalized and specialized regions.','One arc is specialization on region I and generization on region II; the dotted cutting contour stops at that attachment, and the next move depends on encountering a triangle or a vertex.'),
(108,'Compares two local positions before and after a sweep.','Endpoint labels x0,x1 and oriented strands λ,α,β,μ identify the corresponding boundary pieces; the page contains no written general claim.'),
(109,'Records a sparse local crossing and bent-path sketch.','Two crossings, a transverse reference path and an alternative curved passage are drawn without labels or proposition.'),
(110,'Explores repeated local sweeps using numbered paths on computer print.','Several diagrams trace operations1,2,3 and further local continuations; the numerical labels do not by themselves establish a global cycle classification.'),
(111,'Computes multiplicity corrections and studies signs in exceptional attachments.','The identity n−(ν+ν′−1)=(n−1)−(ν−1)−(ν′−1) controls one length; ε is declared positive for a vertex-type special face and negative otherwise, while its intrinsic recovery remains a question.'),
(112,'Tracks primed and antipodal endpoint labels through gluing diagrams.','A marginal warning says x and barred x, as well as their primed counterparts, need not lie on the same original line; endpoint transport must therefore distinguish labels from line continuation.'),
(113,'Compares three local gluings by their effect on an old crossing.','Two conventions remove the vertex and one also exchanges the continuing lines; the vertex-preserving convention is attractive, but its circuits around holes remain untraced.'),
(114,'Compares critical-arc subdivisions and changes of green face-vertex count.','The local parameters satisfy α′,α″≥1 and γ≥2, hence α′+α″+γ≥4; diagrams show cases N′=N−1 and N′=N with associated signs.'),
(115,'Continues the exceptional-attachment and face-subdivision comparisons in color.','Two attached disk boundaries and shortened critical chains illustrate the N′=N−1 case and positive/negative marked transition types; no further complete axiom is written.'),
]
with (B/'reading_rows/154.tsv').open('a') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 for n,a,b in rows:w.writerow(['154',f'his_french/154/154_scan{n:03}.tex',a,b,'sec:deployment'])
flags=[
(105,'370','ν−2+(2+2)=2ν+2.','The literal left side equals ν+2; the intended count or coefficient remains uncertain.','No choice between the transcribed plus/comma readings makes the displayed equality valid for general positiveν. Do not repair the geometric count without further evidence.','high on arithmetic; low on intended formula'),
(113,'43–44','D_i∩Δ_D continues as D′∩Δ_D′.','Likely D_i∩Δ_D continues as D_i∩Δ_D′.','The surrounding comparison contrasts preserving an original line with exchanging D₁ andD₂, so the primed moving line in the target term appears to omit the index.','medium'),
]
with (B/'flags/154.tsv').open('a') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 for n,l,t,p,r,c in flags:w.writerow(['154',f'his_french/154/154_scan{n:03}.tex',l,t,p,r,c])
with (B/'READING/154_working.md').open('a') as f:f.write('''

## Scans 104–110: a concrete rotation permutation and its ordinary circuit

Scan104 finally states a combinatorial operation rather than only drawing possible gluing banks. Its state is(D,ω,a), where D is a relative position,ω its orientation, and a a transition arc on the bank cover. Transition along a gives D′. Setω′ opposite to the continuously transportedω, transport a to b, and let a′ be the successor of b in theω′ direction. This defines the proposed rotationρ(D,ω,a)=(D′,ω′,a′). The sheet compares four local cases, paired according to whether the starting arc specializes or generizes. Equivalently, one can take the transition arc following a in the−ω direction first and then sweep or antisweep it. This equivalence is justified only by a restricted arc correspondence: scan105 completes the sentence by excluding arcs adjacent to a and excluding the antipodal exceptional arc on the other side. The statement is not a bijection of every possible unexpanded transition datum.

The large upper diagram on105 shows a four-step cycle, returning at the fifth displayed state to state1. It tracks two pivots and intermediate oriented strands λ,α,β,γ,μ, whose signs reverse during the transition. Its geometric meaning is the ordinary commuting pair of local operations. The page expressly says the exceptional specialization corresponding to a corridor sweep must be checked separately and merely expects no difference. Consequently the ordinary diagram does not close the outstanding exceptional circuit proof. The bottom multiplicity formula is arithmetically inconsistent as transcribed:ν−2+(2+2)=ν+2, not2ν+2. The intended geometric count is not recoverable from that line alone.

Scans106–110 are supporting diagram studies rather than an uninterrupted proof. Scan106 has adjoining oval charts and continued meridians. Scan107 labels a generalized regionI and specialized regionII: their common arc is specialization forI and generization forII, and the dotted cutting contour stops at this attachment. The caption distinguishes the next general/special move according to whether the path meets a triangle or a vertex. Scan108 keeps endpoint labelsx₀,x₁ and oriented strandsλ,α,β,μ through one sweep. Scan109 is a sparse crossing-and-bent-path sketch. Scan110 traces several numbered local moves and return paths on reused computer output; no written rule establishes that every possible circuit is one of those drawn.

## Scans 111–115: multiplicity lengths, endpoint labels, and vertex preservation

The length scratchwork on111 includes the consistent identity

n−(ν+ν′−1)=(n−1)−(ν−1)−(ν′−1).

It also compares boundary pieces of length n−ν andν−1 and lists several candidate total counts, some canceled. These totals belong to different sketches and are not an asserted common formula. The signε is set to+1 when the special face is of vertex type, and−1 otherwise. The question “How to findε?” asks for an intrinsic recovery rule, linking this sheet to the earlier attempt to recover marked banks from the bare weighted map. The question remains unanswered here.

Scan112 is a full endpoint-tracking sheet. Its labels a,barred a, primed labels and triple labelsx,y,z follow the two sides of a crossing. The explicit warning is thatx and barred x need not lie on the same original line; the same holds forx′ and barred x′. This matters when comparing a boundary antipodism with continuation of named original lines. They cannot silently be treated as the same identification.

Scan113 compares local gluing choices. One destroys the old vertexs and exchangesD₁ withD₂. A second preserves the vertex and the line continuation, which the writer regards as attractive; however, the circuits around a hole still cannot be followed. A third again removes the vertex near the seam. The source therefore gives concrete reasons for preferring or rejecting local conventions, while keeping the global circuit problem open. The notation in the vertex-preserving continuation likely drops the original-line index in its target term, and is flagged.

Scans114–115 refine the transition-subdivision picture. Withα′,α″≥1 andγ≥2, the merged interval has lengthα′+α″+γ≥4. N denotes the number of four-valent green vertices on a face; adjacent sketches exhibitN′=N−1 andN′=N. The colored continuation on115 shows shortened chains of critical subdivisions and positive/negative transition markings on two joined disks. These are local cases of the changing reduced face order already discussed on052–054, not a proof that every supercritical case satisfies the ordinary reflection rule.

**Current primary coverage:** all supplied scans001–115 except absent011and099;113 authored page rows. Next unread:154_scan116.tex. Secondary material remains deferred.
''')
