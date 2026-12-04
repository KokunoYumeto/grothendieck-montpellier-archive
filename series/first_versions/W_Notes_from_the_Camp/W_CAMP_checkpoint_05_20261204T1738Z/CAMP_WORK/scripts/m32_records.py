from pathlib import Path
import csv, hashlib, urllib.request
from concurrent.futures import ThreadPoolExecutor
from middle_records import add, check, done

root=Path(__file__).resolve().parents[2]
cache=root/'WEB_SOURCES_MIDDLE'
records=root/'CAMP_WORK'/'records'
S='sec:cohomological-rigidity'
urls=[
('Nagata_1952_valuation_rings.pdf','https://www.cambridge.org/core/services/aop-cambridge-core/content/view/26B873ADB5B5E081DD6735B161E34A0E/S0027763000022959a.pdf/div-class-title-on-krull-s-conjecture-concerning-valuation-rings-div.pdf','Theorem 1 and its construction, pp.29–31, read together with the complete 1955 correction. The known superseded original passage is not used.'),
('Nagata_1955_correction.pdf','https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C3A684A6F79F93EFBE72D607DE61F4AB/S0027763000023436a.pdf/div-class-title-corrections-to-my-paper-on-krull-s-conjecture-concerning-valuation-rings-div.pdf','All four pages read; first page visually inspected to confirm printed reversed inequality in case 2, p.209; correct sign follows directly from (r−s)sigma prime.'),
('HHW_2024_basechange.pdf','https://peterjhaine.github.io/files/nonabelian_basechange_etale_homotopy-published.pdf','Definitions 1.6–1.9; Proposition 2.15 with full gerbe/Postnikov proof and Corollary 2.22; Corollaries 2.30,2.31,2.34,2.36 with printed proofs read. External Gabber and ILO inputs retained as named inputs. No entire-paper claim.'),
('Gongyo_Kato_Uchiba_2609.30851v2.pdf','https://arxiv.org/pdf/2609.30851v2','Sections 1–6 read, including the complete explicit DVR class proof, trace argument, Noetherian reduction and compatible-class filtered-colimit proof of Theorem 1.1. Section 7 affinoid theorem not used.'),
('Eyral_2000_depth.pdf','https://www.numdam.org/article/ASENS_2000_4_33_6_823_0.pdf','Conventions and sections 1–2 read, including the star-intersection neighbourhood construction; section 4 complete direct local-to-global proof read. Section 3 applications and section 5 alternative proof not used.'),
('SGA2.pdf','https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/SGA2.pdf','Exposé XI section 3, 2005 edition pp.101–107, definitions and proofs of parafactorial criteria, factoriality and complete-intersection parafactoriality read. Formal Lefschetz input from Exposé X is named, not separately fully reproved.'),
('Pippi_1710.01908v1.pdf','https://arxiv.org/pdf/1710.01908v1','Lemma 7 construction, Lemma 8 proof and Corollaries 1–2/Theorem 3 deduction, pp.6–10, read. Earlier Popescu/finite-etale equivalence proof not claimed read.'),
('Bhatt_Mathew_arc.pdf','https://arxiv.org/pdf/1807.04725v4','Section 6.1 formal gluing proofs and section 6.2 through Theorem 6.11 and Remark 6.13 read; arc descent and affine rigidity explicitly named external inputs.'),
]
tags={
'0A48':'Full proper henselian local finite-etale equivalence proof read for section m31.',
'09ZI':'Full affine henselian torsion comparison proof, using effacement and induction, read.',
'09ZE':'Full torsion-class effacement proof read; cited finite-cover killing theorem remains a named input.',
'09ZH':'Full henselian degree-zero comparison proof read.',
'0A0B':'Full proper henselian connectedness proof through Stein factorization read.',
'03H2':'Full displayed general Stein factorization proof read; cited coherent finiteness inputs not recursively all audited.',
'0CT9':'Full proper open-and-closed lifting proof read: Chow lemma, compactification, Stein factorization and idempotents.'
}
urls += [(f'Stacks_{t}.html',f'https://stacks.math.columbia.edu/tag/{t}',s) for t,s in tags.items()]
with (records/'FETCHED_SOURCES_MIDDLE.tsv').open() as f:
    existing={r['source_file'] for r in csv.DictReader(f,delimiter='\t')}
def fetch(row):
    name,url,scope=row
    p=cache/name
    if not p.exists():
        p.write_bytes(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read())
    return row,p.read_bytes()
with (records/'FETCHED_SOURCES_MIDDLE.tsv').open('a',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    for (name,url,scope),data in ThreadPoolExecutor(8).map(fetch,[r for r in urls if r[0] not in existing]):
        w.writerow([name,url,hashlib.sha256(data).hexdigest(),len(data),scope])

add('LITERATURE',
['Grothendieck’s SGA2 questions, Hexagon2611.01476v2','Theorems A–B finite cone, full UCT repair; Proposition7.1 polynomial Hartshorne socle computation',S,'https://hexagonmath.org/2611.01476v2 ; complete versioned primary TeX at https://raw.githubusercontent.com/KokunoYumeto/schemes-and-moduli-workbench/main/work/WB-0030/v2/grothendieck_sga2_questions_local_cohomology_homotopical_depth.tex'],
['Grothendieck’s henselian comparison question, Hexagon2612.00026v2','Theorems A–B and additional obstruction/coefficient/descent propositions; every internal proof read and checked at stated scope',S,'https://hexagonmath.org/2612.00026v2 ; complete versioned primary TeX at https://raw.githubusercontent.com/KokunoYumeto/schemes-and-moduli-workbench/main/work/WB-0065/v2/grothendiecks_henselian_comparison_question.tex'],
['Eyral (2000)','Theorem2.4 and entire direct star-union proof, with Hausdorff/locally finite/second-countable hypotheses',S,urls[4][1]+' ; sections1–2 and4, printed pp.824–828,831–834'],
['SGA2 (2005 edition)','XI3.5,3.10,3.13–3.17 parafactoriality and determinant/free-resolution proof idea',S,urls[5][1]+' ; ExposéXI section3, pp.101–107'],
['Nagata (1952; corrected1955)','One-nonzero-prime completely integrally closed nonvaluation ring; valuation bounds and sign correction checked',S,urls[0][1]+' ; Theorem1,pp.29–31, with '+urls[1][1]+' ; all pp.209–212'],
['Pippi (2017)','Global-section henselian pair and proper-pair comparison deduction',S,'https://arxiv.org/pdf/1710.01908v1 ; Lemmas7–8 and Corollaries1–2/Theorem3,pp.6–10'],
['Stacks Project','Affine torsion comparison, proper connectedness, proper closed-fibre lifting',S,'https://stacks.math.columbia.edu/tag/09ZI ; 09ZE,09ZH,0A0B,03H2,0CT9 full displayed proofs'],
['Alper–Hall–Halpern-Leistner–Rydh (2024)','Theorem1.2 affine étale neighbourhood and Example3.1 nodal integral-coefficient obstruction; separate Theorem1.1 algebraization input not independently read',S,'https://www.cambridge.org/core/services/aop-cambridge-core/content/view/311BB8621B10BC3D1F3DF1231FF565FC/S2050509423000609a.pdf/artin-algebraization-for-pairs-with-applications-to-the-local-structure-of-stacks-and-ferrand-pushouts.pdf ; section3,pp.11–12'],
['Gongyo–Kato–Uchiba (2026),arXiv2609.30851v2','Theorem3.2 explicit henselian line class and Theorem1.1 general affine henselian scheme nonvanishing',S,'https://arxiv.org/pdf/2609.30851v2 ; sections1–6,pp.1–12; section7 not used'],
['Bhatt–Mathew (2021)','Formal gluing, Theorem6.11 Fujiwara–Gabber for finitely generated ideal without noetherian hypothesis',S,'https://arxiv.org/pdf/1807.04725v4 ; section6.1 and6.2 through Remark6.13,pp.47–51'],
['Haine–Holzschuh–Wolf (2024)','Truncated torsion-space coefficient definition, gerbe/Postnikov argument and proper/punctured completion corollaries',S,urls[2][1]+' ; Definitions1.6–1.9,Proposition2.15,Corollaries2.22,2.34,2.36,pp.6–7,19–24']
)
add('RESULTS',
['WB-0030.000','A finite four-dimensional cone has local integral cohomology zero below4 and simply connected punctured neighbourhood, but relative pi3=Z/2 and local H4=Z/2.','Proved in posted AI-produced unrefereed source; construction independently rederived here','Grothendieck’s SGA2 questions on local cohomology and homotopical depth','hexagon:2611.01476v2','TheoremA; thm:finite-cone-depth-counterexample',S,'Ten triangle relations give H1(P)=Z/2; suspension, Hurewicz and UCT shift its detection; no analytic realization asserted.'],
['WB-0030.000:B','For a connected nonempty finite link and n>=3, depth>=n iff pi1=0, reduced integral cohomology vanishes below n−1, and H^(n−1) is torsion-free.','Proved in posted AI-produced unrefereed source; full proof independently checked','Grothendieck’s SGA2 questions on local cohomology and homotopical depth','hexagon:2611.01476v2','TheoremB; thm:finite-cone-depth-criterion',S,'Finite generation plus the UCT kills both parts of H_(n−2); successive Hurewicz upgrades homology to homotopy.'],
['WB-0065.000','For separated finite-type X over a noetherian henselian pair, closed points in the closed fibre, all-set H0, and all-degree all-torsion comparison are equivalent.','Proved in posted AI-produced unrefereed source; full proof checked with primary connectedness inputs','Grothendieck’s henselian comparison question','hexagon:2612.00026v2','TheoremA; thm:henselian-closed-point-comparison',S,'A local curve avoids boundary and closed fibre; proper henselian connectedness forces horizontal components proper; closed-cover exact sequence reduces to proper comparison.'],
['WB-0065.000:B','A normal integral qcqs nonseparated nonnoetherian double with principal Cartier closed fibre has all-set H0, H1(X,Z/n)=0 and a split Z/n in H1(Z,Z/n) for every n>1.','Proved in posted AI-produced unrefereed source; full construction checked with Nagata correction','Grothendieck’s henselian comparison question','hexagon:2612.00026v2','TheoremB; thm:henselian-double-counterexample',S,'Nagata fractions force two conic branches; infinite normalization handled by finite approximations; idempotent on punctured closed fibre and Mayer–Vietoris give the difference.'],
['W-M074-structure-coefficients','For a characteristic-zero domain henselian pair with nonzero ideal, flat henselian finite presentation and a positive-dimensional closed fibre imply nonzero H1 of the henselian structure sheaf.','Current preprint main scheme proof read; not asserted as refereed or as a claim about arbitrary coefficients','Gongyo–Kato–Uchiba, Non-vanishing of the structure-sheaf cohomology','arXiv:2609.30851v2','Theorems1.1 and3.2',S,'Quadratic class cannot split between two opens by odd valuations and finite automorphism group; DVR/trace reduction and one compatible class survive noetherian approximation.']
)
check('WB-0030.000','Mathematical rederivation','Computed triangle relations, suspension homology, UCT and Hurewicz shifts; finite-polyhedral and analytic scopes separated.')
check('WB-0030.000:B','Hypothesis audit','Checked n>=3, connected nonempty finite link, use of finite generation, and the next-degree torsion-free condition.')
check('WB-0065.000','Proof and boundary audit','Checked local curve without catenarity, boundary closed point, connected closed fibre, proper horizontal union and closed-cover sheaf sequence; no flatness or locality added.')
check('WB-0065.000:B','Proof and counterexample audit','Checked endpoint valuation signs, corrected Nagata input, infinite normalization/connectedness step, idempotent, H0 equality locus, Mayer–Vietoris, and explicit nonseparated/nonnoetherian reasons.')
check('W-M074-structure-coefficients','Current proof read','Read sections1–6; checked quadratic automorphism lemma, simple-zero valuations, trace injection and compatible nonzero colimit class; henselian-affinoid theorem not used.')
done(S,'sections/m32_cohomological_rigidity.tex','W-M074','66/004 item21 and SGA1962 reminder','Hexagon2611.01476v2;Hexagon2612.00026v2;Nagata1952/1955;Eyral2000;SGA2XI;Pippi2017;Stacks09ZI/09ZE/09ZH/0A0B/03H2/0CT9;AHHR2024;GKU2609.30851v2;BhattMathew2021;HHW2024')

with (records/'SEARCH_MIDDLE.tsv').open('a',newline='') as f:
    csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['2026-12-04','W-M074','arXiv/web newest follow-up','site:arxiv.org/abs henselian cohomology 2026 ; homotopical depth 2026 cohomology torsion cone','Found GKU2609.30851v2, revised24Nov2026; primary proof sections1–6 then read. Depth queries return the already recovered Hexagonv2, not a new independent resolution.','Include the exact scheme nonvanishing theorem with hypotheses and proof mechanism; no affinoid theorem or new priority claim.'])
with (records/'FIELD_MIDDLE.tsv').open('a',newline='') as f:
    csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['Gongyo–Kato–Uchiba,arXiv2609.30851v2','2026-11-24; manuscript date2026-11-25','Unrefereed preprint; full main scheme proof read','In book, precise Theorems1.1 and3.2 only',S,'Sections1–6 actual primary PDF read; section7 separate affinoid theorem excluded.'])

with (root/'CAMP_WORK'/'ANCHOR_PUBLIC_PROOFS_MIDDLE.md').open('a') as f:
    f.write('\n\n## Primary-source completion for the written section\n\nThe m32 draft now explains both main theorems of each recovered source. Nagata1952 Theorem1 was read with all four pages of the1955 correction. The first correction page was also visually inspected: case2 prints w_e(d prime)>w_sigma(d prime) when r<s; the correct sign is <, since the two values are (r−s)sigma prime and (r−s)sigma. This is a local sign slip, and the induction requires the corrected sign. Eyral conventions/sections1–2 and complete direct proof section4 were read; SGA2 XI section3 proofs were read with formal Lefschetz left as a named classical input. HHW definitions and gerbe/Postnikov argument plus comparison corollaries were read, as were Bhatt–Mathew formal gluing and Theorem6.11. GKU2609.30851v2 sections1–6, including the current main theorem proof, were read; the affinoid theorem is not imported. Pippi Lemmas7–8 and proper comparison deduction were read. AHHR section3 proof and nodal example were read; its separate Artin-algebraization input remains explicit. Exact URL/hash/read-scope records accompany these sources. No human or formal verification claim is made.\n')
print('m32 records complete')
