"""Append actual checks at the eight new labels without admitting the chapter."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json

root=Path(__file__).resolve().parents[1]
receipt=root/'records/CH04_FIRST_SECTION_CHECK_EVENTS.json'
assert not receipt.exists()
table=root/'CHECK_EVENTS.tsv'; old=table.read_bytes()
csv.field_size_limit(10**8)
reader=csv.DictReader(io.StringIO(old.decode()),delimiter='\t')
fields=reader.fieldnames; rows=list(reader)
now=datetime.now(timezone.utc).isoformat()
who='TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; /root; no human verification'
labels=[
('thm:ch04-integral-lefschetz-algebra','B-LA:universal-ring','Integral bottom-threshold matrix units and distinct longest-block removal both checked on every formal string.'),
('cor:ch04-string-multiplicities','B-LA:universal-ring','Base change preserves all matrix units; precisely the blocks with nonzero multiplicity survive.'),
('ex:ch04-weighted-lowering-integral','B-LA:universal-ring','Modulo2 at length3 the weighted lowering is zero; the resulting single-generator algebra cannot contain the opposite matrix unit.'),
('prop:ch04-isogeny-inverse-denominator','B-PA:exponent;E:RESEARCH_SA06:C.4b','Kernel-pair faithfully flat descent identifies the exact denominator; primary components and multiplication degree give the exact prime support over arbitrary fields.'),
('ex:ch04-denominator-distinction','B-PA:exponent','Multiplication exponent equals its integer in every characteristic; a product distinguishes exponent2 from degree16; mu_p distinguishes scheme exponentp from point exponent1.'),
('prop:ch04-gysin-trace-remainder','WB-0001.009','Duality gives the precise shifted and twisted boundary surjection; cancellation leaves its actual kernel and the ordered middle tensor power, without semisimplicity.'),
('ex:ch04-affine-nonzero-kernel','WB-0001.009','The hyperbola in A2 has q-1 points and a one-dimensional boundary kernel of traceq; the formula reproduces the nonzero remainder.'),
('rem:ch04-empty-affine-hypersurface','WB-0001.009','The stipulated restriction range for empty Y forces the dual high-degree vanishing; the remaining middle term satisfies the same formula.')]
added=[]
def event(label,source,kind,outcome,record,phase):
    eid='CH04-FIRST-'+hashlib.sha256((label+'|'+kind+'|'+phase).encode()).hexdigest()[:20]
    assert not any(r['event_id']==eid for r in rows)
    added.append(dict(event_id=eid,statement_id=label,date=now,who=who,type=kind,
        outcome=outcome,record=record,provenance=phase,source_ids=source))
for label,source,outcome in labels:
    event(label,source,'targeted proof check',outcome,
          'records/CH04_S3_S4_S5_ROOT_COMPARISON.json; records/CH04_FIRST_SECTIONS_REGISTERED.json',
          'Root first derivation frozen before matching inherited proof, followed by full comparison and production proof check; no whole-chapter or novelty claim.')
for index in [0,3,5]:
    label,source,_=labels[index]
    event(label,source,'independent re-proof',
          'A separate same-model worker derived the complete exact statement from the standalone target, froze it before classical lookup, and then verified the cited inputs. Root read the entire frozen proof and compared it with its own derivation.',
          'records/derivations/ch04_integral_trace_clean_proof_frozen_2026-12-05.md; records/CH04_S3_S4_S5_ROOT_COMPARISON.json',
          'Independent statement-only reproof by the same model; this does not assert independent human or different-model verification.')
for index,scope in [(0,'207025 formal basis actions plus independent small-field word spans; weighted normalization deliberately fails.'),(3,'Six exact lattice examples and the mu_p group-scheme controls at four primes.'),(5,'Sixteen finite-field point-count cases and45 exact formal trace models; wrong twist, parity and omitted boundary-injection controls rejected.')]:
    label,source,_=labels[index]
    event(label,source,'computation or formal certificate',
          scope+' The complete worker program was read and rerun by root; normalized JSON output matches exactly. These finite controls supplement the universal proof.',
          'records/CH04_INTEGRAL_TRACE_ROOT_RERUN.json',
          'Definition-based independent computation with adverse controls; first tuple/list comparison failure retained and corrected only at JSON representation level.')
with table.open('a',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writerows(added)
new=table.read_bytes();assert new[:len(old)]==old
result={'utc':now,'events_before':len(rows),'events_added':len(added),'events_after':len(rows)+len(added),
        'old_sha256':hashlib.sha256(old).hexdigest(),'new_sha256':hashlib.sha256(new).hexdigest(),
        'original_prefix_unchanged':True,'labels':[x[0] for x in labels],
        'inventory_modified':False,'chapter4_admitted':False,'events':added}
with receipt.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({k:v for k,v in result.items() if k!='events'},indent=2))
