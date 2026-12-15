"""Build both current LuaLaTeX editions and verify main-source pdfLaTeX.
The current edition PDFs and newest TeX logs stay in the tome root. Temporary
stages and the compatibility PDF remain outside the checkpoint tree.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import collections, hashlib, json, os, re, shutil, subprocess, sys
import fitz
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT.parent.parent
RUNTIME=BASE/'tex_runtime_c7'
TEMP=BASE/'work_c8/tex_build'
RECORD=ROOT/'records/build'
TEMP.mkdir(parents=True,exist_ok=True);RECORD.mkdir(parents=True,exist_ok=True)
env=dict(os.environ)
if (RUNTIME/'tex_environment.json').exists():
    env.update(json.loads((RUNTIME/'tex_environment.json').read_text()))
env['TEXINPUTS']=str(ROOT)+os.pathsep+str(ROOT/'code')+os.pathsep+env.get('TEXINPUTS','')
env['BIBINPUTS']=str(ROOT)+os.pathsep+env.get('BIBINPUTS','')
REFLOW='--reflow' in sys.argv
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def run(stem,stage,args,cwd=ROOT):
    result=subprocess.run(args,cwd=cwd,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (TEMP/(stem+'_'+str(stage)+'.txt')).write_text(result.stdout)
    if result.returncode:
        raise RuntimeError(stem+' stage '+str(stage)+' failed:\n'+result.stdout[-7000:])
def lua(stem):
    commands=[['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],
              ['bibtex',stem],
              ['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],
              ['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex']]
    if REFLOW:commands=[commands[0],commands[0]]
    for i,command in enumerate(commands,1):run(stem,i,command)
    return stem,ROOT/(stem+'.pdf'),ROOT/(stem+'.log')
def pdftex():
    stem='TOME_pdftex';out=TEMP/'pdftex';out.mkdir(exist_ok=True)
    if (RUNTIME/'tex_environment.json').exists() and not (RUNTIME/'formats/pdflatex.fmt').exists():
        run(stem,'format',['pdftex','-ini','-etex','-jobname=pdflatex','-progname=pdflatex','pdflatex.ini'],RUNTIME/'formats')
    command=['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory='+str(out),'-jobname='+stem,'TOME.tex']
    if REFLOW:
        run(stem,5,command);run(stem,6,command)
    else:
        run(stem,1,command);run(stem,2,['bibtex',stem],out)
        run(stem,3,command);run(stem,4,command)
    shutil.copy2(out/(stem+'.log'),RECORD/(stem+'.log'))
    return stem,out/(stem+'.pdf'),out/(stem+'.log')
def measure(pdf,logpath):
    log=logpath.read_text(errors='replace')
    flatlog=log.replace('\n','')
    problems=[line for line in log.splitlines() if re.search(r'Missing character:|undefined|multiply defined|^!',line,re.I)]
    over=[float(s) for s in re.findall(r'Overfull \\[hv]box \((\d+(?:\.\d+)?)pt',log)]
    document=fitz.open(pdf);lines=[]
    for n,page in enumerate(document,1):
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                text=''.join(span['text'] for span in line['spans'])
                if text.strip():lines.append({'page':n,'bbox':list(line['bbox']),'text':text})
    modal=collections.Counter(round(line['bbox'][2]*2)/2 for line in lines).most_common(1)[0][0]
    flags=[dict(line,excess_pt=line['bbox'][2]-modal) for line in lines if line['bbox'][2]>modal+4]
    return {'pdf_sha256':sha(pdf),'log_sha256':sha(logpath),'pages':len(document),
            'page_size_pt':list(document[0].rect),'log_problems':problems,
            'overfull_all_pt':over,'overfull_above_2pt':[x for x in over if x>2],
            'measured_line_count':len(lines),'modal_text_right_pt':modal,
            'geometry_text_right_pt':document[0].rect.width-28*72/25.4,
            'text_line_endpoints_above_4pt':flags,'visual_pages_reviewed':[],
            'duplicate_pdf_destinations':re.findall(r'.*(?:duplicate ignored|ignoring duplicate destination|destination with the same identifier|already been used).*',log),
            'font_shape_warnings':re.findall(r'LaTeX Font Warning:.*',log),
            'unresolved_references':list(dict.fromkeys(re.findall(r"Reference `([^']+)'.{0,180}?undefined",flatlog))),
            'unresolved_citations':list(dict.fromkeys(re.findall(r"Citation `([^']+)'.{0,180}?undefined",flatlog))),
            'hyperref_pdf_string_warning_count':log.count('Package hyperref Warning: Token not allowed'),
            'bookmark_level_warning_count':log.count('between bookmark levels'),
            'runtime_microtype_warning_count':log.count('Package microtype Warning:'),
            'rerun_required':bool(re.search(r'Label\(s\) may have changed|Rerun to get|Rerun to get /PageLabels',log)),
            'checked_at_utc':datetime.now(timezone.utc).isoformat()}
summary={'build_started_at_utc':datetime.now(timezone.utc).isoformat(),
         'build_mode':'two-pass reflow after a complete bibliography build' if REFLOW else 'complete LaTeX/BibTeX/LaTeX/LaTeX build',
         'source_scope':'Current complete chapter boundary: active TOME.tex, its included sources and the reader wrapper; pdfLaTeX uses the same main source in an isolated output directory.'}
with ThreadPoolExecutor(max_workers=3) as pool:
    tasks=[pool.submit(lua,'TOME'),pool.submit(lua,'TOME_WITH_HIS_TEXT'),pool.submit(pdftex)]
    for task in as_completed(tasks):
        stem,pdf,log=task.result();row=measure(pdf,log);summary[stem]=row
        summary['built_at_utc']=datetime.now(timezone.utc).isoformat()
        (RECORD/'BUILD_CHECK.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
        print(stem+': '+json.dumps({'pages':row['pages'],'log_problems':len(row['log_problems']),
              'overfull_above_2pt':row['overfull_above_2pt'],'right_edge_flags':len(row['text_line_endpoints_above_4pt'])}),flush=True)
print('Current editions and compatibility build completed; visual review is recorded separately.',flush=True)
