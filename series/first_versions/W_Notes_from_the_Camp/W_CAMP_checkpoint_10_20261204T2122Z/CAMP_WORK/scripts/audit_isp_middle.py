"""Append manually decided nonauthor audit of the coauthored ISP contribution."""
import csv,hashlib
from middle_independent_audit import rows,BASE
rows(
 ['LITERATURE_ROOT.tsv','Claude2026ISP','sec:functional-ideals','REPAIRED','Complete22064-byte primary paper independently read; raw1/019,027 paired for limited contextual bridge','03_functional_ideals.tex subsec:invariant-subspace-2026 complete','The block algebra, multiplier construction, Reach compactness, Split24Ltau, adaptive tail and branching contradiction check. This audit covers the coauthored modern contribution, not the other chapter subsections.','Added ||t||+tau≤1, exact Reach thresholds and explicit binomial/root construction; clarified polynomial span.'],
 ['FIELD_ROOT.tsv','Anthropic2612.00240v1','sec:functional-ideals','PASS','Primary Hexagon metadata; complete paper, README, Statement.lean, Solution.lean, Minimal/Main.lean and DEVIATIONS.md directly read','Entire ISP contribution including final formalization scope','The source theorem is exactly a bounded complex-linear operator on ell² with no nonzero proper closed invariant complex subspace. The paper proves a contraction. Published formal checks remain attributed reports; no local Lean build or independent-kernel replay is claimed.','No status change; mathematical hypotheses made explicit.'])
with (BASE/'records/FETCHED_SOURCES_MIDDLE.tsv').open('a',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    for name in ['README.md','Statement.lean','DEVIATIONS.md','Solution.lean','Minimal/Main.lean']:
        p=BASE.parent/'WEB_SOURCES_MIDDLE'/('ISP_'+name.replace('/','_'));b=p.read_bytes()
        w.writerow([str(p.relative_to(BASE.parent)),'https://raw.githubusercontent.com/anthropics/formal-math/main/isp-hilbert-spaces/'+name,hashlib.sha256(b).hexdigest(),len(b),'Entire file independently read for public statement, assembly or declared proof-route comparison; no local formal rebuild.'])
    p=BASE/'literature_cache/Anthropic_2026_ISP_paper.tex';b=p.read_bytes()
    w.writerow(['CAMP_WORK/literature_cache/Anthropic_2026_ISP_paper.tex','https://raw.githubusercontent.com/anthropics/formal-math/main/isp-hilbert-spaces/paper.tex',hashlib.sha256(b).hexdigest(),len(b),'Entire explanatory source independently read and all internal proof steps checked during nonauthor audit.'])
with (BASE/'records/CHECK_EVENTS_MIDDLE.tsv').open('a',newline='') as f:
    csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['ISP2026:Theorem1.1','2026-12-04','GPT-6 Astra Pro; middle nonauthor auditor; inherited effort','Independent complete explanatory proof and formal-statement comparison','PASS with local exposition precision repairs. Complete finite lemmas and limit proof checked; full public Statement/Solution/Main and deviations read. No full Lean compilation or kernel replay. Detailed audit in ISP_INDEPENDENT_MIDDLE.md.'])
