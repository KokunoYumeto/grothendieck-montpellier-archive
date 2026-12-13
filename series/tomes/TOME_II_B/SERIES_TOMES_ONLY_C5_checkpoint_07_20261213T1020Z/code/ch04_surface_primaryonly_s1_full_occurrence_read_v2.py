from pathlib import Path
import argparse, base64, datetime, hashlib, json
ROOT=Path('/workspace/scratch/5bf771930fc0')
TOME=ROOT/'TOME_II_B'
FROZEN={
 'records/derivations/ch04_surface_primaryonly_picalb_initial_derivation_v1.md':'9750b566a0a77019ec3926c94b5a3d79c52f65a23c6e131775313f455194a55e',
 'records/derivations/ch04_surface_primaryonly_picalb_complete_derivation_v2.md':'c6837d0b69b726031248f555b09e8271be310e8250d9d3048509fa842a614a02',
 'records/derivations/ch04_surface_primaryonly_picalb_production_candidate_v1.tex':'c9dd29efd3971df0ba060b4eac6a1d7f11e08c64c4a43609f05665fbdd3a504f'
}
ALLOWED=json.loads(base64.b64decode('eyJzb3VyY2Uvb3VyX3BhcGVycy9wdWJsaWMvMjYxMi4wMDAwNHYzL3RoZV9kaXZpc29yX3RhdGVfY29uamVjdHVyZV9vbl9zaW1wbHlfY29ubmVjdGVkX3N1cmZhY2VzLnRleCI6WzEsMTA4OV0sInNvdXJjZV91cGRhdGVzL1RPTUVfSUlfQl9pbl8wMDEvZXh0cmFjdGVkL3dvcmsvYm9vay9iX2xlZnNjaGV0el9hbGdlYnJhcy50ZXgiOls2ODIsOTYzXSwiVE9NRV9JSV9CL3JlY29yZHMvZGVyaXZhdGlvbnMvY2gwNF90YXRlX3N1cmZhY2Vfc291cmNlX2luZm9ybWVkX3Byb29mXzIwMjYtMTItMDUubWQiOlsxLDMyMF0sIlRPTUVfSUlfQi9yZWNvcmRzL2Rlcml2YXRpb25zL2NoMDRfdGF0ZV9zdXJmYWNlX3ByZWZlcnJlZF9zb3VyY2VfYWRkZW5kdW1fMjAyNi0xMi0wNS5tZCI6WzEsNDVdLCJUT01FX0lJX0IvcmVjb3Jkcy9kZXJpdmF0aW9ucy9jaDA0X3N1cmZhY2Vfc2Vjb25kX2NsZWFuX2ZpbmFsX3N1Ym1pc3Npb25fMjAyNi0xMi0wNi5tZCI6WzEsODFdLCJUT01FX0lJX0IvcmVjb3Jkcy9kZXJpdmF0aW9ucy9jaDA0X3N1cmZhY2VfcHJpbWFyeW9ubHlfY29tcGxldGVfZGVyaXZhdGlvbl92Mi5tZCI6WzEsMTAwMDAwXSwiVE9NRV9JSV9CL2NoYXB0ZXJzLzA0X3N1cmZhY2VfcmVkdWN0aW9uLnRleCI6WzEsMTAwMDAwXSwiVE9NRV9JSV9CL2NvZGUvY2gwNF9zdXJmYWNlX3ByaW1hcnlvbmx5X2hpbGJlcnRfYWx0ZXJuYXRpdmVfcG9zdGZyZWV6ZS50ZXgiOlsxLDEwMDAwMF0sIlRPTUVfSUlfQi9jb2RlL2NoMDRfc3VyZmFjZV9wcmltYXJ5b25seV9nZW9tZXRyaWNfdGF0ZV9wb3N0ZnJlZXplLnRleCI6WzEsMTAwMDAwXX0='))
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
lo,hi=ALLOWED[args.source]
assert lo<=args.first<=args.last<=hi, 'Read interval outside authorized source scope'
excerpt=''.join(lines[args.first-1:args.last])
cache=Path('/tmp/ch04_surface_primaryonly_sources/s1_full_occurrence_audit')
cache.mkdir(parents=True,exist_ok=True)
witness=cache/('source_'+src.stem+'_'+source_hash[:16]+'_'+str(args.first)+'_'+str(args.last)+'.tex')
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
log=TOME/'records/derivations/ch04_surface_primaryonly_s1_full_occurrence_reads_v2.jsonl'
with log.open('a',encoding='utf-8') as f:f.write(json.dumps(receipt,sort_keys=True)+'\n')
print(json.dumps(receipt,sort_keys=True))
for i,line in enumerate(lines[args.first-1:args.last],args.first):
 print(str(i)+': '+line,end='' if line.endswith('\n') else '\n')
