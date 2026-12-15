"""Bind six opened primary versions without copying their PDFs into the deliverable."""
from pathlib import Path
import datetime,hashlib,json
import fitz
R=Path(__file__).resolve().parents[1]
W=R.parent
rows=[
 ('CH04quatAlesker2003',W/'primary_quaternionic_20261206/Alesker_math0104209v6.pdf','https://arxiv.org/pdf/math/0104209v6','Theorem1.1.15 and Corollary1.1.16, p.13. Classical positive mixed-discriminant inequalities.'),
 ('CH04quatVerbitsky2009',W/'primary_quaternionic_20261206/Verbitsky_08083218v4.pdf','https://arxiv.org/pdf/0808.3218v4','Theorems6.2–6.3, pp.17–19. Isotypic Hodge pairings only; no identification with the ordinary primitive kernel is attributed to this source.'),
 ('CH04quatHarveyLawson2010',W/'primary_quaternionic_20261206/Harvey_Lawson_09125220v2.pdf','https://arxiv.org/pdf/0912.5220v2','Propositions2.20–2.21 and Corollary2.22, pp.16–17. Interior derivative cones. Nonzero closed-direction extension is our stated approximation inference.'),
 ('CH04quatCattani2008',W/'primary_quaternionic_20261206/Cattani_07071352v2.pdf','https://arxiv.org/pdf/0707.1352v2','Theorem3.2 pp.8–9, Theorems4.2 and4.4 pp.11–12. Theorem4.4 has the source range m+2<=k; the terminal cases use the separate AHL image theorem.'),
 ('CH04quatAminiHuhLarson2026',Path('/tmp/tome_ch04_primary_quaternionic_20261206/Amini_Huh_Larson_251102026v2.pdf'),'https://arxiv.org/pdf/2511.02026v2','Corollary1.11 p.6; Section3.4.1 pp.22–26, Theorem3.10 p.23; Lemma4.5 p.30; Sections4.3–4.4 pp.31–32. Already-polarized image and central quotients, with parity/Hermitian interface checked in our own derivations.'),
 ('CH04quatOwnPositiveForms2026',Path('/tmp/tome_ch04_primary_quaternionic_20261206/Own_Positive_Forms_261103124v7.pdf'),'https://arxiv.org/pdf/2611.03124v7','Section5 pp.22–27. Our own positive-form paper; rank-deformation motivation, not external independent corroboration. AppendixA pp.38–39 was also opened later and concerns a distinct geometric counterexample.')
]
out=[]
for key,p,url,used in rows:
    b=p.read_bytes();assert b.startswith(b'%PDF')
    doc=fitz.open(p)
    out.append({'identifier':key,'url':url,'external_pdf_path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'pdf_pages':len(doc),'pages_used_and_scope':used,'copy_in_deliverable':False})
receipt={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'authorship':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B; no human verification','sources':out,'fresh_download_actual_utc':[{'identifier':'CH04quatAminiHuhLarson2026','started':'2026-12-06T20:02:57.210917+00:00','completed':'2026-12-06T20:03:02.898495+00:00'},{'identifier':'CH04quatOwnPositiveForms2026','started':'2026-12-06T20:03:02.899273+00:00','completed':'2026-12-06T20:03:06.348462+00:00'}],'download_code_provenance':'The exact previously executed inline Python source was preserved afterward as code/ch04_fetch_primary_quaternionic_v1_20261206.py; its later filesystem creation is not its execution time.','fresh_opened_primary_refs':{'abstracts':['turn522889468view0','turn522889468view1','turn522889468view2','turn522889468view3','turn643396177view0','turn643396177view1'],'AHL_PDF':'turn122953541view0','own_PDF':'turn122953541view1','own_Appendix_A':['turn601505187view0','turn601505187view1']},'own_Appendix_A_exposure':'Root read the geometric AppendixA before any new derivation of that example. It uses a rank-four projective bundle over P4 with volume b^3(35a^4-735a^2b^2+2725b^4), and is distinct from the binary apolar quintic. No clean reproof, geometric admission or new inventory coverage is claimed from this reading.'}
p=R/'records/CH04_QUATERNIONIC_SIX_PRIMARY_IDENTITIES_20261206.json'
with p.open('x') as f:json.dump(receipt,f,indent=2,ensure_ascii=False);f.write('\n')
print(json.dumps({'record':str(p),'sources':out},indent=2))
