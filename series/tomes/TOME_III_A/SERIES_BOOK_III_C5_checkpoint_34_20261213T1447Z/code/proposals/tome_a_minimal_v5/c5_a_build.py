#!/usr/bin/env python3
"""Proposed exact-source A builder. Nothing runs without --execute.

Adapted from the isolated C5 Chapter3 builder; no B manuscript, input package,
canonical auxiliary, PDF or registry is copied or modified.
"""
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone
import argparse, csv, hashlib, json, os, re, shutil, subprocess, sys

sys.dont_write_bytecode = True
A = Path(__file__).resolve().parents[3]
W = A.parent.parent
AUX = Path('/workspace/library-files/SERIES_BOOK_III_C5_auxiliary')
RUNTIME = W / 'runtime/tex_environment'
A_TOOLS = AUX / 'tome_a_inputs/tools'
A_TOOL_HASHES = {'fill_his.py':'fc96116158996a2011ccfb0d59c8c0fe59a3afaf8b15d51dd98f2a6f70e3835c','hislayer.sty':'ce29900795e1d8ce6da53493d69d27d844059b6fd6334948dab338ac167c4c61','archive.sty':'dd727bfdc1e52a826210b5c39407ab0e3bf5d007dc7987434f161d36ac990ee9'}
OUT = A / 'records/C5_A_build'
AUTHOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / a_inventory_ops (agent theta_explicit_fresh); bibliography-gate amendment by GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
EDITIONS = ('TOME', 'TOME_WITH_HIS_TEXT')
NUMBERED = 'theorem|proposition|lemma|corollary|definition|remark|example|conjecture|question'
LAYOUT = dict(paper='A4', margin_mm=27, body_protrusion_allowance_pt=4, physical_edge_tolerance_pt=.5)

def now(): return datetime.now(timezone.utc).isoformat()
def sha(p):
    with Path(p).open('rb') as f: return hashlib.file_digest(f, 'sha256').hexdigest()
def write(p, data):
    with Path(p).open('x') as f: json.dump(data, f, ensure_ascii=False, indent=2); f.write('\n')
def sources():
    paths = [p for p in A.iterdir() if p.is_file() and p.suffix in ('.tex','.bib','.sty')]
    for folder in ('chapters', 'frontmatter', 'his'):
        if (A/folder).exists(): paths += [p for p in (A/folder).rglob('*') if p.is_file() and p.suffix in ('.tex','.bib','.sty')]
    if (A/'HIS_PASSAGES.tsv').exists(): paths.append(A/'HIS_PASSAGES.tsv')
    assert all(not p.is_symlink() and p.resolve().is_relative_to(A) for p in paths)
    return sorted(paths)
def masked(s):
    chars=list(s)
    for m in re.finditer('%',s):
        n=m.start()-1
        while n>=0 and s[n]=='\\': n-=1
        if (m.start()-1-n)%2==0:
            end=s.find('\n',m.start()); end=len(s) if end<0 else end
            chars[m.start():end]=' '*(end-m.start())
    return ''.join(chars)
def structure():
    result={}
    for p in sources():
        if not p.is_relative_to(A/'chapters'): continue
        s=masked(p.read_text()); labels=re.findall(r'\\(?:label|proofanchor)\{([^{}]+)\}',s)
        assert len(labels)==len(set(labels)), ('Duplicate source label',p)
        numbered=[]
        for m in re.finditer(r'\\begin\{('+NUMBERED+r')\}(.*?)\\end\{\1\}',s,re.S):
            lab=re.findall(r'\\label\{([^{}]+)\}',m[2]); assert lab,('Unlabelled statement',p,m[1])
            numbered.append(dict(label=lab[0],kind=m[1],source_line=s.count('\n',0,m.start())+1))
        proofs=[]
        for m in re.finditer(r'\\begin\{proof\}(.*?)\\end\{proof\}',s,re.S):
            lab=[x for x in re.findall(r'\\(?:label|proofanchor)\{([^{}]+)\}',m[1]) if ':proof' in x or x.endswith(':alternative')]
            assert lab, ('Every proof needs its own explicit anchor label',p)
            proofs.append(dict(labels=lab,source_line=s.count('\n',0,m.start())+1))
        assert len(numbered)==len(re.findall(r'\\begin\{(?:'+NUMBERED+r')\}',s))
        assert len(proofs)==len(re.findall(r'\\begin\{proof\}',s))
        result[str(p.relative_to(A))]=dict(sha256=sha(p),labels=labels,numbered=numbered,proofs=proofs)
    all_labels=[x for r in result.values() for x in r['labels']]
    assert result and len(all_labels)==len(set(all_labels))
    return result
def diagnostics(text):
    lines=text.splitlines()
    return dict(errors=[dict(line=i+1,text=s) for i,s in enumerate(lines) if s.startswith('!') or re.search(r'(?:LaTeX|Package \S+|Class \S+) Error:|Emergency stop\.|Fatal error occurred',s)],
        missing_characters=[dict(line=i+1,text=s) for i,s in enumerate(lines) if 'Missing character:' in s],
        undefined=[dict(line=i+1,text=s) for i,s in enumerate(lines) if 'undefined' in s.lower() and any(x in s.lower() for x in ('reference','citation','control sequence'))],
        rerun_requests=[dict(line=i+1,text=s) for i,s in enumerate(lines) if any(x in s for x in ('Rerun to get','Label(s) may have changed','Please rerun','Please (re)run'))],
        overfull=[dict(points=float(m[1]),line=text.count('\n',0,m.start())+1,message=m[0]) for m in re.finditer(r'Overfull \\[hv]box \(([-.0-9]+)pt too (?:wide|high)\)',text)],
        warnings=[dict(line=i+1,text=s) for i,s in enumerate(lines) if re.search(r'Warning:|Warning--|Underfull \\[hv]box',s)])
def checked_freeze(path,digest):
    assert sha(path)==digest
    f=json.loads(Path(path).read_text()); assert f['schema']=='C5_A_EXACT_SOURCE_FREEZE_1' and f['tome']=='TOME_III_A'
    assert set(f['source_hashes'])=={str(p.relative_to(A)) for p in sources()}
    for name,h in f['source_hashes'].items():
        q=PurePosixPath(name); assert not q.is_absolute() and '..' not in q.parts and sha(A/name)==h
    assert f['layout']==LAYOUT and f['chapter_structure']==structure()
    assert f['external_A_tools']=={str(A_TOOLS/n):h for n,h in A_TOOL_HASHES.items()}
    assert all(sha(Path(p))==h for p,h in f['external_A_tools'].items())
    assert sha(Path(f['his_preparation_receipt']))==f['his_preparation_receipt_sha256']
    assert sha(A/'HIS_FRONT.tex')==sha(A/'his/front.tex')
    with (A/'HIS_PASSAGES.tsv').open(newline='') as stream: assert list(csv.DictReader(stream,delimiter='\t'))==[]
    return f
def freeze(args):
    required={'TOME.tex','TOME_WITH_HIS_TEXT.tex','TOME_SHARED.tex','TOME_BODY.tex','preamble.tex','frontmatter.tex','public_front_notice.tex','HIS_FRONT.tex','his/front.tex','HIS_PASSAGES.tsv','TOME_references.bib'}
    hashes={str(p.relative_to(A)):sha(p) for p in sources()}; assert required<=hashes.keys()
    for edition,value in zip(EDITIONS,('0','1')):
        expected=(r'\PassOptionsToPackage{on}{hislayer}' if value=='1' else '')+r'\def\C5ReaderEdition{'+value+r'}\input{TOME_SHARED.tex}'
        assert re.sub(r'\s+','',masked((A/(edition+'.tex')).read_text()))==expected
    for p in sources():
        if p.is_relative_to(A/'chapters'): assert 'C5ReaderEdition' not in masked(p.read_text()), 'The mathematical source must be shared.'
    assert re.search(r'@(?:article|book|incollection|misc|unpublished|inproceedings|manual|phdthesis)\s*\{',(A/'TOME_references.bib').read_text(),re.I), 'Actual references must be supplied before the freeze.'
    assert sha(args.his_preparation_receipt)==args.his_preparation_receipt_sha256
    his=json.loads(args.his_preparation_receipt.read_text())
    assert his['completed'] and his['selected_passage_count']==0 and his['generator_exit_code']==0
    assert his['passage_table_sha256']==sha(A/'HIS_PASSAGES.tsv') and his['HIS_FRONT_sha256']==sha(A/'HIS_FRONT.tex')==sha(A/'his/front.tex')
    assert all(sha(A_TOOLS/n)==h for n,h in A_TOOL_HASHES.items())
    f=dict(schema='C5_A_EXACT_SOURCE_FREEZE_1',tome='TOME_III_A',created_at_utc=now(),execution_identity=args.identity,driver_author=AUTHOR,
        source_hashes=hashes,source_count=len(hashes),chapter_structure=structure(),layout=LAYOUT,shared_body='TOME_BODY.tex',shared_driver='TOME_SHARED.tex',
        reader_extra_source='HIS_FRONT.tex via his/front.tex; passage marker id front',reader_source_scope='Actual fill_his generation with zero selected manuscript passages; the original front is root-supplied.',external_A_tools={str(A_TOOLS/n):h for n,h in A_TOOL_HASHES.items()},his_preparation_receipt=str(args.his_preparation_receipt),his_preparation_receipt_sha256=args.his_preparation_receipt_sha256,mathematical_credit=0,canonical_mutations=False)
    args.output.parent.mkdir(parents=True,exist_ok=True); write(args.output,f)
    print(json.dumps(dict(freeze=str(args.output),sha256=sha(args.output),source_count=len(hashes)),indent=2))
def build(args):
    f=checked_freeze(args.freeze,args.freeze_sha256); hashes=f['source_hashes']
    assert args.attempt>0
    prefix=f'{args.edition}_attempt{args.attempt}'; stage=AUX/'tome_a_runtime/builds'/prefix; support=OUT/(prefix+'_support'); receipt=OUT/(prefix+'_BUILD.json')
    assert not any(p.exists() for p in (stage,support,receipt))
    seed=RUNTIME/'texmf-var'; local=RUNTIME/'texmf-local'; assert seed.is_dir() and local.is_dir()
    runtime_inputs={str(p):sha(p) for root in (seed,local) for p in sorted(root.rglob('*')) if p.is_file()}
    seed_bytes=sum(p.stat().st_size for p in seed.rglob('*') if p.is_file())
    estimate=seed_bytes+sum((A/n).stat().st_size for n in hashes)*2+128*1024**2
    resources_before=dict(aux_disk=shutil.disk_usage(AUX)._asdict(),estimated_new_bytes=estimate,reserve_bytes=512*1024**2)
    assert resources_before['aux_disk']['free']>=estimate+512*1024**2
    import psutil
    resources_before['available_memory_bytes']=psutil.virtual_memory().available
    assert resources_before['available_memory_bytes']>=1024**3
    OUT.mkdir(parents=True,exist_ok=True);support.mkdir();stage.mkdir(parents=True)
    for name,digest in hashes.items():
        q=stage/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(A/name,q);assert sha(q)==digest
    cache=stage/'tex-cache';shutil.copytree(seed,cache,symlinks=False)
    env=os.environ.copy();env['TEXMFVAR']=str(cache);env['TEXMFCACHE']=str(cache)
    env['TEXMF']='{'+','.join([str(local),str(cache),'/usr/share/texlive/texmf-dist','/usr/share/texmf','/etc/texmf'])+'}'
    env['TEXINPUTS']='.:'+str(A_TOOLS)+'//:';env['BIBINPUTS']='.:'
    env['openin_any']='a';env['openout_any']='p' # Lua font loader reads pinned runtime files by absolute path.
    started=now();write(support/'SOURCE_FREEZE.json',f)
    tools={name:dict(path=shutil.which(name),sha256=sha(Path(shutil.which(name)).resolve()),version=subprocess.run([name,'--version'],capture_output=True,text=True,env=env).stdout.splitlines()[0]) for name in ('lualatex','bibtex')}
    write(support/'START_GUARD.json',dict(at_utc=started,execution_identity=args.identity,driver_author=AUTHOR,source_freeze=str(args.freeze),source_freeze_sha256=args.freeze_sha256,
        source_hashes=hashes,stage=str(stage),runtime_local=str(local),runtime_input_hashes=runtime_inputs,private_cache=str(cache),resources=resources_before,tools=tools,baseline_auxiliary_reuse=False,canonical_mutations=False))
    lua=['lualatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder',args.edition+'.tex']
    commands=[lua,['bibtex',args.edition],lua,lua];passes=[];exception=None
    try:
        for command in commands:
            output=OUT/f'{prefix}_pass{len(passes)+1}.stdout'
            with output.open('x') as stream:proc=subprocess.run(command,cwd=stage,env=env,stdout=stream,stderr=subprocess.STDOUT)
            passes.append(dict(command=command,exit_code=proc.returncode,stdout=str(output),sha256=sha(output)))
            if proc.returncode:break
        for unused in range(2):
            log=stage/(args.edition+'.log'); detail=diagnostics(log.read_text(errors='replace')) if log.exists() else {}
            if len(passes)<4 or any(p['exit_code'] for p in passes) or not detail.get('rerun_requests') or any(detail[k] for k in ('errors','missing_characters')) or any(x['points']>2 for x in detail['overfull']):break
            output=OUT/f'{prefix}_pass{len(passes)+1}.stdout'
            with output.open('x') as stream:proc=subprocess.run(lua,cwd=stage,env=env,stdout=stream,stderr=subprocess.STDOUT)
            passes.append(dict(command=lua,exit_code=proc.returncode,stdout=str(output),sha256=sha(output),reason='Actual fixed-source convergence request'))
    except Exception as e:exception=repr(e)
    logpath=stage/(args.edition+'.log'); log=logpath.read_text(errors='replace') if logpath.exists() else '';detail=diagnostics(log)
    unchanged=sha(args.freeze)==args.freeze_sha256 and {str(p.relative_to(A)):sha(p) for p in sources()}==hashes and all(sha(stage/n)==h for n,h in hashes.items()) and all(sha(p)==h for p,h in runtime_inputs.items()) and all(sha(Path(p))==h for p,h in f['external_A_tools'].items())
    dependencies=[];unfrozen=[];fls=stage/(args.edition+'.fls')
    for line in fls.read_text(errors='replace').splitlines() if fls.exists() else []:
        if not line.startswith('INPUT '):continue
        p=Path(line[6:]);p=(stage/p).resolve() if not p.is_absolute() else p.resolve()
        if not p.is_file():continue
        if p.is_relative_to(stage):
            rel=str(p.relative_to(stage))
            if p.suffix in ('.tex','.sty','.bib') and rel not in hashes and not p.is_relative_to(cache):unfrozen.append(str(p))
        elif p.is_relative_to(A_TOOLS):
            if str(p) not in f['external_A_tools'] or sha(p)!=f['external_A_tools'][str(p)]:unfrozen.append(str(p))
        elif p.is_relative_to(W/'inputs') or p.is_relative_to(A.parent):unfrozen.append(str(p))
        dependencies.append(str(p))
    support_files=[]
    for suffix in ('aux','bbl','blg','toc','out','log','fls'):
        q=stage/f'{args.edition}.{suffix}'
        if q.exists():
            dest=support/q.name;shutil.copyfile(q,dest);support_files.append(dict(path=str(dest),sha256=sha(dest),bytes=dest.stat().st_size))
    pdf=stage/(args.edition+'.pdf');dest=OUT/(prefix+'_final.pdf')
    if pdf.exists():shutil.copyfile(pdf,dest)
    blg=stage/(args.edition+'.blg');bib_warnings=[s for s in blg.read_text(errors='replace').splitlines() if s.startswith('Warning--')] if blg.exists() else []
    clean=not bib_warnings and exception is None and len(passes)>=4 and all(p['exit_code']==0 for p in passes) and unchanged and pdf.exists() and bool(log) and not unfrozen and not any(detail[k] for k in ('errors','missing_characters','undefined','rerun_requests')) and not any(x['points']>2 for x in detail['overfull'])
    result=dict(edition=args.edition,attempt=args.attempt,execution_identity=args.identity,driver_author=AUTHOR,started_at_utc=started,finished_at_utc=now(),source_freeze=str(args.freeze),source_freeze_sha256=args.freeze_sha256,
        source_hashes=hashes,source_unchanged_during_build=unchanged,passes=passes,exception=exception,**detail,overfull_above_two=sum(x['points']>2 for x in detail['overfull']),overfull_blocking_threshold_pt=2,
        bibliography_warnings=bib_warnings,recorded_input_paths=sorted(set(dependencies)),unfrozen_local_inputs=sorted(set(unfrozen)),support_files=support_files,pdf_path=str(dest) if pdf.exists() else None,pdf_sha256=sha(dest) if pdf.exists() else None,
        build_clean=clean,visual_review_completed=False,actual_images_opened=0,mathematical_credit=0,admission=False,canonical_files_mutated=False,resources_before=resources_before,resources_after=dict(aux_disk=shutil.disk_usage(AUX)._asdict()))
    write(receipt,result);print(json.dumps(dict(receipt=str(receipt),sha256=sha(receipt),build_clean=clean,pdf_sha256=result['pdf_sha256']),indent=2));return 0 if clean else 1
def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='operation',required=True)
    for name in ('freeze','build'):
        q=sub.add_parser(name);q.add_argument('--execute',action='store_true');q.add_argument('--root-authorized',action='store_true');q.add_argument('--identity',required=True)
        if name=='freeze':
            q.add_argument('--output',type=Path,required=True);q.add_argument('--his-preparation-receipt',type=Path,required=True);q.add_argument('--his-preparation-receipt-sha256',required=True)
        else:q.add_argument('--edition',choices=EDITIONS,required=True);q.add_argument('--attempt',type=int,required=True);q.add_argument('--freeze',type=Path,required=True);q.add_argument('--freeze-sha256',required=True)
    args=p.parse_args();assert args.execute and args.root_authorized,'Proposal only until root authorizes the actual source.'
    return freeze(args) if args.operation=='freeze' else build(args)
if __name__=='__main__':sys.exit(main())
