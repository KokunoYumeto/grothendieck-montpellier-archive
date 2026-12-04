#!/usr/bin/env python3
"""Records of the root writer's completed nuclear-space readings."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1]
R=P/'records'
def add(name,rows):
    with (R/name).open() as f:z=list(csv.reader(f,delimiter='\t'))
    keys={r[0] for r in rows}
    with (R/name).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(z[0])
        w.writerows([r for r in z[1:] if r[0] not in keys]+rows)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['Grothendieck,A.(1954).Produits tensoriels topologiques et espaces nucléaires.SéminaireBourbaki2,exp69,193–200.',
 '§1 pp193–195 tensor norms and Theorem1; §2 Theorem3 p196 and Corollaries1–2 p197; Theorem6 p200 with bounded-neighbourhood hypothesis.',
 'sec:research-programme','https://www.numdam.org/item/SB_1951-1954__2__193_0.pdf; all9PDFpages read; original images of pp193,194,196,197,200 visually inspected. LectureDec1952, consulted reprint datedJune1957.'],
['Becnel,J.,&Sengupta,A.(2016).Nuclear Space Facts,Strange and Plain.Mathematics4(4),61.',
 '§§2.3–3 pp3–5; Facts13–14 p9; §8 pp17–18. Weighted Hilbert scale, bounded compactness and Hermite realization.',
 'sec:research-programme','https://mdpi-res.com/d_attachment/mathematics/mathematics-04-00061/article_deploy/mathematics-04-00061.pdf; all19pages read. p18 N+1 Hilbert–Schmidt typo not followed: inverse transition is the Hilbert–Schmidt map.'],
['Minlos,R.A.(1958).Continuation of a generalized random process to a completely additive measure.Dokl.Akad.NaukSSSR119(3),439–442.',
 'Theorem1,Lemmas1–4 and complete sphere/ellipsoid proof,pp440–442.',
 'sec:research-programme','https://www.mathnet.ru/eng/dan22863; full four-page Russian primary text retrieved and read through web PDF text. Direct file download returned HTML,not the PDF; screenshot retries redirected. No claim of original-image collation or PDF hash.'],
['Duru,H.,Kitover,A.,&Orhon,M.(2026,December1).Compact disjointness preserving operators in operator ideals:nuclearity,spectrum and trace.arXiv2612.02635v1.',
 'Corollaries6.2–6.3(a,b),pp15–16; Lemma6.1 and direct C(K) proof; definitions§2 pp3–6; reduction Lemmas3.2–3.3,4.1–4.2 and Theorem4.3(a,b),pp6–7,10–11.',
 'sec:research-programme','https://arxiv.org/pdf/2612.02635v1; pp1–7,10–13,15–16,23,29–30 read completely. Only C(K) norm formulas and compactness characterization used; no reliance on unread proof parts.']
])
add('FIELD_ROOT_ADDITIONS.tsv',[
['arXiv2612.02635v1','2026-12-01','Preprint; selected complete proofs read',
 'Include exact nuclear/integral norm and p-summing formulas in the C(K) cases; do not rely on the general ideal/spectral theorems',
 'sec:research-programme','Direct finite-rank trace lower bound and nuclear upper bound checked; p-summing lower finite tests and upper evaluation-measure estimate checked; diagonal1/n and1/(n(n+1)) examples calculated.'],
['Alpay–Cerejeiras–Jorgensen–Kaehler2026,doi10.1007/s13324-026-01190-x','2026-03-31','Published after refereeing; primary publisher abstract inspected',
 'Exclude separate Gaussian-mixture/Fock-space extension from reliance; the elementary nuclear-space bridge uses the original Minlos theorem',
 'sec:research-programme','Title,authors,date,Theorems3.2/4.3 and scope seen at publisher abstract; no proof reading claimed.'],
['Šiška2004MScThesis','2004-09-01','Thesis; selected proof exposition read',
 'Exclude as a proof authority; retain original Minlos1958 argument instead',
 'sec:research-programme','PDF1–3,7–15 read. Lemma2.1.2 reverses boundedness inference; final displayed proof falsely makes E* a countable union of finite-dimensional subspaces. Filename Siska_2007_Minlos.pdf and initial fetch citation are corrected here to2004.'],
['Kazhdan,QFT nuclear-space notes','Undated; inspected2026-12-04','Author lecture notes; statements only',
 'Exclude as proof authority; use original Grothendieck/Minlos sources',
 'sec:research-programme','All4pages read; no proofs supplied, so none credited as read.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
['ROOT:nuclear:tensor-and-Hilbert','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','used and rechecked in this run',
 'Raw197–200,215–220 reread in both languages. Original Grothendieck pp193,194,196,197,200 visually collated. Tensor norms N,sqrtN,1; diagonal factorization; Hilbert transition singular values; compactness tail estimate and dual union recalculated.'],
['ROOT:nuclear:Minlos','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
 'Minlos1958 full4page primary Russian text read. Sphere-cap averaging, mean squared ellipsoid support and uniform tightness mechanism followed. Explicit independent Gaussian sequence proves H_-p support for p>1/2 and failure of ell2 support. Direct PDF retrieval failed; no image collation claimed.'],
['ROOT:nuclear:Duru2026','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
 'Complete C(K) proofs atpp15–16 and needed bidual-band/finite-section arguments read. Trace dual test, disjoint Urysohn functions, no order-continuity hypothesis, and exact p-summing norm checked. Preprint status preserved. Other main claims not used.']
])
with (R/'IDEAS_ROOT.tsv').open() as f:z=list(csv.reader(f,delimiter='\t'))
for row in z[1:]:
    if row[0]=='W-R29':row[1]='119/197–200,215–220'
with (R/'IDEAS_ROOT.tsv').open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(z)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## Nuclear-space bridge,4December2026\nRaw119/197–200,215–220 and84/005,129,134-4/084 read in both available languages. Grothendieck1954Bourbaki complete9PDFpages read; five formula-bearing original pages193,194,196,197,200 visually checked after the first image output was lost to truncation. Becnel–Sengupta2016 all19pages read. Its p18 says N+1 is Hilbert–Schmidt; the weighted transition is its inverse. Its topology and compactness shorthand is replaced by the explicit seminorm/tail argument. Kazhdan4page statements read,not credited as proof. Šiška thesis actualdate2004,PDF1–3,7–15 read; invalid final finite-dimensional-union argument and earlier boundedness reversal excluded. Minlos1958 complete4page Russian primary text read via webPDF text; original direct URL returned7463byteHTML,SHAe31eb075a2daac92bd908f3a46a60c652502b9ac23dc56b23e36d305e95fb8f2,not the paper; another direct retry403 and screenshot retriesredirected. This hash is only the failed response. Duru etal2612.02635v1 pp1–7,10–13,15–16,23,29–30 completely read; selected Cor6.2–6.3(a,b) fullproof checked. Bytes540761,SHAaf33fd0ecb00db2fc9e3d452f5a44c94441fc7bef8736d5d55e8b6576ab35d5f.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026,nuclear spaces and latest operator theory\nQueries:nuclear space Hilbert Schmidt Schwartz Minlos proof PDF; site:arxiv nuclear spaces Minlos2026; Minlos generalized random processes extension of measures1959 497518pdf nuclear space; On links Schoenberg Rohlin2026; nuclear spaces nuclear operators Minlos2026November arxiv(recency45). Primary sources found Grothendieck Bourbaki,Minlos1958/1959,BecnelSengupta2016,Kazhdan notes and Šiška2004 thesis. Original1958 argument read;1959PDF retrievalredirected,not counted read. Current query found Duru–Kitover–Orhon2612.02635v1,posted1December; selected complete proof ranges read and norm theorem included. Alpay etal2026publisher abstract considered and excluded from reliance as a different Gaussian-mixture development. No claim that these searches exhaust all literature.\n')
print('Nuclear-space records saved.')
