"""Retain actual CP26 gates and release the closed production snapshot."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import zipfile

ROOT=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
BASE=Path('/tmp/tome_checkpoint26_v29_20261206T2050Z')
RUNTIME=BASE/'runtime'
DEST=ROOT/'records/CHECKPOINT26_V29_ACTUAL_RUNTIME_20261206'
ARCHIVE=BASE/'TOME_II_B_checkpoint_26.zip'
ZIP_SHA='a232edcd585681b6235655b9ad437b6b98afd75d1fd7453d83b4c55467d42b31'
MANIFEST_SHA='21758b5eb6937f005f56b8cc1753801c8570a724666a28af26136572b5bb26c9'

def ident(p):
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return {'path':str(p),'bytes':p.stat().st_size,'sha256':h}

def main():
    started=dt.datetime.now(dt.timezone.utc).isoformat()
    assert not DEST.exists()
    ai=ident(ARCHIVE)
    assert ai['bytes']==534199749 and ai['sha256']==ZIP_SHA
    vp=RUNTIME/'verification.stdout';cp=BASE/'COLD_REPLAY_RESULT_R3.json'
    assert ident(vp)['sha256']=='80c81e32a8bcdba827e617e2c570d25c200a7fabf7d522702c488b5501328ac3'
    assert ident(cp)['sha256']=='1dd9111e55ad9580a0ef9edbfa051b1df8dc6fc8cc294840e868e10ca2e7e83d'
    verification=json.loads(vp.read_text());cold=json.loads(cp.read_text())
    for name in ('preparation','construction','verification','cold_retry3'):
        execution=json.loads((RUNTIME/(name+'.execution.json')).read_text())
        assert execution['returncode']==0
        for key in ('stdout','stderr'):
            expected=execution[key];actual=ident(Path(expected['path']))
            assert all(actual[k]==expected[k] for k in ('bytes','sha256'))
    for name in ('cold','cold_retry1','cold_retry2'):
        assert json.loads((RUNTIME/(name+'.execution.json')).read_text())['returncode']==-9
    for item in (verification,cold):
        assert item['sha256']==ZIP_SHA and item['manifest_sha256']==MANIFEST_SHA
    assert verification['independent_frozen_tree_comparison']['all_paths_sizes_sha256_and_modes']=='passed'
    assert verification['independent_supplied_source_exclusion']['nonempty_collisions']==0
    for key in ('canonical_manifest_fully_disk_replayed','current_provider_map_and_readback_match',
                'temporary_payloads_unlinked','archive_unchanged','no_full_tree_clone_created',
                'no_original_input_or_supplied_source_tree_read','private_virtual_encoding_closed'):
        assert cold[key] is True,key
    assert len(cold['readback_files'])==6892 and cold['directories']['directories']==417
    assert cold['alias_current_logical_files_fully_replayed']==124
    assert cold['copy_literal_current_logical_files_fully_replayed']==10
    assert len(cold['complete_stream_results'])==5
    for item in cold['complete_stream_results'].values():
        assert item['complete_xz_footer_and_eof'] and item['all_tar_bytes_accounted_for']
    monitor=[json.loads(line) for line in (RUNTIME/'cold_retry3.monitor.jsonl').read_text().splitlines()]
    assert monitor[-1]['child_returncode']==0 and monitor[-1]['child_max_rss_kib']==121504
    old=ROOT/'PACKAGE_MANIFEST.json'
    retained=ROOT/'records/history/CHECKPOINT26_CP25_BASELINE_V29_20261206/PACKAGE_MANIFEST_CHECKPOINT25.json'
    assert ident(old)['sha256']=='7494a53160e710f45f162f1532577bb674c6596b7294cf4ee60ab7ab8fc95305'
    assert old.read_bytes()==retained.read_bytes()
    with zipfile.ZipFile(ARCHIVE) as z:mb=z.read('TOME_II_B/PACKAGE_MANIFEST.json')
    assert hashlib.sha256(mb).hexdigest()==MANIFEST_SHA and json.loads(mb)['checkpoint']==26
    release=dt.datetime.now(dt.timezone.utc).isoformat()
    DEST.mkdir();copied=[]
    for p in sorted(RUNTIME.iterdir()):
        assert p.is_file() and not p.is_symlink()
        q=DEST/p.name;shutil.copy2(p,q)
        assert ident(p)['sha256']==ident(q)['sha256'];copied.append(ident(q))
    shutil.copy2(cp,DEST/cp.name);copied.append(ident(DEST/cp.name))
    failed=[]
    for base in (BASE/'cold_replay_fresh_root',BASE/'cold_replay_fresh_root_r1',
                 Path('/workspace/scratch/5bf771930fc0/cp26_cold_replay_r2')):
        rows=[]
        for p in sorted(base.rglob('*')):
            assert not p.is_symlink()
            row={'path':p.relative_to(base).as_posix(),'mode':stat.S_IMODE(p.stat().st_mode),
                 'kind':'directory' if p.is_dir() else 'file'}
            if p.is_file():
                row.update({k:ident(p)[k] for k in ('bytes','sha256')})
                q=DEST/'FAILED_COLD_PARTIALS'/base.name/row['path'];q.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(p,q);assert ident(q)['sha256']==row['sha256']
            rows.append(row)
        failed.append({'scratch_root':str(base),'unchanged_failed_tree_retained':True,'entries':rows})
    fp=DEST/'FAILED_COLD_SCRATCH_CENSUSES.json';fp.write_text(json.dumps(failed,indent=2)+'\n')
    tmp=ROOT/'.PACKAGE_MANIFEST.cp26_install.tmp'
    with tmp.open('xb') as f:f.write(mb);f.flush();os.fsync(f.fileno())
    os.chmod(tmp,stat.S_IMODE(old.stat().st_mode));os.replace(tmp,old)
    assert ident(old)['sha256']==MANIFEST_SHA
    record={'recording_started_utc':started,'freeze_released_utc':release,
      'recording_completed_utc':dt.datetime.now(dt.timezone.utc).isoformat(),
      'actual_cold_completed_utc':cold['completed_utc'],'archive':ai,'manifest_installed':ident(old),
      'prior_manifest_retained_exactly':ident(retained),'full_verification':ident(vp),
      'successful_cold_replay':ident(cp),'runtime_records_copied_exactly':copied,'failed_scratch_census':ident(fp),
      'failed_attempts':'Three signal-9 terminations with empty stderr retained; cause not established.',
      'successful_invocation':'Same exact helper/archive; 192 MiB address-space cap; fresh ext4 scratch; parent monitor recorded peak RSS121504 KiB.',
      'temporary_copies':'Eight disposable master staging copies removed after exact full-byte reconstruction from verified CP26 members; all recipes, hashes, code and receipts retained. No canonical/source/checkpoint/failed-replay file lost.',
      'source_relocation':'After cold PASS, the entire supplied source tree was copied and fully checked for bytes, modes, paths and symlink targets; the original path resolves to that exact copy. Actual complete before/after receipts retained. No uploaded archive or source information was lost.',
      'failed_release_source_write':'First apply_patch at21:12-21:13 failed to write the release source, leaving a zero-byte new file; no release or manifest update occurred. This exact source was subsequently written and executed.',
      'cold_scope':cold['scope'],
      'snapshot_scope':'These execution/source/save receipts postdate the closed CP26 snapshot and belong to the next checkpoint. No successful archive is changed.',
      'save_status':'Not yet inferred; actual durable save is a separate gate.',
      'mathematical_scope':'Packaging proves no mathematical result and admits no chapter.'}
    rp=DEST/'RELEASE_AND_CANONICAL_INSTALL.json';rp.write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
    for name in ('REPORT.md','PROGRESS_LEDGER.md'):
        with (ROOT/name).open('a') as f:
            f.write('\n\n### CP26 actual verification and freeze release — '+release+'\n\n')
            f.write('The 534,199,749-byte archive passed full independent frozen-tree and supplied-source verification at20:58:58 UTC, then complete archive-only disk replay at21:11:23 UTC. All6,892 logical readbacks,417 directory modes,124 immutable aliases and10 COPY/LITERAL reconstructions passed. Four physical streams and the exact regenerated CP25 stream reached complete tar/XZ EOF. Three preceding signal-9 attempts and their unchanged partial trees are recorded; no cause is inferred. The successful helper remained byte-identical and used a fresh ext4 root under a192 MiB address-space cap. This was bounded file-by-file replay, not simultaneous restoration or cache eviction. Exact actual receipts are in records/CHECKPOINT26_V29_ACTUAL_RUNTIME_20261206. The freeze is released. Durable save is recorded separately; this is not mathematical movement.\n')
    assert (ROOT/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
    print(json.dumps({'record':ident(rp),'manifest':ident(old),'copied_runtime_files':len(copied),'freeze_released_utc':release},indent=2))

if __name__=='__main__':main()
