#!/usr/bin/env python3
"""At the 45-minute boundary, freeze and stream a full C4 overlay checkpoint.

GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C4, TOME_VI_B.
The verified complete C3 archive supplies sparse historical members; current
files override those members. This never zips only the sparse live extraction,
never nests an earlier ZIP, and never reads a whole archive into memory.
"""
import argparse,csv,datetime,hashlib,io,json,os,re,shutil,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
WORK=ROOT.parent
BASE=WORK/'restore_download/SERIES_BOOK_VI_C3_checkpoint_12.zip'
BASE_SHA='fc4e583099328eb50bb39893f8c6511db968c375cad6b481f0e5f26d59322b82'
LIMIT=95*1024*1024
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C4, TOME_VI_B'
CHECKPOINT_NUMBER=None
PRIOR_SAVED_MEDIA={}
PRIOR_CP02_MEDIA={}
PRIOR_CP03_MEDIA={}
PRIOR_CP05_MEDIA={}
PRIOR_CP06_MEDIA={}
PRIOR_CP07_MEDIA={}
PRIOR_CP08_MEDIA={}
P4_MUTABLE=False
def now():return datetime.datetime.now(datetime.timezone.utc)
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def measure():
    d=shutil.disk_usage(ROOT);mem={}
    for line in Path('/proc/meminfo').read_text().splitlines():
        k,v=line.split(':',1)
        if k in ['MemTotal','MemAvailable','SwapTotal','SwapFree']:mem[k]=v.strip()
    c=Path('/sys/fs/cgroup/memory.max')
    return {'at_utc':now().isoformat(),'disk':{'total':d.total,'used':d.used,'free':d.free},'memory':mem,'cgroup_memory_max':c.read_text().strip() if c.exists() else None}
def exclusion(rel,promoted=False):
    bits=Path(rel).parts;ext=Path(rel).suffix.lower()
    if rel in PRIOR_CP08_MEDIA:
        return ('Failed P10 media preserved after actual failed-page review in complete SERIES_BOOK_VI_C4_checkpoint_08, '
          'archive SHA256 af3c42203bb98f793e87fd9d30d07fbecbceb415097d7444f87c571de6fca14c; member SHA256 '
          +PRIOR_CP08_MEDIA[rel]+'. Exact-member CRC/hash, complete transport verification and saved remote '
          'locators are retained in C4_MEDIA_RETENTION/CP08_P10. All309 P10 nonmedia files remain. '
          'All P11 media remain in checkpoint09 because its completed review/promotion followed checkpoint08freeze; '
          'P12/P12_R1 and accepted root media are unaffected.')
    if rel in PRIOR_CP07_MEDIA:
        return ('Superseded P9 media preserved after completed review in SERIES_BOOK_VI_C4_checkpoint_07, '
          'archive SHA256 40a86bf971269a81ea2d8178ade716e5a5b8bd5e7b5cfe1e1ff076f2cf8506f8; member SHA256 '
          +PRIOR_CP07_MEDIA[rel]+'. Full exact-member CRC/hash and verified remote locators are retained in '
          'C4_MEDIA_RETENTION/CP07_P9. All377 P9 nonmedia files remain. Omission is gated on accepted P11 '
          'promotion; P10/P11 and accepted root media are unaffected.')
    if rel in PRIOR_CP06_MEDIA:
        return ('Superseded P8 and P8_R1 media preserved after completed reviews in SERIES_BOOK_VI_C4_checkpoint_06, '
          'archive SHA256 454ad6561a47dbcc8946e1dec94a027cec41cab9cb371f7b72280793ee0b72eb; member SHA256 '
          +PRIOR_CP06_MEDIA[rel]+'. Full exact-member CRC/hash and remote locators are retained in '
          'C4_MEDIA_RETENTION/CP06_P8_P8R1. All nonmedia receipts remain. Accepted P9 media '
          'first enter checkpoint07 and are not omitted by this rule.')
    if rel in PRIOR_CP05_MEDIA:
        return ('Superseded P7 media preserved after completed review in SERIES_BOOK_VI_C4_checkpoint_05, '
          'archive SHA256 ebd571564de98f89987a8d9eb1d8df82bb3069c057ffc8275634a48b306b760d; member SHA256 '
          +PRIOR_CP05_MEDIA[rel]+'. Full exact-member CRC/hash and remote locators are retained in '
          'C4_MEDIA_RETENTION/CP05_P7. All nonmedia receipts remain. P8 failed and P8_R1 accepted media '
          'first enter checkpoint06 and are not omitted by this rule.')
    if rel in PRIOR_CP03_MEDIA:
        return ('Superseded P4/P5 media preserved after completed review in SERIES_BOOK_VI_C4_checkpoint_03, '
          'archive SHA256 a195ddc39295b7c4f17f80f44cfb8e0c2d9a7295dd99510b362f4d2440afcadf; member SHA256 '
          +PRIOR_CP03_MEDIA[rel]+'. Full exact-member CRC/hash and remote locators are retained in '
          'C4_MEDIA_RETENTION/CP03_P4_P5. All nonmedia receipts remain. P5 is omitted only after a later accepted promotion.')
    if rel in PRIOR_CP02_MEDIA:
        return ('Superseded P2/P3 build/review media already preserved after their completed review in '
          'SERIES_BOOK_VI_C4_checkpoint_02, archive SHA256 '
          '758525f55ae643ce50a731deb0a951d088996e530a3c500906fb9f5e0d6ca4eb; '
          'member SHA256 '+PRIOR_CP02_MEDIA[rel]+'. Full member paths/hashes, CRC checks and remote '
          'locators retained in C4_PRODUCTION05/CP02_P2_P3_MEDIA_RETENTION and C4_CHECKPOINT_02. '
          'All nonmedia build, visual-review, proof and source receipts remain included. '
          'P4 review media first enter checkpoint03 and are not omitted by this rule.')
    if P4_MUTABLE and (rel.startswith('TOME_VI_B/records/C4_PRODUCTION04/build/') or rel in ['TOME_VI_B/records/C4_PRODUCTION04/BUILD_AUDIT.json','TOME_VI_B/records/C4_PRODUCTION04/BUILD_STATE.json','TOME_VI_B/records/C4_PRODUCTION04/PAUSE_STATE.json'] or rel in [
        'TOME_VI_B/records/C4_PRODUCTION04/source/TOME_WITH_HIS_TEXT.archive-links.tsv',
        'TOME_VI_B/records/C4_PRODUCTION04/source/TOME_WITH_HIS_TEXT.archive-scales.tsv']):
        return ('P4 compiler had not acknowledged a coherent pause at snapshot start. '
          'Mutable in-flight outputs are omitted; exact243-file frozen source and immutable completed '
          'ordinary PDF/log/aux/toc/out/bbl/fls with hashes are retained under C4_PRODUCTION04/CHECKPOINT02_COMPLETED. '
          'The reader build is reproducible and is not an accepted PDF.')
    if rel in PRIOR_SAVED_MEDIA:
        return ('Superseded P1 build/review media already preserved in SERIES_BOOK_VI_C4_checkpoint_01, '
          'archive SHA256 fe197ca327bd4a4fcbbe1d33268fd8c27fcac7f0104dae50818b63991974829d; '
          'member SHA256 '+PRIOR_SAVED_MEDIA[rel]+'. Full path/hash and remote part locators retained in '
          'C4_PRODUCTION04/CP01_P1_MEDIA_RETENTION. P2/P3 review media are retained in checkpoint02.')
    if CHECKPOINT_NUMBER==1 and (rel.startswith('TOME_VI_B/records/C4_PRODUCTION02/build/') or rel=='TOME_VI_B/records/C4_PRODUCTION02/BUILD_AUDIT.json'):
        return 'In-flight compiler outputs are mutable and not accepted deliverables. Exact frozen sources and 37 immutable completed ordinary-edition outputs/pass logs are retained under C4_PRODUCTION02/CHECKPOINT01_COMPLETED; build-state receipt records reader in progress.'
    if CHECKPOINT_NUMBER==1 and rel in ['TOME_VI_B/records/C4_PRODUCTION02/source/TOME_WITH_HIS_TEXT.archive-links.tsv','TOME_VI_B/records/C4_PRODUCTION02/source/TOME_WITH_HIS_TEXT.archive-scales.tsv']:
        return 'Mutable generated reader-style output, outside the 240-file frozen input manifest; regenerated by the preserved build.'
    if '__pycache__' in bits or ext=='.pyc':return 'Regenerable interpreter cache.'
    if ext=='.zip' or '.zip.part' in Path(rel).name:return 'Earlier or input archive; never nest checkpoint ZIPs.'
    if '/GENERATED/runtime/' in '/'+rel or '/tex_runtime/' in '/'+rel or '/runtime/' in '/'+rel:
        return 'External runtime/dependencies, not own work; restore from recorded dependency metadata.'
    if promoted and '/records/C3_PRODUCTION10/' in '/'+rel and Path(rel).name.startswith('TOME') and ext in ['.png','.jpg','.jpeg','.pdf']:
        return 'Superseded P10 main-review media preserved in verified complete C3 checkpoint12, SHA256 '+BASE_SHA+'. Exact review receipts retained.'
    return None
class Parts(io.RawIOBase):
    def __init__(self,dest,name):self.dest=dest;self.name=name;self.fd=None;self.pos=0;self.whole=hashlib.sha256();self.parts=[]
    def writable(self):return True
    def seekable(self):return False
    def tell(self):return self.pos
    def finish_part(self):
        if self.fd:
            size=self.fd.tell();self.fd.flush();os.fsync(self.fd.fileno());self.fd.close()
            self.parts.append({'name':self.path.name,'bytes':size,'sha256':self.digest.hexdigest()});self.fd=None
    def write(self,data):
        length=len(data);view=memoryview(data)
        while view:
            if self.fd is None:
                self.path=self.dest/(self.name+'.zip.part'+str(len(self.parts)+1).zfill(3));self.fd=self.path.open('xb');self.digest=hashlib.sha256()
            block=view[:LIMIT-self.fd.tell()];self.fd.write(block);self.digest.update(block);self.whole.update(block);self.pos+=len(block);view=view[len(block):]
            if self.fd.tell()==LIMIT:self.finish_part()
        return length
class Joined(io.RawIOBase):
    def __init__(self,paths,size):self.files=[p.open('rb') for p in paths];self.size=size;self.pos=0
    def readable(self):return True
    def seekable(self):return True
    def tell(self):return self.pos
    def seek(self,n,whence=0):self.pos=n+(0 if whence==0 else self.pos if whence==1 else self.size);return self.pos
    def readinto(self,b):
        if self.pos>=self.size:return 0
        i,o=divmod(self.pos,LIMIT);f=self.files[i];f.seek(o);n=f.readinto(b);self.pos+=n;return n
    def close(self):
        for f in self.files:f.close()
        super().close()
def main():
    global CHECKPOINT_NUMBER,PRIOR_SAVED_MEDIA,PRIOR_CP02_MEDIA,PRIOR_CP03_MEDIA,PRIOR_CP05_MEDIA,P4_MUTABLE
    ap=argparse.ArgumentParser();ap.add_argument('number',type=int);args=ap.parse_args()
    CHECKPOINT_NUMBER=args.number
    if args.number>=2:
        retained=ROOT/'TOME_VI_B/records/C4_PRODUCTION04/CP01_P1_MEDIA_RETENTION/CP01_RETAINED_P1_MEDIA.tsv'
        with retained.open(newline='') as f:
            for row in csv.DictReader(f,delimiter='\t'):
                assert row['matches_current_local']=='True'
                assert sha(ROOT/row['path'])==row['sha256']
                PRIOR_SAVED_MEDIA[row['path']]=row['sha256']
        assert len(PRIOR_SAVED_MEDIA)==11
    if args.number>=3:
        retained=ROOT/'TOME_VI_B/records/C4_PRODUCTION05/CP02_P2_P3_MEDIA_RETENTION/CP02_RETAINED_P2_P3_MEDIA.tsv'
        with retained.open(newline='') as f:
            for row in csv.DictReader(f,delimiter='\t'):
                assert row['matches_current_local']==row['matches_archive']==row['matches_snapshot']=='True'
                assert row['archive_crc_verified']=='True'
                assert row['archive_sha256']=='758525f55ae643ce50a731deb0a951d088996e530a3c500906fb9f5e0d6ca4eb'
                assert row['sha256']==row['snapshot_sha256']==row['archive_member_sha256']==sha(ROOT/row['path'])
                assert row['archive_member']=='SERIES_BOOK_VI_C4/'+row['path']
                PRIOR_CP02_MEDIA[row['path']]=row['sha256']
        assert len(PRIOR_CP02_MEDIA)==189
    if args.number>=4:
        later=any(int(re.fullmatch(r'C4_PRODUCTION(\d+)(?:_R\d+)?',p.parent.name).group(1))>5 for p in (ROOT/'TOME_VI_B/records').glob('C4_PRODUCTION*/PROMOTION.json'))
        retained=ROOT/'TOME_VI_B/records/C4_MEDIA_RETENTION/CP03_P4_P5/CP03_RETAINED_P4_P5_MEDIA.tsv'
        assert sha(retained)=='c3c946f38a35dc09c859ca92ce8dff08997b2ba303d02be549951c5cc0095819'
        with retained.open(newline='') as f:
            for row in csv.DictReader(f,delimiter='\t'):
                assert row['matches_current_local']==row['matches_archive']==row['matches_snapshot']==row['archive_crc_verified']=='True'
                assert row['archive_sha256']=='a195ddc39295b7c4f17f80f44cfb8e0c2d9a7295dd99510b362f4d2440afcadf'
                assert row['sha256']==row['snapshot_sha256']==row['archive_member_sha256']==sha(ROOT/row['path'])
                if row['production']=='C4_PRODUCTION04' or later:
                    PRIOR_CP03_MEDIA[row['path']]=row['sha256']
        assert len(PRIOR_CP03_MEDIA)==(112 if later else 69)
    if args.number>=6:
        promotion=ROOT/'TOME_VI_B/records/C4_PRODUCTION08_R1/PROMOTION.json'
        assert json.loads(promotion.read_text())['accepted']
        retained=ROOT/'TOME_VI_B/records/C4_MEDIA_RETENTION/CP05_P7/CP05_RETAINED_P7_MEDIA.tsv'
        assert sha(retained)=='89bb295cd7339b410890de3092a67fd1f3005c5a9b93a9310044f437ee682e43'
        with retained.open(newline='') as f:
            for row in csv.DictReader(f,delimiter='\t'):
                assert row['production']=='C4_PRODUCTION07'
                assert row['matches_current_local']==row['matches_archive']==row['matches_snapshot']==row['archive_crc_verified']=='True'
                assert row['archive_sha256']=='ebd571564de98f89987a8d9eb1d8df82bb3069c057ffc8275634a48b306b760d'
                assert row['archive_member']=='SERIES_BOOK_VI_C4/'+row['path']
                assert row['sha256']==row['snapshot_sha256']==row['archive_member_sha256']==sha(ROOT/row['path'])
                PRIOR_CP05_MEDIA[row['path']]=row['sha256']
        assert len(PRIOR_CP05_MEDIA)==47
    if args.number>=7:
        promotion=ROOT/'TOME_VI_B/records/C4_PRODUCTION09/PROMOTION.json'
        assert json.loads(promotion.read_text())['accepted']
        retained=ROOT/'TOME_VI_B/records/C4_MEDIA_RETENTION/CP06_P8_P8R1/CP06_RETAINED_P8_P8R1_MEDIA.tsv'
        assert sha(retained)=='d6eff031110274c1a40f4ca0ce2c597c764859ead0ecb9dd92ce41c554e73a84'
        with retained.open(newline='') as f:
            for row in csv.DictReader(f,delimiter='\t'):
                assert row['production'] in ['C4_PRODUCTION08','C4_PRODUCTION08_R1']
                assert row['matches_current_local']==row['matches_archive']==row['matches_snapshot']==row['archive_crc_verified']=='True'
                assert row['archive_sha256']=='454ad6561a47dbcc8946e1dec94a027cec41cab9cb371f7b72280793ee0b72eb'
                assert row['archive_member']=='SERIES_BOOK_VI_C4/'+row['path']
                assert row['sha256']==row['snapshot_sha256']==row['archive_member_sha256']==sha(ROOT/row['path'])
                PRIOR_CP06_MEDIA[row['path']]=row['sha256']
        assert len(PRIOR_CP06_MEDIA)==62
    if args.number>=8:
        promotion=ROOT/'TOME_VI_B/records/C4_PRODUCTION11/PROMOTION.json'
        accepted=json.loads(promotion.read_text())
        assert accepted['accepted'] and accepted['matches_current_typesetting_inputs']
        retention=ROOT/'TOME_VI_B/records/C4_MEDIA_RETENTION/CP07_P9'
        assert sha(retention/'RECEIPT.json')=='76fca1b917b0b8fb8b1c7d96be59066f414738d8c2a461f5817caf53b604dfcc'
        assert json.loads((retention/'RECEIPT.json').read_text())['status']=='PASS'
        retained=retention/'CP07_RETAINED_P9_MEDIA.tsv'
        assert sha(retained)=='2f319807104dd06bffa9b559450c4a6d2bf8c1f5cc7f9fd1355dbfd42b25fe0e'
        with retained.open(newline='') as f:
            for row in csv.DictReader(f,delimiter='\t'):
                assert row['production']=='C4_PRODUCTION09'
                assert row['matches_current_local']==row['matches_archive']==row['matches_snapshot']==row['archive_crc_verified']=='True'
                assert row['archive_sha256']=='40a86bf971269a81ea2d8178ade716e5a5b8bd5e7b5cfe1e1ff076f2cf8506f8'
                assert row['archive_member']=='SERIES_BOOK_VI_C4/'+row['path']
                assert Path(row['path']).suffix.lower() in ['.pdf','.png','.jpg','.jpeg','.gif','.webp']
                assert row['sha256']==row['snapshot_sha256']==row['archive_member_sha256']==sha(ROOT/row['path'])
                PRIOR_CP07_MEDIA[row['path']]=row['sha256']
        assert len(PRIOR_CP07_MEDIA)==50
        nonmedia=retention/'CP07_P9_NONMEDIA_MUST_RETAIN.tsv'
        assert sha(nonmedia)=='8f167026cee3805409db501b9301102f455630b9a4d5f14a51c4a49224b81671'
        with nonmedia.open(newline='') as f:
            preserved=list(csv.DictReader(f,delimiter='\t'))
        assert len(preserved)==377
        for row in preserved:
            assert row['path'] not in PRIOR_CP07_MEDIA and exclusion(row['path'],True) is None
            assert sha(ROOT/row['path'])==row['sha256']
    if args.number>=9:
        retention=ROOT/'TOME_VI_B/records/C4_MEDIA_RETENTION/CP08_P10'
        assert sha(retention/'RECEIPT.json')=='55d2997f6dbc9043acfaf7cbff879a47190e135c9546233f72263514e3d36bf1'
        assert json.loads((retention/'RECEIPT.json').read_text())['status']=='PASS'
        completion=ROOT/'TOME_VI_B/records/C4_CHECKPOINT_08/COMPLETE.json'
        assert sha(completion)=='110e3d671728ef3955c4bbdd1ce505578e14a9038ff49ba0f58588a1b0529224'
        assert json.loads(completion.read_text())['status']=='PASS'
        retained=retention/'CP08_RETAINED_P10_MEDIA.tsv'
        assert sha(retained)=='0f65aa06af19923047e7e53903021469e89a510514ba654f38762196362fdf53'
        with retained.open(newline='') as f:
            for row in csv.DictReader(f,delimiter='\t'):
                assert row['production']=='C4_PRODUCTION10'
                assert row['path'].startswith('TOME_VI_B/records/C4_PRODUCTION10/')
                assert row['matches_current_local']==row['matches_archive']==row['matches_snapshot']==row['archive_crc_verified']=='True'
                assert row['archive_sha256']=='af3c42203bb98f793e87fd9d30d07fbecbceb415097d7444f87c571de6fca14c'
                assert row['archive_member']=='SERIES_BOOK_VI_C4/'+row['path']
                assert Path(row['path']).suffix.lower() in ['.pdf','.png','.jpg','.jpeg','.gif','.webp']
                assert row['sha256']==row['snapshot_sha256']==row['archive_member_sha256']==sha(ROOT/row['path'])
                PRIOR_CP08_MEDIA[row['path']]=row['sha256']
        assert set(PRIOR_CP08_MEDIA)=={'TOME_VI_B/records/C4_PRODUCTION10/FAILED_HEADING_PAGE.png','TOME_VI_B/records/C4_PRODUCTION10/build/TOME/TOME.pdf'}
        nonmedia=retention/'CP08_P10_NONMEDIA_MUST_RETAIN.tsv'
        assert sha(nonmedia)=='68d08106f2de11d8aa3877eb7e5db7157411d34bac9ffb70b4ddc4cb27d87c50'
        with nonmedia.open(newline='') as f:
            preserved=list(csv.DictReader(f,delimiter='\t'))
        assert len(preserved)==309
        for row in preserved:
            assert row['path'] not in PRIOR_CP08_MEDIA and exclusion(row['path'],True) is None
            assert sha(ROOT/row['path'])==row['sha256']
        for p in (ROOT/'TOME_VI_B/records/C4_PRODUCTION11').rglob('*'):
            if p.is_file() and p.suffix.lower() in ['.pdf','.png','.jpg','.jpeg','.gif','.webp']:
                assert exclusion(p.relative_to(ROOT).as_posix(),True) is None
    name=f'SERIES_BOOK_VI_C4_checkpoint_{args.number:02d}';dest=WORK/'deliveries_c4';dest.mkdir(exist_ok=True)
    assert not list(dest.glob(name+'*')),'Refusing to overwrite an earlier checkpoint.'
    clock=json.loads((ROOT/'records/C4_ACTIVE_WORK/CLOCK.json').read_text())
    started=datetime.datetime.fromisoformat(clock['active_work_started_at_utc']);due=started+datetime.timedelta(minutes=45*args.number)
    assert now()>=due,'Checkpoints are saved only at the scheduled 45-minute boundary.'
    if args.number==2:
        pause=ROOT/'TOME_VI_B/records/C4_PRODUCTION04/PAUSE_STATE.json'
        P4_MUTABLE=not (pause.exists() and json.loads(pause.read_text()).get('paused') is True)
    note=ROOT/(name+'_out.md');assert note.exists(),'Write the exact outgoing state before snapshot.'
    rec=ROOT/'TOME_VI_B/records'/f'C4_CHECKPOINT_{args.number:02d}';rec.mkdir(exist_ok=False)
    (rec/'RESOURCES.json').write_text(json.dumps(measure(),indent=2)+'\n')
    assert BASE.stat().st_size==465356128 and sha(BASE)==BASE_SHA,'Base is not the verified complete checkpoint.'
    promotions=sorted((ROOT/'TOME_VI_B/records').glob('C4_PRODUCTION*/PROMOTION.json'))
    promoted=bool(promotions)
    source_matches=False
    source_comparison={}
    if promoted:
        frozen=promotions[-1].with_name('FROZEN.json')
        if frozen.exists():
            pinned=json.loads(frozen.read_text()).get('files',{})
            for rel,digest in pinned.items():
                # Conservative comparison: metadata changes also make this false.
                p=ROOT/'TOME_VI_B'/rel
                source_comparison[rel]=p.is_file() and sha(p)==digest
            source_matches=bool(source_comparison) and all(source_comparison.values())
    prior=ROOT/'CHECKPOINT_MANIFEST.json'
    if prior.exists():shutil.copyfile(prior,rec/'PREVIOUS_CHECKPOINT_MANIFEST.json')
    editions={}
    for stem in ['TOME','TOME_WITH_HIS_TEXT']:
        pdf=ROOT/'TOME_VI_B'/(stem+'.pdf')
        editions[stem]={'bytes':pdf.stat().st_size,'sha256':sha(pdf)}
    prior.write_text(json.dumps({'checkpoint':name,'status':'INCOMPLETE','created_at_utc':now().isoformat(),
        'current_tome':'TOME_VI_B','tome_a_opened':False,'authoritative_base':'SERIES_BOOK_VI_C3_checkpoint_12.zip',
        'authoritative_base_sha256':BASE_SHA,'previous_c4':None if args.number==1 else f'SERIES_BOOK_VI_C4_checkpoint_{args.number-1:02d}.zip',
        'editions':editions,'accepted_pdf_pair_matches_current_source':source_matches,
        'production_promotion':str(promotions[-1].relative_to(ROOT)) if promoted else None,
        'outgoing':note.name,'part_limit_bytes':LIMIT,'format':'One full ZIP streamed into consecutive transport parts.'},indent=2)+'\n')
    snapshot=WORK/(name+'_snapshot');snapshot.mkdir(exist_ok=False)
    omitted=[];active=[]
    for p in sorted(ROOT.rglob('*')):
        if not p.is_file():continue
        rel=p.relative_to(ROOT).as_posix();why=exclusion(rel,promoted)
        if p.is_symlink():why='Symlink to external input/runtime; dependencies remain recorded.'
        if why:omitted.append({'path':rel,'reason':why,'origin':'active'});continue
        q=snapshot/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q);active.append(rel)
    # The saved snapshot identifies its own continuation number without
    # claiming that transport has succeeded before the uploads occur.
    continuation=snapshot/'CONTINUATION_STATE.json'
    if continuation.exists():
        state=json.loads(continuation.read_text())
        state.update(current_checkpoint=name,next_new_checkpoint_number=args.number+1,
          checkpoint_transport_status='Snapshot packaged here; consult the external transport manifest and remote verification receipt for save status.')
        continuation.write_text(json.dumps(state,indent=2)+'\n')
    frozen_at=now().isoformat()
    print(json.dumps({'snapshot_frozen':str(snapshot),'at_utc':frozen_at,'active_files':len(active),'workers_may_continue':True}),flush=True)
    # All later reads use the frozen overlay or immutable complete base.
    active_set=set(active);entries={};old=zipfile.ZipFile(BASE)
    for info in old.infolist():
        if info.is_dir():continue
        assert info.filename.startswith('SERIES_BOOK_VI_C3/')
        rel=info.filename.removeprefix('SERIES_BOOK_VI_C3/')
        assert '..' not in Path(rel).parts and not Path(rel).is_absolute()
        why=exclusion(rel,promoted)
        if why:omitted.append({'path':rel,'reason':why,'origin':'base'});continue
        entries[rel]=('active',snapshot/rel) if rel in active_set else ('base',info)
    for rel in active:entries[rel]=('active',snapshot/rel)
    cp=Path('TOME_VI_B/records')/f'C4_CHECKPOINT_{args.number:02d}'
    for filename,obj in [('SNAPSHOT.json',{'attribution':ATTR,'frozen_at_utc':frozen_at,'active_files':len(active),'base_archive_sha256':BASE_SHA,'complete_base_members':len(old.infolist()),'union_files_before_receipts':len(entries),'main_pdf_promotion_present':promoted}),('OMITTED_MEDIA.json',omitted)]:
        q=snapshot/cp/filename;q.write_text(json.dumps(obj,indent=2)+'\n');entries[(cp/filename).as_posix()]=('active',q)
    mem=snapshot/cp/'MEMBERS.tsv'
    with mem.open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(['path','bytes','sha256','source'])
        for rel,(kind,value) in sorted(entries.items()):
            h=hashlib.sha256();size=0
            with (value.open('rb') if kind=='active' else old.open(value)) as src:
                while True:
                    block=src.read(1024*1024)
                    if not block:break
                    h.update(block);size+=len(block)
            w.writerow([rel,size,h.hexdigest(),kind])
    entries[(cp/'MEMBERS.tsv').as_posix()]=('active',mem)
    stream=Parts(dest,name)
    with zipfile.ZipFile(stream,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5,allowZip64=True) as z:
        for rel,(kind,value) in sorted(entries.items()):
            with (value.open('rb') if kind=='active' else old.open(value)) as src,z.open('SERIES_BOOK_VI_C4/'+rel,'w',force_zip64=True) as out:
                shutil.copyfileobj(src,out,1024*1024)
    stream.finish_part();old.close()
    manifest={'schema':'C4-stream-transport-v1','checkpoint':name,'archive':name+'.zip','created_at_utc':now().isoformat(),'frozen_at_utc':frozen_at,
              'bytes':stream.pos,'sha256':stream.whole.hexdigest(),'parts':stream.parts,'entries':len(entries),'part_limit_bytes':LIMIT,'base_archive_sha256':BASE_SHA}
    joined=Joined([dest/x['name'] for x in stream.parts],stream.pos)
    with joined,zipfile.ZipFile(io.BufferedReader(joined,256*1024)) as z:
        assert len(z.infolist())==len(entries) and z.testzip() is None
    manifest['crc_verification']='all members passed'
    (dest/(name+'_manifest.json')).write_text(json.dumps(manifest,indent=2)+'\n')
    helper='''#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,zipfile
b=Path(__file__).resolve().parent;m=json.loads((b/'MANIFEST.json').read_text());o=b/m['archive']
assert not o.exists(), 'Refusing to overwrite an existing archive.'
h=hashlib.sha256();total=0
with o.open('xb') as out:
 for p in m['parts']:
  ph=hashlib.sha256();size=0
  with (b/p['name']).open('rb') as src:
   while True:
    block=src.read(1024*1024)
    if not block:break
    out.write(block);ph.update(block);h.update(block);size+=len(block);total+=len(block)
  assert size==p['bytes'] and ph.hexdigest()==p['sha256'],p['name']
assert total==m['bytes'] and h.hexdigest()==m['sha256']
with zipfile.ZipFile(o) as z:assert z.testzip() is None
print('Verified',o.name,total,h.hexdigest())
'''
    with zipfile.ZipFile(dest/(name+'_REASSEMBLY.zip'),'x',compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr('MANIFEST.json',json.dumps(manifest,indent=2)+'\n');z.writestr('reassemble.py',helper)
        z.writestr('README.txt','Place all numbered parts beside these helper files. Run python reassemble.py. This joins a single complete ZIP and checks every original part, the whole SHA256 and every member CRC. Parts are not separate ZIPs.\n')
    shutil.copyfile(snapshot/note.name,dest/note.name)
    for filename in ['SNAPSHOT.json','OMITTED_MEDIA.json','MEMBERS.tsv']:shutil.copyfile(snapshot/cp/filename,rec/filename)
    (rec/'TRANSPORT.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(manifest,indent=2),flush=True)
if __name__=='__main__':main()
