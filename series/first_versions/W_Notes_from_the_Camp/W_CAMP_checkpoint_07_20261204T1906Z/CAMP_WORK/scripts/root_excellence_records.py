#!/usr/bin/env python3
"""Root reader's explicitly authored excellence records."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1];R=P/'records'
def read(name):
 with (R/name).open() as f:return list(csv.reader(f,delimiter='\t'))
def write(name,rows):
 with (R/name).open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(rows)
def add(name,rows):
 z=read(name);keys={r[0] for r in rows}
 write(name,[z[0]]+[r for r in z[1:] if r[0] not in keys]+rows)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['The Stacks Project Authors. (2026). Excellent rings and G-ring permanence.',
 'Definitions15.51.1,15.48.1,10.105.3; entireSection15.53,especially15.53.2–6; full proof Proposition15.51.10.',
 'sec:excellence-bridge','https://stacks.math.columbia.edu/tag/07QS; https://stacks.math.columbia.edu/tag/07PV; definitions07GH,07P7,00NL; complete displayed proof pages read4December2026. Earlier 023F/07QS combined row split so this is the excellence work record.'],
['Ma,L.,McDonald,P.M.,R.G.,R.,andSchwede,K. (2026). The Briançon–Skoda theorem for pseudo-rational and Du Bois singularities and uniformity in excellent rings.',
 'Theorem2.2 pp5–8; Lemma3.9/Theorem3.12 pp9–10; Lemma5.1/Theorem5.3 pp17–21;Corollaries5.4/5.6 pp21–22.',
 'sec:excellence-bridge','https://doi.org/10.1017/fmp.2026.10035; all24publishedPDFpages read. SHA49514b533c429371798c07bc79bce4c1e6c7e269bfb045d765f9255dd8c6bf0b. Full source URL inFETCHED_SOURCES.tsv. Page21 image checked: Artin–Rees displayed M target is a genuine printed slip; intended N verified in author exposition.'],
['Asgharzadeh,M. (2026). Descent along flat composed with radicalization.',
 'Theorems1.2=4.2 and1.5; Lemma5.1,Propositions5.2/5.4/5.6 andExample5.8,pp10–15.',
 'sec:excellence-bridge','https://arxiv.org/pdf/2609.24577v3; all16pages read, SHA7969a21b66e60a54e50a64dab4a9188ee21b8413f2a2d61a9de50c95457dac7f. Only specified regularity results used; other coherence/F-singularity assertions not used.'],
['Huneke,C.,andRaicu,C. (2014). Introduction to uniformity in commutative algebra.',
 'Section3 pp13–15: uniformity distinction, conductor computation,Conjectures21–22,Theorems23–24 and test-element cancellation argument.',
 'sec:excellence-bridge','https://arxiv.org/pdf/1408.7098v1; pp13–17 read, including adjacent symbolic-power introduction; SHAe0af5933f8a914836e08717e0b96afab4c9a1ab09c1f68809ebb81c687d21570. Original1992article not obtained: Springer returned14page metadata/access PDF, not article. Main classical criteria are external inputs explicitly identified in2026 proof.']
])
add('FIELD_ROOT_ADDITIONS.tsv',[
['Asgharzadeh2026;arXiv2609.24577v3','2026-11-03','Unrefereed preprint; selected complete arguments checked',
 'Include mixed-characteristic counterexample and prime-rank positive theorem with precise quotient characteristic and rank-unit hypotheses',
 'sec:excellence-bridge','All16pages read; even/odd basis, cusp kernel, nilradical, trace retraction, normality and generic length-degree alternatives checked. Equal-characteristic-zero general question left open as in source.'],
['Ma–McDonald–R.G.–Schwede2026;doi10.1017/fmp.2026.10035','2026-07-15','Published after refereeing; complete article read',
 'Include uniformity theorem and full architecture of new coefficient argument',
 'sec:excellence-bridge','All24pages read. Theorem2.2 exact twisted complex and§5 regular hypercover/truncation/trace/denominator mechanism followed. Classical Gabber/Huneke/annihilator inputs identified as external. Printed Cor5.6 targetM tautological; corrected intendedN verified against original-author Section3.'],
['Isobe2026;arXiv2606.09016','2026-06-08','Preprint search lead; primary abstract retrieval failed',
 'Exclude from mathematical reliance; strict-closure finite-generation extension not needed for this chapter',
 'sec:excellence-bridge','Search metadata considered; no source proof read and no theorem asserted from it.'],
['Kimura2026;arXiv2610.29309','2026-10-21','Preprint search lead; primary abstract retrieval failed',
 'Exclude from mathematical reliance; Betti-growth and curvature developments beyond the chosen completion/excellence examples',
 'sec:excellence-bridge','Search metadata considered; no source proof read and no claim imported.'],
['Luo–Polstra2026;arXiv2611.25974','2026-11-19','Unrefereed preprint search lead',
 'Exclude from this bridge; effective symbolic-topology refinements are outside its formal-fibre and uniform-integral-closure scope',
 'sec:excellence-bridge','Title and abstract metadata considered; no proof read and no effective numerical bound used.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
['MaMcDonaldRGSchwede2026:Theorem5.3','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
 'All24pages read. BE2 exact on charts with a unit; twist exponentr+n−1; at mostd+1reduction generators; d+2hypercover truncation; trace on perfect proper direct images; one fixed alteration determinesc. External classical criteria kept explicit. Cor5.6imageconfirmsMtypo; intendedNchecked inHuneke–Raicu§3. No claim to reading unavailable1992proof.'],
['Asgharzadeh2026:Theorems1.2and1.5','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
 'Entire16pages read. Rank2mixed-characteristic example is finitefree; quotientchar2 is essential. Prime-rank proof uses normalized trace killingnilradical, normality fromretraction, genericrankef andfreemodule torsionfreeness. Fullchar0reduction retains two singular branches.']
])
z=read('IDEAS_ROOT.tsv')
for r in z[1:]:
 if r[0]=='W-R33':r[1]='119/200,219'
write('IDEAS_ROOT.tsv',z)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## Excellence bridge,4December2026\nRaw119200219French/English reread; actual rangecorrectedfromold201–202221–223. Stacks07QSfullsection and07PVfullproofread; definitions07GH07P700NLread. Asgharzadeh2609.24577v3all16pagesread, including all unused results; selectedregularity proof pp10–15reliedon. Ma–McDonald–R.G.–Schwede published2026full24pagesread, including all proofs; truncatedfirstoutput pp5–8rereaduntruncated. PDFp21imagechecked. PrinteduniformArtin–ReestargetMmustN; sourceLemma3.4proof also writesvanishingofwholeExt1whereonlyconnectingclassvanishingisjustified; validclassargumentusedifneeded, not blanketExtvanishing. Huneke–Raicu1408.7098v1pp13–17read; original1992Springerrequestreturned14pmetadata/accessPDF, renamedaccordingly, notclaimedarticle. MSRIauthorPDF503; arXivfallbacksuccessful. New uniformity proof retains namedGabber/Huneke/Zhou(orLyu/Kawasaki) externalinputs; no pretendrecursiveverificationofallclassicalinputs.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026,excellenceanduniformity\nQueries:excellent rings2026arxiv(recency45);Asgharzadeh Descent along flat composed with radicalization;Ma McDonald Rebecca Schwede Briançon Skoda uniformity excellent rings arxiv pdf;Huneke Uniform bounds Noetherian rings19923.4pdf; primaryauthorandpublisherlookups. IncludedNovember3Asgharzadeh andJuly15refereedMMRSafterfullreading. Isobe2606.09016,Kimura2610.29309,Luo–Polstra2611.25974consideredasleadsandexcludedwithindividualFIELDrows. Primary arXivabstractpagesforfirsttwofailed; no source theoremreliedupon. CambridgepublisherconfirmsacceptanceJune8publicationJuly15and24pagearticle.\n')
with (P/'WORK_LOG.md').open('a') as f:
 f.write('\n18:29UTC ownership update: after its remainingfourflat/arithmeticbridges,read_middle alsoownssec:topos-homotopy,sec:higher-ampleness,sec:homogeneous-vanishing,sec:higher-adeles. Root willnotduplicate these. All source/row auditsremain mandatory.\n')
print('Excellence records saved.')
