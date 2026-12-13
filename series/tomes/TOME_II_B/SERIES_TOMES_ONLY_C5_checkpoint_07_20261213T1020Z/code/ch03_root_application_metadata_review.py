"""Freeze root's bounded review of the un-applied Chapter3 V1 metadata."""
from pathlib import Path
from datetime import datetime, timezone
import csv,json,hashlib
root=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=root/'records/CH03_SCOPED_APPLICATION_CURRENT_METADATA_CORRECTIONS.tsv'
assert sha(p)=='96753853cd9302fbb37eba506f7caedb676e6a1cb46609338b0554e8de1acc2a'
rows=list(csv.DictReader(p.open(),delimiter='\t'))
assert len(rows)==182 and len({r['row_id'] for r in rows})==97
am=[json.loads(s) for s in (root/'records/CH03_SCOPED_APPLICATION_AMENDMENTS.jsonl').read_text().splitlines()]
documentary=[{**a['before_record'],**a['set']} for a in am if a['before_record']['printed_label']=='not printed' and not a['set'].get('printed_label')]
assert len(documentary)==14
receipt={
 'created_utc':datetime.now(timezone.utc).isoformat(),
 'reviewer':'/root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human review',
 'manifest_reviewed_sha256':'3e17cc73ffd5c5490287264faa254dc3f67af6fac0eabd5f1c5ec8ac1372ca2e',
 'metadata_annex_sha256':sha(p),'fields_reviewed':182,'rows_reviewed':97,
 'read_method':'All182 exact before/after differences were displayed in two untruncated bounded batches. All unchanged text in those differences was not reread; prior full frozen-scope reviews remain separately recorded. Full final Voisin attribution, incidence reason/status, graded-covariant status and exterior-transition status were then read independently. The initial oversized dump was truncated and was not counted as a complete read.',
 'accepted_corrections':['F003 requires actual field-rational marked points; it is not a scheme marking for a general degree-one Chow class.','Known and project-owned attributions are separated: EGL nested result, Voisin qualification/NOY replacement, Fulton–Harris inputs versus added explicit calculations, and bounded Knudsen–Mumford inputs.','Four global surface statements remain project-owned OPEN proposals.','Incidence finite computation and separately proved fixed-exterior, pointwise and rational-quadratic extensions retain distinct hypotheses.','Stale preparation-only wording is removed from current mathematical statuses without erasing frozen historical proposals.','The two Demailly atomic locators are corrected to norm VI(5.1)p300 and volume VI(4.2)p296; root had reopened the actual pages in the preceding receipt.'],
 'documentary_rows_reviewed':[r['row_id'] for r in documentary],
 'documentary_read_scope':'All14 complete current reasons were read in bounded batches, together with their exact row identities and retained literal not printed label. They are statement-specific editorial/documentary obligations, not omitted mathematical results.',
 'secondary_joins_reviewed':['IDX-02218','IDX-05404','IDX-03059','IDX-03060'],
 'chapter1_existing_placements_reviewed':['IDX-07923','ADD-952c685b03622ba6'],
 'code_review':'Root read final lines96–218 after the earlier1–95 review, and read the complete independent audit; no further concrete transaction blocker was found.',
 'safe_apply_program_sha256':sha(root/'code/apply_ch03_scoped_packet.py'),
 'application_authorized':False,
 'remaining_concrete_blocker':'Independent exact144-row event audit found missing TOME_II_B in all who fields and143 internal/prose statement_id values instead of printed labels. V1 must not be applied. An immutable V2 correction and semantic mapping review are required; these metadata conclusions may be reused only for fields preserved in V2.',
 'new_mathematical_check_event_claimed':False
}
out=root/'records/CH03_ROOT_APPLICATION_METADATA_REVIEW.json'
with out.open('x') as f:json.dump(receipt,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'receipt':str(out),'sha256':sha(out),'fields':len(rows),'documentary':len(documentary),'application_authorized':False},indent=2))
