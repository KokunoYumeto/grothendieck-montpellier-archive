"""Record exact root review of the final placement scopes and input identities."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json

R=Path(__file__).resolve().parents[1]
out=R/'records/CH03_ROOT_FOLLOWON_AND_KNOWN_IDENTITY_REVIEW.json';assert not out.exists()
files=['records/CH03_GLOBAL_PENDING_FOLLOWON_FORMAL_PROPOSALS.tsv',
 'records/CH03_GLOBAL_PENDING_FOLLOWON_CLAUSE_PROPOSALS.tsv',
 'records/CH03_GLOBAL_PENDING_FOLLOWON_REPORT.md',
 'records/CH03_POST14_KNOWN_MATCHES_RECEIPT.json']
pdf=R.parent/'tmp_sources/ch03_demailly2012.pdf'
d={'created_utc':datetime.now(timezone.utc).isoformat(),
 'actor':'/root; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed',
 'human_checked':False,
 'review_scope':'All19 formal statement/status/scope/proof-destination cores, all31 global/local clause/status/retention cores, complete follow-on report, and all43 known-input assembly components read in bounded complete outputs. Repeated original-record JSON not newly reread. The prior26-scope root review supplies the detailed hypothesis/source limits.',
 'files':{p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in files},
 'formal_decision':'Accept the exact4 OPEN global proposals and15 retained local declarations; the nested-Hilbert input is known, with its source convention/correction retained. Global coefficient/nonvanishing and motivic subclaims remain attached to the OPEN argument, not independently promoted.',
 'identity_decision':'Accept31 candidate input/assertion/correction rows,11 exact reuses and one proof-subclaim destination, subject to the two exact locator repairs below. Preserve bundled antecedent rows and their historical checks. New inventory rows do not imply novelty or new source-opening events.',
 'locator_corrections':[
  {'atom':'CP14-ATOMIC:demailly-exterior-norm','frozen_wrong_locator':'VI(4.2), p.296','correct_locator':'VI(5.1), p.300','actual_statement':'The squared norm is the sum of squared coefficients in the orthonormal exterior basis.'},
  {'atom':'CP14-ATOMIC:demailly-kahler-volume','frozen_wrong_locator':'VI(5.1), p.300','correct_locator':'VI(4.2), p.296','actual_statement':'dV=omega^n/n!.'}
 ],
 'fresh_primary_recheck':{'source':'Demailly, Complex Analytic and Differential Geometry,21June2012 author version',
  'url':'https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf',
  'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
  'actual_pdf_pages_text_reread':[296,297,300,301],
  'no_new_full_book_audit':True},
 'ownership_limits':['Guletskii Case1 is a challenged assertion, not an accepted known theorem.',
  'The FGA correction is the published correction, not a new project finding.',
  'Similarity invariance in Varesco does not cover arbitrary nonsimilar forms.',
  'The finite spin cover is etale over the stack; the coarse cover has only the stated finite-surjective conclusion.',
  'The Demailly formulas support the short printed two-form calculation; no general Hodge–Riemann theorem is attributed to those formulas.'],
 'application':'Root accepts these bounded scopes and corrected identities for the concrete packet. Exact master payload, compiled backlinks and final source/build hashes remain separate checks.',
 'masters_modified':False,'chapter_admitted':False}
out.write_text(json.dumps(d,indent=2)+'\n')
print(json.dumps({'path':str(out.relative_to(R)),'sha256':hashlib.sha256(out.read_bytes()).hexdigest()},indent=2))
