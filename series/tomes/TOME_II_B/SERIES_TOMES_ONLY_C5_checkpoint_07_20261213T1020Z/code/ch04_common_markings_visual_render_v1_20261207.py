"""Render exact accepted build outputs for separate actual visual inspection."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, re, resource, shutil, subprocess
import fitz
from PIL import Image, ImageDraw

R = Path(__file__).resolve().parents[1]
D = R / 'records/layout/ch04_common_markings_v1_20261207'
TMP = Path('/tmp/tome_common_markings_visual_pages_v1_20261207')
B = R / 'records/CH04_COMMON_MARKINGS_DUAL_BUILD_SIXTH_GC_20261207/ACTUAL_RUNTIME_RECEIPT.json'

def now(): return datetime.now(timezone.utc).isoformat()
def fp(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return {'bytes':p.stat().st_size,'sha256':h.hexdigest()}
def limit():
    old=resource.getrlimit(resource.RLIMIT_AS)
    value=min([128*1048576]+[x for x in old if x!=resource.RLIM_INFINITY])
    resource.setrlimit(resource.RLIMIT_AS,(value,value))

assert not D.exists() and not TMP.exists()
build=json.loads(B.read_bytes())
assert build['status']=='BUILD_COMPLETED_VISUAL_REVIEW_PENDING'
assert build['master_guards_unchanged'] is True
D.mkdir(parents=True);TMP.mkdir()
renderer=shutil.which('pdftoppm');assert renderer
report={'actual_started_utc':now(),'status':'RENDERED_VISUAL_INSPECTION_PENDING',
        'build_receipt':fp(B),'renderer':{'path':renderer,**fp(Path(renderer))},'editions':{}}
needles=['Li, B.','Rosenberg, J.','Kashiwara, M.','Tate, J. (1966','Milne, J. S. (2008','Cattani, E.']
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
    current=build['editions'][stem]
    for k in ('horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'):assert not current[k]
    for ext in ('pdf','aux'):assert fp(R/(stem+'.'+ext))==current['final_files'][ext]
    doc=fitz.open(R/(stem+'.pdf')); aux=(R/(stem+'.aux')).read_text()
    labels={p.get_label():i+1 for i,p in enumerate(doc)}
    match=re.search(r'\\newlabel\{prop:ch04-marked-quaternionic-model\}\{\{[^{}]*\}\{([^{}]*)\}',aux);assert match
    first=labels[match.group(1)]
    bibliography=[];affected=[]
    for i in range(first-1,len(doc)):
        t=doc[i].get_text()
        if 'Bibliography' in t[:40]:bibliography.append(i+1)
        found=[n for n in needles if n in t]
        if found:affected.append({'physical_page':i+1,'printed_page':doc[i].get_label(),'matches':found})
    assert bibliography and {n for x in affected for n in x['matches']}==set(needles)
    end=min(bibliography)
    selected=set(range(first-1,end+1))
    for x in affected:
        selected.update([x['physical_page'],min(x['physical_page']+1,len(doc))])
    selected.update([1,2,3,6,9,125,325,len(doc)])
    selected=sorted(x for x in selected if 1<=x<=len(doc))
    pages=[]
    for pg in selected:
        prefix=TMP/f'{stem}_{pg:04d}'
        command=[renderer,'-f',str(pg),'-l',str(pg),'-r','96','-gray','-singlefile','-png',str(R/(stem+'.pdf')),str(prefix)]
        with (TMP/f'{stem}_{pg:04d}.stderr').open('xb') as err:
            child=subprocess.Popen(command,stdout=subprocess.DEVNULL,stderr=err,preexec_fn=limit)
            pid,status,usage=os.wait4(child.pid,0);assert pid==child.pid
            child.returncode=os.waitstatus_to_exitcode(status);assert child.returncode==0
        image=prefix.with_suffix('.png');assert image.is_file()
        pages.append({'physical_page':pg,'printed_page':doc[pg-1].get_label(),'path':str(image),**fp(image),'actual_renderer_peak_rss_kib':usage.ru_maxrss})
    contacts=[]
    for start in range(0,len(pages),4):
        group=pages[start:start+4];canvas=Image.new('L',(1264,914*((len(group)+1)//2)),215)
        for j,row in enumerate(group):
            with Image.open(row['path']) as source:
                im=source.convert('L');im.thumbnail((612,882))
            tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26))
            ImageDraw.Draw(tile).text((12,8),f"{stem}: physical {row['physical_page']}; printed {row['printed_page']}",fill=0)
            canvas.paste(tile,((j%2)*632,(j//2)*914))
        q=D/f'{stem}_{start//4+1:02d}.png'
        canvas.quantize(colors=4,dither=Image.Dither.NONE).save(q,optimize=True)
        contacts.append({'path':str(q.relative_to(R)),'physical_pages':[x['physical_page'] for x in group],**fp(q)})
    assert fp(R/(stem+'.pdf'))==current['final_files']['pdf']
    report['editions'][stem]={'pdf':fp(R/(stem+'.pdf')),'aux':fp(R/(stem+'.aux')),
        'pages':len(doc),'last_printed_page':doc[-1].get_label(),'new_section_and_boundary_physical_range':[first-1,end],
        'affected_bibliography':affected,'selected_pages':selected,'page_renders':pages,'contacts':contacts}
report['actual_completed_utc']=now()
(D/'RENDER_RECEIPT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({stem:{'pages':x['pages'],'selected':len(x['selected_pages']),'contacts':len(x['contacts']),'png_bytes':sum(y['bytes'] for y in x['contacts'])} for stem,x in report['editions'].items()},indent=2))
