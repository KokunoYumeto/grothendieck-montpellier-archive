"""Author-entered source-use scope, merged without altering unrelated rows."""
from pathlib import Path
import csv
D=Path(__file__).resolve().parents[1]
R=D/'records_parts'
def read(name):
    with (R/name).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); return list(r.fieldnames),list(r)
def save(name,fields,rows):
    with (R/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)

data=[
('V2BurgheleaLashofI1974','Burghelea, D., & Lashof, R. (1974). The homotopy type of the space of diffeomorphisms. I. Transactions of the American Mathematical Society,196,1–36.',
 'Theorem1.1(c), p.8: comparison of PL and piecewise-differentiable maps through differentiable triangulation in the specified relative homotopy class; not an unrestricted Diff→PL comparison.',
 'https://www.researchgate.net/publication/259582790_The_homotopy_type_of_the_space_of_diffeomorphisms_I',
 'v3 independently read opening conventions, §1 definitions and entire printed proof reduction pp.5–10. Whitehead triangulation techniques are the named foundational input, not independently reread. Exact scope in audit/v2_by_v3/concordances_source_followup.md.',
 'classical published theorem with precise intermediate-space scope','sec:concordances',['V2-C03']),
('V2KuiperLashofI1966','Kuiper, N. H., & Lashof, R. K. (1966). Microbundles and bundles. I. Elementary theory. Inventiones Mathematicae,1,1–17.',
 'Pinch construction/Definition2.5, Lemma3 and §4: global extension agreeing with a given germ, with finite-parameter relative simplex-boundary correction.',
 'https://doi.org/10.1007/BF01389695',
 'v3 read pinch definition and full §4 proof pp.11–13, text348–574 of external_sources/classical_root/KuiperLashof1966I.txt. Successive outer changes preserve a fixed inner region; reflection/pinching close the outer end; the relative boundary correction uses Alexander extension.',
 'classical published germ-extension argument, operative proof read','sec:concordances',['V2-C04']),
('V2Hatcher1983','Hatcher, A. E. (1983). A proof of the Smale conjecture, Diff(S³)≃O(4). Annals of Mathematics,117(3),553–607.',
 'Sphere comparison and Appendix statements(3),(16); contractibility of Diff(D³ rel∂) and restriction-fibration deductions in the smooth/PL/TOP comparison.',
 'https://pi.math.cornell.edu/~hatcher/Papers/SmaleConjecture.pdf',
 'v3 read theorem/proof architecture pp.553–555 and complete Appendix pp.604–606, also visually inspecting all three Appendix pages. The full long primitive-sphere construction remains an imported classical proof. Operative mechanism and distinction are explicit in prose and source-followup memo.',
 'classical published theorem; complete Appendix reduction checked, core sphere theorem imported','sec:concordances',['V2-C05']),
('V2Cerf1961','Cerf, J. (1961). Topologie de certains espaces de plongements. Bulletin de la Société Mathématique de France,89,227–380.',
 'III§§3.2.1–3.2.2, Theorem8 and Corollary1: compact boundary-relative smooth/TOP three-manifold comparison, conditional there on the Smale conjecture subsequently supplied by Hatcher/Bamler–Kleiner.',
 'https://www.numdam.org/article/BSMF_1961__89__227_0.pdf',
 'v3 read pp.365–370, all theorem/corollary statements and the complete proof: density and local connectivity, Alexander contraction on a star-shaped ball, product cylinders, induction over regular decompositions. Smooth boundary condition is tangent to identity.',
 'classical published comparison; full operative proof read','sec:concordances',['V2-C05','V2-C06']),
('V2BamlerKleiner2019','Bamler, R. H., & Kleiner, B. (2019). Ricci flow and contractibility of spaces of metrics. arXiv:1909.08710v1.',
 'Theorem1.3 and §9 generalized spherical Smale consequence, including RP³; continuous singular Ricci-flow families/partial homotopies, relative deformation, round normalization, isometry-orbit fibration.',
 'https://arxiv.org/abs/1909.08710v1',
 'v3 read supplied psc-19.tex180–255,324–384,4690–4836: exact theorem, intro mechanism and full operative §9 reduction through contractibility and Smale conclusion. Analytic relative deformation and partial-homotopy machinery are imported, not claimed fully reread. Quotient-sphere wording in normalization is interpreted on the universal cover as the proof requires.',
 'primary author preprint for the exact RP³-inclusive result; distinct JAMS paper excludes RP³','sec:concordances',['V2-C06']),
('V2Waldhausen1968','Waldhausen, F. (1968). On irreducible3-manifolds which are sufficiently large. Annals of Mathematics,87(1),56–88.',
 'Theorem7.1: homotopic homeomorphisms in the stated irreducible sufficiently-large PL setting are isotopic; applied to the top map of T³.',
 'https://www.maths.gla.ac.uk/~mpowell/Waldhausen-Irreducible3ManifoldsSufficiently-1968.pdf',
 'v3 read PL conventions pp.56–57, full Proposition5.4/Corollary5.5 pp.75–77 and all four Theorem7.1 cases with Lemmas7.2–7.4 pp.80–85. Incompressible hierarchy normalizes successive surfaces/homotopies; final ball uses Alexander. Earlier surface/hierarchy foundations remain imported.',
 'classical published theorem; entire operative proof and hypotheses checked','sec:concordances',['V2-C01']),
('V2FreedmanQuinn1990','Freedman, M. H., & Quinn, F. (1990). Topology of4-manifolds. Princeton University Press.',
 'Theorem8.7A rank-four smoothing connectivity is used only with the GGHKP correction of the replacement criterion; good-group relative surgery/s-cobordism is a foundation of the selected Galvin/OPR arguments.',
 'https://webhomes.maths.ed.ac.uk/~v1ranick/papers/freedmanquinn.pdf',
 'Original book proof not independently reread here. v2 read the corrected GGHKP operative proof in §§2–5; v3 independently read all §§2–6, including the separate topological proof; Galvin/OPR selected surgery reductions were also fully read. The source-followup memo identifies the imported book foundations and the corrected rank-four route.',
 'classical foundation with a required modern correction; original-proof scope explicitly limited','sec:concordances',['V2-C04','V2-C05','V2-C11']),
('V2RichterGebertZiegler','Richter-Gebert, J., & Ziegler, G. M. (n.d.). Oriented matroids. Author handbook chapter.',
 'Projective rank-three topological representation and labelled cell equivalence; covector/cocircuit/chirotope translation; unsigned basis exchange plus three-term sign axiom.',
 'https://science-to-touch.com/Articles/jrg/21_OrientedMatroids.pdf',
 'Root read author §§7.1.4–7.2.3 pp.5–11, text223–489. General topological-representation proof remains an imported classical foundation. Exact URL/hash and bounded source scope in logs/ROOT_ADDITIONAL_SOURCE_READINGS.tsv; relative equivariant cell matching is proved in the book.',
 'classical primary exposition; exact operative axioms/representation statement read','sec:deployment',['V2-D26','V2-D27','V2-D28']),
('V2FelsnerWeil2001','Felsner, S., & Weil, H. (2001). Sweeps, arrangements and signotopes. Discrete Applied Mathematics,109(1–2),67–94.',
 'Marked Euclidean arrangement setup and Sweeping Lemma1 with ClaimsA–B: acyclicity and source-first fan sweep.',
 'https://page.math.tu-berlin.de/~felsner/Paper/sas-dam-rev.pdf',
 'Root read author version pp.2–5, text70–250, complete two-claim proof: a minimal directed cycle contradicts the arrangement order, then sources yield the successive empty fans. Source scope/hash recorded in logs/ROOT_ADDITIONAL_SOURCE_READINGS.tsv.',
 'classical published sweep theorem; complete operative proof read','sec:deployment',['V2-D24']),
('V2WelkerZieglerZivaljevic1999','Welker, V., Ziegler, G. M., & Živaljević, R. T. (1999). Homotopy colimits—comparison lemmas for combinatorial applications. Journal für die reine und angewandte Mathematik,509,117–149.',
 'Gluing Lemma2.4 for diagrams with the specified cofibration hypotheses; used in the marked puncture and band comparison.',
 'https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/041PREPRINT.pdf',
 'Root read author §2.3 pp.8–9, text333–395. The source states the exact lemma with earlier proof references; those earlier proofs remain imported. Book verifies the actual attaching cofibrations and full inverse-image/marking data rather than invoking an arbitrary pushout principle.',
 'classical published comparison statement; exact cofibration scope checked, earlier proof imported','sec:deployment',['V2-D25'])
]

lf,lit=read('v2_LITERATURE.tsv');ff,field=read('v2_FIELD.tsv');cf,checks=read('v2_CHECK_EVENTS.tsv')
lf_index={r['work']:i for i,r in enumerate(lit)}
ff_index={r['source']:i for i,r in enumerate(field)}
newids={}
for key,work,statement,url,scope,standing,section,units in data:
    lr=dict(work=work,statement_used=statement,section=section,where_read=url+'; '+scope)
    if work in lf_index: lit[lf_index[work]]=lr
    else: lf_index[work]=len(lit);lit.append(lr)
    fr=dict(source=key+'; '+url,date='classical/source date as cited; checked2026-12-04',
            standing=standing,decision='include with explicit imported-foundation and actual proof-reading scope',
            section_or_why=section,how_checked=scope)
    if fr['source'] in ff_index: field[ff_index[fr['source']]]=fr
    else: ff_index[fr['source']]=len(field);field.append(fr)
    newids[key]=('V2-L%02d'%(lf_index[work]+1),'V2-F%02d'%(ff_index[fr['source']]+1),units)
    event=dict(statement_id='L:'+key,date='2026-12-04',who='GPT-6 Astra Pro; independent reader v3 or root explicitly named in scope',type='primary-source dependency audit',outcome=statement+' '+scope)
    if event not in checks: checks.append(event)

# Official metadata now retrieved for the excluded Jordan lead; no theorem imported.
for row in field:
    if row['source'].startswith('arXiv:2604.26812'):
        row['date']='2026-04-29 v1; official landing checked2026-12-04'
        row['standing']='preprint by Apurva Mudgal; official arXiv metadata and abstract read'
        row['decision']='considered; exclude from theorem reliance because operative full proof is unexamined'
        row['how_checked']='v3 retrieved https://arxiv.org/abs/2604.26812 and read the official abstract/metadata; no full proof reading, priority claim or theorem import.'
save('v2_LITERATURE.tsv',lf,lit);save('v2_FIELD.tsv',ff,field);save('v2_CHECK_EVENTS.tsv',cf,checks)

of,outline=read('v2_OUTLINE.tsv')
for row in outline:
    for key,(lid,fid,units) in newids.items():
        if row['unit'] not in units: continue
        for column,value in [('literature_ids',lid),('field_ids',fid),('bibliography_keys',key)]:
            old=[] if row[column] in ('none','') else row[column].split(';')
            if value not in old: old.append(value)
            row[column]=';'.join(old)
save('v2_OUTLINE.tsv',of,outline)
print('Merged10 scoped source-use rows, preserved unrelated records, and refreshed the excluded Jordan lead.')
