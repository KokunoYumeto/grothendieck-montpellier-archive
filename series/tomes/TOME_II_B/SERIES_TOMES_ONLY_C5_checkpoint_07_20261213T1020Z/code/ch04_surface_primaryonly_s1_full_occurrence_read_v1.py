from pathlib import Path
import argparse, datetime, hashlib, json
ROOT=Path('/workspace/scratch/5bf771930fc0')
TOME=ROOT/'TOME_II_B'
FROZEN={
 'records/derivations/ch04_surface_primaryonly_picalb_initial_derivation_v1.md':'9750b566a0a77019ec3926c94b5a3d79c52f65a23c6e131775313f455194a55e',
 'records/derivations/ch04_surface_primaryonly_picalb_complete_derivation_v2.md':'c6837d0b69b726031248f555b09e8271be310e8250d9d3048509fa842a614a02',
 'records/derivations/ch04_surface_primaryonly_picalb_production_candidate_v1.tex':'c9dd29efd3971df0ba060b4eac6a1d7f11e08c64c4a43609f05665fbdd3a504f'
}
ALLOWED={
 'source/our_papers/public/2612.00004v3/the_divisor_tate_conjecture_on_simply_connected_surfaces.tex'
}
def digest(b):return hashlib.sha256(b).hexdigest()
for rel,expected in FROZEN.items():
 assert digest((TOME/rel).read_bytes())==expected, 'Prior frozen artifact unavailable or altered: '+rel
ap=argparse.ArgumentParser()
ap.add_argument('source')
ap.add_argument('first',type=int)
ap.add_argument('last',type=int)
args=ap.parse_args()
assert args.source in ALLOWED, 'Source outside the explicitly bounded audit whitelist'
src=ROOT/args.source
raw=src.read_bytes()
source_hash=digest(raw)
lines=raw.decode('utf-8').splitlines(keepends=True)
assert 1<=args.first<=args.last<=len(lines)
excerpt=''.join(lines[args.first-1:args.last])
cache=Path('/tmp/ch04_surface_primaryonly_sources/s1_full_occurrence_audit')
cache.mkdir(parents=True,exist_ok=True)
witness=cache/('paper_'+source_hash[:16]+'_'+str(args.first)+'_'+str(args.last)+'.tex')
witness.write_text(excerpt,encoding='utf-8')
assert witness.read_text(encoding='utf-8')==excerpt
receipt={
 'read_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'phase':'Explicitly postfreeze S1 inherited-occurrence audit',
 'source_relative_path':args.source,
 'source_sha256':source_hash,
 'source_bytes':len(raw),
 'source_total_lines':len(lines),
 'first_line':args.first,
 'last_line':args.last,
 'excerpt_sha256':digest(excerpt.encode('utf-8')),
 'external_witness_path':str(witness),
 'source_text_inside_TOME':False,
 'prior_C4b_frozen_objects_verified':FROZEN
}
log=TOME/'records/derivations/ch04_surface_primaryonly_s1_full_occurrence_reads_v1.jsonl'
with log.open('a',encoding='utf-8') as f:f.write(json.dumps(receipt,sort_keys=True)+'\n')
print(json.dumps(receipt,sort_keys=True))
for i,line in enumerate(lines[args.first-1:args.last],args.first):
 print(str(i)+': '+line,end='' if line.endswith('\n') else '\n')
