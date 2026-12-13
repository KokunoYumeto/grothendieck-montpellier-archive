from pathlib import Path
import datetime,hashlib,json
root=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
prefix='ch04_surface_primaryonly_picalb_'
out=root/'records/derivations/ch04_surface_primaryonly_picalb_packet_manifest_v1.json'
expected={
 'records/derivations/ch04_surface_primaryonly_picalb_initial_derivation_v1.md':'9750b566a0a77019ec3926c94b5a3d79c52f65a23c6e131775313f455194a55e',
 'records/derivations/ch04_surface_primaryonly_picalb_complete_derivation_v2.md':'c6837d0b69b726031248f555b09e8271be310e8250d9d3048509fa842a614a02',
 'records/derivations/ch04_surface_primaryonly_picalb_source_ledger_v1.json':'fa0da014e2d690af6876d6d7ae64055a4be9bd4dd58701e72ce2a32a46852948',
 'records/derivations/ch04_surface_primaryonly_picalb_production_candidate_v1.tex':'c9dd29efd3971df0ba060b4eac6a1d7f11e08c64c4a43609f05665fbdd3a504f',
 'records/derivations/ch04_surface_primaryonly_picalb_production_candidate_v2.tex':'1f71baf37e749d4a52be97a2ce60156f8c6289e2edc95a6c113e8818e33df149'
}
def digest(b):return hashlib.sha256(b).hexdigest()
for rel,want in expected.items():assert digest((root/rel).read_bytes())==want,rel
paths=sorted(p for parent in (root/'records/derivations',root/'code') for p in parent.glob(prefix+'*') if p.is_file() and p!=out)
assert paths
rows=[]
for p in paths:
 assert p.suffix.lower() not in {'.pdf','.png','.jpg','.jpeg','.html'},str(p)
 raw=p.read_bytes()
 rows.append({'path':str(p.relative_to(root)),'bytes':len(raw),'sha256':digest(raw)})
if out.exists():
 manifest=json.loads(out.read_text())
 assert manifest['files']==rows,'Frozen manifest no longer matches file set'
else:
 manifest={
  'manifest_created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
  'scope':'Independent Picard–Albanese proof, exact source/exposure ledger, complete public TeX candidates, and separate review/correction receipts.',
  'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
  'no_human_check_claimed':True,
  'memory_freezes':{
   'initial_v1':'2026-12-06 04:49:52 UTC',
   'complete_v2':'2026-12-06 05:06:38 UTC',
   'public_candidate_v1':'2026-12-06 05:28:31 UTC',
   'public_candidate_v2':'2026-12-06 05:44:09 UTC'
  },
  'physical_times':'Recorded separately by the actual persistence receipts; no memory timestamp is substituted for physical writing.',
  'core_expected_hashes':expected,
  'root_review':'Full initial proof, complete source-verified proof, and public v1 candidate read in bounded messages and accepted mathematically; no raw-file reread or human check claimed.',
  'public_candidate_v2_changes':'Only equation label/eqref and explicit prime wording; v1 is preserved.',
  'compiled':False,
  'shared_production_files_modified':False,
  'provisional_bibliography_keys':['CH04picalbMilneAV2022','CH04picalbMilneJV2021','CH04picalbMilneLEC2013','CH04picalbSGA4Half','CH04picalbEGAII'],
  'confirmed_existing_bibliography_keys':['BCE-ACMVRegular2023','BCE-SGA2','CH03-BlochSGA6Core1971'],
  'source_storage':'Raw primary PDFs, text extractions and bounded source witnesses remain outside TOME. Packet files are authored derivations, code, metadata and receipts.',
  'new_inherited_S1_audit':'Separately authorized after both complete C4b proof and candidate freezes; not part of the independent C4b derivation.',
  'files':rows,
  'file_count':len(rows),
  'total_bytes':sum(r['bytes'] for r in rows),
  'all_file_bytes_and_file_set_verified':True
 }
 out.write_text(json.dumps(manifest,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
check=json.loads(out.read_text())
assert check['files']==rows
fresh=sorted(str(p.relative_to(root)) for parent in (root/'records/derivations',root/'code') for p in parent.glob(prefix+'*') if p.is_file() and p!=out)
assert fresh==[r['path'] for r in rows]
for r in rows:assert digest((root/r['path']).read_bytes())==r['sha256']
print(json.dumps({'manifest':str(out),'sha256':digest(out.read_bytes()),'file_count':len(rows),'total_bytes':sum(r['bytes'] for r in rows),'manifest_created_utc':check['manifest_created_utc'],'verified_now_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'verified':True},sort_keys=True))
