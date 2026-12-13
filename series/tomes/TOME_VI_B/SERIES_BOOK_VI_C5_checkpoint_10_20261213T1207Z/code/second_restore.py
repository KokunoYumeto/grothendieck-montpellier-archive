from pathlib import Path
import shutil,hashlib,json,datetime,zipfile
H=Path('/tmp/SERIES_BOOK_VI');D=H/'second_recovery';B=H/'deliverables/SERIES_BOOK_VI/TOME_VI_B';R=B/'records'
a=D/'root'
for i in ['rigid','relations','second_recovery']:(R/i).mkdir(exist_ok=True)
for n,o in zip(['formal15','local15','bd14','union15','other15'],['02_formal','03_local','01_arbitrary','04_union','05_larger']):
 shutil.copyfile(a/(n+'.tex'),R/'relations'/(o+'.tex'))
for n,k in [(10,10),(11,11),(12,12)]:shutil.copyfile(a/('rigid%d.tex'%n),R/'height'/('%02d_rigid.tex'%k))
(R/'height/06_rigid.tex').write_text((a/'rigid1.tex').read_text()+(a/'rigid2.tex').read_text())
for n,o in [('relv1','integrate_relations'),('ri','integrate_rigid'),('f15','recovered_height'),('p15a','post_relations'),('l15','relations_links'),('s15a','relations_sheets'),('temp15_1','rigid_links'),('temp15_2','rigid_sheets'),('temp15_3','sync_literature_metadata'),('review10p','review10_original_plan'),('post14notes','post14notes'),('post14a','post14a'),('cp14disk','build_checkpoint14'),('h15s','restore_scans')]:
 shutil.copyfile(a/(n+'.py'),B/'code'/(o+'.py'))
for n in ['13','14']:shutil.copyfile(D/('SERIES_BOOK_VI_checkpoint_'+n+'_out.md'),R/'second_recovery'/('SERIES_BOOK_VI_checkpoint_'+n+'_out.md'))
(R/'MAIN_QUESTION_GATES_REVIEW_10.md').write_text((a/'r10g.md').read_text().replace('For the complete row states, including every idea','For all original row states reconstructed from dated records, including every idea'))
scope=dict(R=R/'relations')
p=(a/'relv1.py').read_text()
exec(p[p.index('def piece(n):'):p.index('passages=rows')],scope)
(R/'relations/recovered_body.tex').write_text(scope['body'])
for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
 with p.open('a') as h:h.write("""
## Reviews 09 and 10 — reconstructed 2026-12-10 12:55:55 UTC

Review 09 was run at 11:46 UTC. The CP13 inventory and the review 08 snapshot differ at 48 original statuses; 197 decisions. The interruption prevented running the scheduled 12:46 UTC review on the original tree. At 12:55:55 UTC the restored 4,623 index identifiers were checked against ENTRIES_TOME, with all 75 ideas. Review 10 records the historical changes since review 09, using the CP14 outgoing message for 54 and the relations script for 20. The pre-interruption state is 271 decided, one open and 4,351 pending, plus 75 pending ideas. See records/PROGRESS_REVIEW_10_ROW_STATES.tsv and records/MAIN_QUESTION_GATES_REVIEW_10.md in Tome B. No new chapter or smaller gate is credited. Zero consecutive reviews without movement. Next scheduled review 13:46:07 UTC. Continue B. Restoration of those 74 decisions cannot count again.
""")
p=B/'OPEN_DECISIONS.md'
with p.open('a') as h:h.write("""
## Second loss of the workspace — 10 December 2026

The environment returned without the working tree at about 12:46 UTC. The last confirmed full archive was 13, restored from the user's Drive; the hash was exactly 914d7453c9c52e690f503a5d5e5d27be9cd512c55969070bf029bd57be6ea578 and all 3,258 members passed CRC. The CP14 ZIP prepared at 12:24 UTC had not been confirmed saved: its Drive writes returned internal errors and the other destination refused it for quota. Its outgoing text survived. A fresh check found no CP14 ZIP on Drive. The two PDFs previously built after it were lost. The CP13 PDFs are authoritative until recompilation. We compare the recovered decisions with the originals before returning them to the live inventory; records/PROGRESS_REVIEW_10_ROW_STATES.tsv describes the last historical state, not the status of restoration. The Drive mirror of the prompt is 112,911 bytes, unlike the older size 112,297 in MANIFEST.tsv. We used the 112,911-byte text corresponding to the original upload. Tome B source ZIP agrees exactly with its manifest. The last telegram list was empty at about 12:54 UTC.
""")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
(R/'second_recovery/INPUT_CHECK.json').write_text(json.dumps([dict(name=p.name,size=p.stat().st_size,sha256=sha(p)) for p in H.iterdir() if p.is_file()],ensure_ascii=False,indent=2)+'\n')
print(sha(R/'relations/recovered_body.tex'))

