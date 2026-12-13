#!/usr/bin/env python3
"""Root integration of the sealed arithmetic section; no chapter admission."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
P = A / 'records/C5_workers/a_fresh/f61/monograph_proposal'
R = A / 'records/C5_root/f61'
IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

manifest = P / 'MONOGRAPH_PROPOSAL_SEAL.json'
assert sha(manifest) == '5581929d529b98e3ce178da38017a6f0adfffe73ee5bb1e5f858d4fbc13f2a8f'
m = json.loads(manifest.read_text())
assert all(sha(P/n) == v['sha256'] for n,v in m['files'].items())
fragment = (P/'ORDER_NINE_SECTION_PROPOSAL.tex').read_text()
assert sha(P/'ORDER_NINE_SECTION_PROPOSAL.tex') == '1a7dcac1bee23a2c1e17ac089d004bc8d87f75baca0b1c926f31e3870521b3af'
chapter = A/'chapters/01_arithmetic_quotient.tex'
bib = A/'TOME_references.bib'
receipt = R/'FIRST_SECTION_INTEGRATION.json'
assert not any(p.exists() for p in (chapter,bib,receipt))
chapter.parent.mkdir(exist_ok=True)
intro = r"""\chapter{Arithmetic quotients}
\label{ch:arithmetic-quotients}

The multiplier of the profinite Grothendieck--Teichm\"uller group controls
its action on peripheral elements.  Certain finite covers retain
additional integral information about the conjugating parameter.
In the calculation below, that information produces a primitive for a
specific continuous cohomology class.

The two statements considered in
Theorems~\ref{thm:aq-f61-order-nine} and~\ref{thm:aq-f61-inflation}
occur in our earlier work
\cite[\S\S2--4]{C5AOrderNine2026}.
We give their complete proofs with an explicit peripheral normalization.
Schreier's open-subgroup method, as presented by Ribes and
Ribes--Steinberg, turns the cycle identities into integer constraints.
The Lochak--Schneps braid action supplies the peripheral-power rule.
Six integer certificates and a determinant calculation then yield the
continuous primitive on the full group.

"""
chapter.write_text(intro+fragment)
bibtext = (P/'ORDER_NINE_HUMAN_REFERENCES.bib').read_text()
bibtext = '% Verified at the bounded locators in LITERATURE.tsv and the reading receipts.\n'+bibtext
bibtext += r"""
% Received AI source. Exact statement history compared; not a human provenance.
@unpublished{C5AOrderNine2026,
  author = {{GPT-6 Astra (OpenAI), ChatGPT Pro mode}},
  title = {The Order-Nine Congruence and the Specific Full-{GT} Odd Lift},
  year = {2026},
  month = dec,
  note = {4 December 2026, Sections 2--4. Unpublished mathematical record.
    The historical statements and their acceptance are retained; the present
    proof fixes the peripheral normalization and constructs the primitive directly}
}
"""
bib.write_text(bibtext)
pre = A/'preamble.tex'
before = sha(pre)
text = pre.read_text()
assert r'\usepackage{longtable,array}' not in text
text = text.replace(r'\usepackage{amsmath,amssymb,amsthm}',
                    '\\usepackage{amsmath,amssymb,amsthm}\n\\usepackage{longtable,array}')
pre.write_text(text)
now = datetime.now(timezone.utc).isoformat()
obj = dict(identity=IDENTITY,integrated_at_utc=now,
    proposal_manifest=str(manifest),proposal_manifest_sha256=sha(manifest),
    actual_root_reading='All 867 final section lines read in three bounded displays; complete bibliography, editorial handoff, preview, abstract proposal, all 141 bridge-program lines and its result, all eleven provenance proposal rows, statement proposal and exposure/reading receipts read.',
    mathematical_review='Root accepts the displayed four proofs at their stated scopes, after the earlier frozen proof review; the additional normalization bridge is consistent with the complete root derivation. Nonwriter review of this final redaction remains a separate required event.',
    canonical_source=str(chapter),canonical_source_sha256=sha(chapter),
    fragment_unchanged=True,chapter_opening_added=True,
    bibliography=str(bib),bibliography_sha256=sha(bib),
    prior_AI_statement_credit='The exact earlier title, date and exposed Pro-mode identity were checked in the source archive. Source qualification and historical calibration limits remain in the comparison records.',
    preamble_before_sha256=before,preamble_after_sha256=sha(pre),
    source_integration=True,inventory_or_provenance_status_promotion=False,
    mathematical_progress_credit_pending_binding=True,
    chapter_complete=False,chapter_admitted=False,
    compilation_performed=False,actual_pdf_views=0,
    whole_tome_read_or_referee_claimed=False)
receipt.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'receipt':str(receipt),'sha256':sha(receipt),
                  'source_sha256':sha(chapter),'integrated_at_utc':now}))
