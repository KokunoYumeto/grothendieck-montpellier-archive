"""Cache already-read public primary sources; preserve manually stated read scopes."""
from pathlib import Path
import csv, hashlib, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

base=Path(__file__).resolve().parents[2]
cache=base/'WEB_SOURCES_MIDDLE'
cache.mkdir(exist_ok=True)
records=base/'CAMP_WORK'/'records'
sources=[
('IsarMathLib_UniformSpace.html','https://isarmathlib.org/UniformSpace_ZF.html','Definitions and half_size_symm proof script read; no formal execution.'),
('Sharifi_topology_ch02.html','https://www.math.ucla.edu/~sharifi/notes/topology-ch02.html','Product propositions2.2.1–6 and quotient propositions2.3.6–11 with proofs read; unrelated claims not used.'),
('Bell_stonecech.html','https://jordanbell.info/LaTeX/mathematics/stonecech/','Theorems7–10 and section6 definitions/proofs read; the invoked Gelfand representation proof is external, not contained here.'),
('Shalit_functional_calculus.html','https://oshalit.net.technion.ac.il/2014/01/02/advanced-analysis-notes-18-the-holomorphic-functional-calculus-i/','Whole195-line web page read, especially sections6–7 and Theorem8; introductory normalization slips not imported.'),
('Kuhlmann_approximation_types.pdf','https://www.valth.eu/at.pdf','Pages12–16 selected definitions and19–24 Lemmas3.10–3.12,Theorem3.13,Lemma3.15,Theorem3.16 proofs read; reducible-polynomial root gap in3.15 noted.'),
('Milne_CFT.pdf','https://www.jmilne.org/math/CourseNotes/CFT.pdf','Version4.03: I1 Theorem1.1/corollary1.2 proof and1.10–13; III1 pages97–101 unit norm and invariant arguments; III2 selected pages105–106; III3 Theorem3.1 proof page107. Not all296pages read.'),
('Kaplansky_1952_modules.pdf','https://scispace.com/pdf/modules-over-dedekind-rings-and-valuation-rings-5f2hjvdkub.pdf','Original paper scan: introduction327–328,preliminaries328–330,selected section4 proofs333–336,and entire section5 pages336–340 read.'),
('Schenzel_2609.25167v1.pdf','https://arxiv.org/pdf/2609.25167v1','Pages1–4 through Corollary2.7 read in full. Only Theorem2.5 and its hypotheses used; later false summand inference and completeness qualification explicitly excluded.'),
('Chernoff_Rasala_Waterhouse_1968.pdf','https://msp.org/pjm/1968/27-2/pjm-v27-n2-p03-s.pdf','Valued-field pages233–236 full proofs read; Lemma3 patching product repaired by product of complements.'),
('Burgisser_Kulkarni_Lerario_2026.pdf','https://link.springer.com/content/pdf/10.1007/s00029-025-01120-y.pdf','Section2.1.2 pages12–13 and full Proposition2.1.3 proof read. Equation2.1.5 all-Borel residue-count claim false; main theorem statement only.'),
('Bauer_2019_characteristic_classes.pdf','https://www.math.kth.se/math/GRU/2018.2019/char_class/characteristic-classes.pdf','Section4.4 definitions,Lemma4.4.2 sketch,and Proposition4.4.3 full printed proof,printed56–57,read; no whole-book claim.'),
('Conrad_subtransverse.pdf','https://math.stanford.edu/~conrad/diffgeomPage/handouts/subtransverse.pdf','Theorem1.2 and Corollary1.3 full proofs pages1–3; Theorem3.3 full proof pages6–7. Theorem3.5 not fully read.'),
('Meinrenken_2003_actions.pdf','https://www.math.toronto.edu/mein/teaching/LectureNotes/action.pdf','Lemma1.19 and Proposition1.20 full proofs pages9–10 read.'),
('Conrad_bundle_maps.pdf','https://math.stanford.edu/~conrad/diffgeomPage/handouts/Omodbundlehom.pdf','All four pages and402 web lines read, including Theorem2.1 and reconstruction of bundle maps from sheaf morphisms.'),
('Casselman_2020_Borel.pdf','https://personal.math.ubc.ca/~cass/research/pdf/Emile.pdf','Section1 pages1–3 entire elementary cutoff proof read; remaining11pages not used.'),
('Vojta_jets.pdf','https://math.berkeley.edu/~vojta/jets.pdf','Introduction and section1 definitions/proofs1.1–1.6,Lemma1.7,Corollary1.8,Remark1.10 pages1–5;Theorems2.1–2.2 pages6–7;Lemmas5.5,5.7 and Propositions5.6,5.8 pages15–16 read. Direction typo in5.6 not used.'),
('Milne_abelian_varieties.pdf','https://jmilne.org/math/xnotes/AVs.pdf','Corrected January2,2022 version: section5 pages7–8;section6 pages8–10 (external cube input not independently read);Theorem7.1 proof pages10–12;section8 pages12–14;section9 pages14–16;section10 initial proof/construction pages16–17. Source slips and external ample criterion recorded.'),
('Eriksson_Eriksson_coxeter.pdf','https://arxiv.org/pdf/1302.2842','All six pages and325 web lines read. Reliance confined to rotation/source-flip definitions and forest argument; external reduced-word dependencies of general theorem not checked.'),
('Kempf_instability_1976_transcription.pdf','https://arxiv.org/pdf/1807.02890','Family-authorized2018 transcription of the1976 manuscript: all main text pages1–10 read, especially Theorem6 optimum parabolic and Theorem7 perfect-field rationality; published1978 numbering may differ.'),
('Alper_2014_adequate_moduli.pdf','https://content.algebraicgeometry.nl/2014-4/2014-4-022.pdf','Section9.2 Lemma9.2.8 pages523–524,sections9.4–9.5 context,and section9.7 pages526–528 proofs read. Haboush and Seshadri external inputs not read in original form.'),
('Mumford_1976_Hilbert14.pdf','https://www.dam.brown.edu/people/mumford/alg_geom/papers/1976a--Hilbert14thHarvardScan.pdf','Printed431–435 visually read,including Reynolds finite generation and characteristic2 SL2 example; remaining pages not read.'),
('Elduque_Villa_graded_Skolem_Noether.pdf','https://arxiv.org/pdf/0704.3127','Introduction/definitions pages1–3 and section2.2 Proposition8 full proof,Remarks9–10 pages4–5,and part of Lemma11 read; not whole paper.'),
('Alper_Hall_HalpernLeistner_Rydh_pairs.pdf','https://www.cambridge.org/core/services/aop-cambridge-core/content/view/311BB8621B10BC3D1F3DF1231FF565FC/S2050509423000609a.pdf/artin-algebraization-for-pairs-with-applications-to-the-local-structure-of-stacks-and-ferrand-pushouts.pdf','AppendixA definitions and ExamplesA.1–A.2,printed23–24,read in full; main algebraization results not used.')
]
tags={
'00DM':'Entire displayed mathematics read; exterior-algebra conventions.',
'01CF':'Lemmas1–5 definitions/proofs read; finite locally free algebra.',
'00M9':'Through Lemma8 read; Tor base change and exact sequences.',
'090U':'Full Auslander–Buchsbaum proof read.',
'00O7':'Finite-free-resolution proof through its two cited lemmas read; not every dependency recursively checked.',
'00RM':'Selected basic differentials definitions and conormal/localization proofs read.',
'00TV':'Lemma10.140.5 regular/smooth separability proof read in full.',
'00IP':'Full Krull intersection Lemma10.51.4 proof read.',
'04GE':'Definitions and Lemmas10.153.2–3 full proofs through web line103 read.',
'08Z1':'Entire displayed mathematics,Matlis Lemmas1–8,read.',
'04HU':'Entire proof of enough points read.',
'01ZC':'Entire displayed inverse-limit finite-presentation proof read.',
'03PN':'Definitions and Lemmas4–10 as printed read; not all external dependencies.',
'04HX':'Entire displayed proof read.',
'0AVF':'Entire Baer criterion proof read.',
'0FJ9':'Determinant definitions and Lemmas1–5 proof sketches read and expanded independently; Lemma6 proof not used.',
'01RR':'Definitions and full Lemmas29.50.5 and29.50.7 proofs read.',
'01KH':'Lemmas26.21.1–7 full proofs through web line72 read; later portions not systematically read.',
'0BF9':'Lemmas39.9.6–9 full proofs read;10–11 statements also seen but not relied upon.',
'0BF4':'Entire main cube proof read; external triviality-locus lemmas not all read.',
'02KH':'Entire flat base-change proof read.',
'023Q':'Both fpqc descent proofs read,including ring equalizer and gluing.',
'04XV':'Entire proper monomorphism criterion proof read.',
'06PL':'Entire classifying-stack algebraicity/flatness proof,including necessity,read.',
'06PH':'Entire free flat locally finitely presented quotient proof read.',
'06FI':'Entire flat locally finitely presented groupoid quotient-stack proof read.',
'08J0':'Entire Hironaka opposite-blowup-order nonprojectivity proof read.'
}
sources += [(f'Stacks_{tag}.html',f'https://stacks.math.columbia.edu/tag/{tag}',scope) for tag,scope in tags.items()]
target=records/'FETCHED_SOURCES_MIDDLE.tsv'
with target.open(encoding='utf-8') as f:
    existing={r['source_file'] for r in csv.DictReader(f,delimiter='\t')}
def get(item):
    name,url,scope=item
    if name in existing:return (name,url,scope,None,'already recorded')
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req,timeout=18) as r:data=r.read()
        if name.endswith('.pdf') and not data.startswith(b'%PDF'):
            raise ValueError('Response was not a PDF; refusing to record as source PDF')
        (cache/name).write_bytes(data)
        return (name,url,scope,data,'saved')
    except Exception as e:return(name,url,scope,None,str(e))
attempts=records/'FETCH_ATTEMPTS_MIDDLE.tsv'
fresh=not attempts.exists()
with target.open('a',encoding='utf-8',newline='') as f, attempts.open('a',encoding='utf-8',newline='') as af:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');aw=csv.writer(af,delimiter='\t',lineterminator='\n')
    if fresh:aw.writerow(['date','source_file','url','outcome'])
    with ThreadPoolExecutor(max_workers=10) as ex:
        for fut in as_completed([ex.submit(get,x) for x in sources]):
            name,url,scope,data,outcome=fut.result()
            aw.writerow(['2026-12-04',name,url,outcome]);af.flush()
            if data is not None:
                w.writerow([name,url,hashlib.sha256(data).hexdigest(),len(data),scope]);f.flush()
            print(name+': '+outcome,flush=True)
