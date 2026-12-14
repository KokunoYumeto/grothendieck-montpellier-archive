#!/usr/bin/env python3
"""Guarded build of an honest zero-chapter stop edition, never a completed tome.

This script may be staged before a stop, but refuses to write any edition until
an actual fifth (or later) timed review records two consecutive reviews without
movement and a decision beginning 'Stop'. It does not make the stopping decision.
It does not edit any inventory, progress ledger, report or mathematical verdict.
"""
from pathlib import Path
import argparse, csv, datetime, hashlib, json, os, re, subprocess, sys

R = Path(__file__).resolve().parents[1]
W = R.parents[1]
P = argparse.ArgumentParser()
P.add_argument('--stop-review', type=Path, required=True)
P.add_argument('--package', type=Path, required=True)
args = P.parse_args()
review_path=args.stop_review.resolve()
pkg=args.package.resolve()
assert review_path.is_relative_to(R/'records')
review=json.loads(review_path.read_text())
now=datetime.datetime.now(datetime.timezone.utc)
due=datetime.datetime(2026,12,10,7,49,12,tzinfo=datetime.timezone.utc)
actual=datetime.datetime.fromisoformat(review['actual_review_at'].replace('Z','+00:00'))
assert now >= actual >= due, 'A real due review must already have occurred.'
assert review['review_number'] >= 5
assert review['strict_movement'] is False
assert review['consecutive_reviews_without_movement'] >= 2
assert review['decision'].strip().lower().startswith(('stop ', 'stopped ')), 'No recorded stop decision.'
assert review['printed_statements'] == review['chapters'] == 0
assert review['tome_b_opened'] is False
assert (pkg/'KEY.txt').read_text().strip() == 'TOME_I_A', 'This script is confined to a supplied Tome A package.'
with (R/'INVENTORY.tsv').open(newline='') as f:
    inventory=list(csv.DictReader(f,delimiter='\t'))
assert len(inventory) == review['row_count'] == 10440
assert all(x['printed_label']=='not printed' and not x['statement'] and not x['place'] for x in inventory)
assert not (R/'TOME.tex').exists(), 'Refusing to overwrite any actual written text.'
assert not (R/'TOME_WITH_HIS_TEXT.tex').exists()

def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def create(rel,content):
    p=R/rel
    assert not p.exists(),p
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(content)
    return p

common=r'''\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=30mm]{geometry}
\usepackage[hidelinks]{hyperref}
\usepackage{hislayer}
\pdfextension mapfile{+lm.map}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.8em}
\hypersetup{pdftitle={Book I, Tome A: unfinished mathematical text}}
\begin{document}
\thispagestyle{empty}
{\large Book I, Tome A\par}
\vspace{1.2em}
{\LARGE Through the Trenches of the Elements\par}
\vspace{0.8em}
{\large Schemes, descent, representable functors,\par
duality and \'{e}tale cohomology\par}
\vspace{2em}
{\large\bfseries Unfinished mathematical text\par}
10 December 2026

\vspace{1em}
The original text of this edition is dedicated to the public domain under
CC0 1.0. This edition contains no quotation of copyrighted text.

\section*{State of this text}
No mathematical chapter has been admitted to this text. The tome is incomplete.
No theorem or proof is printed here, and this document makes no claim to provide
the completed volume.

\hispassage{front}
\section*{How this text was made}
This text is AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode,
December 2026. It records only its incomplete state; no human mathematical
review is recorded.

\vfill
\small No mathematical result is presented as published in this text.
\end{document}
'''
reader=r'''% The common source controls both editions.
\PassOptionsToPackage{on}{hislayer}
\input{TOME.tex}
'''
front=r'''\section*{Editorial note}
No passage from Grothendieck's manuscripts appears in this text: no mathematical
chapter has yet reached publication form.
'''
layer=r'''% Own zero-passage build adaptation, 10 December 2026.
% This is not the full archive transcription layer. The build guard requires
% an empty HIS_PASSAGES.tsv and zero admitted mathematical chapters.
% Only the requested front marker is supported; other passage IDs are errors.
\NeedsTeXFormat{LaTeX2e}
\ProvidesPackage{hislayer}[2026/12/10 zero-passage stop edition]
\newif\ifhislayer
\DeclareOption{on}{\hislayertrue}
\ProcessOptions\relax
\newcommand{\hispassage}[1]{%
  \ifhislayer
    \begingroup
    \def\requestedpassage{#1}\def\frontpassage{front}%
    \ifx\requestedpassage\frontpassage
      \input{his/front.tex}%
    \else
      \PackageError{hislayer}{This zero-passage build supports only front}{}%
    \fi
    \endgroup
  \fi}
\RequirePackage{environ}
\NewEnviron{withouthis}{\ifhislayer\else\BODY\fi}
\endinput
'''
created=[]
for rel,content in [('TOME.tex',common),('TOME_WITH_HIS_TEXT.tex',reader),
                    ('HIS_FRONT.tex',front),('tools/hislayer.sty',layer),
                    ('HIS_PASSAGES.tsv','id\tcote\tpage_file\tfirst_line\tlast_line\twhy\tcommentary\n'),
                    ('TOME_references.bib','% No bibliography entries: no mathematical text is printed.\n')]:
    created.append(create(rel,content))

# These wrappers run the supplied tools unchanged from the package argument.
# Their original code is not duplicated into the deliverable tree.
fill=r'''#!/usr/bin/env python3
"""Delegate to the supplied fill_his.py, without modifying it."""
from pathlib import Path
import runpy,sys
assert len(sys.argv)>=3, 'Usage: fill_his.py HIS_PASSAGES.tsv PACKAGE'
tool=Path(sys.argv[2]).resolve()/'tools/fill_his.py'
assert tool.exists() and tool.resolve()!=Path(__file__).resolve()
sys.argv[0]=str(tool)
runpy.run_path(str(tool),run_name='__main__')
'''
checker=r'''#!/usr/bin/env python3
"""Delegate to the supplied completion checker, without modifying it."""
from pathlib import Path
import runpy,sys
assert len(sys.argv)>=2, 'Usage: tome_done.py PACKAGE'
tool=Path(sys.argv[1]).resolve()/'tools/tome_done.py'
assert tool.exists() and tool.resolve()!=Path(__file__).resolve()
sys.argv[0]=str(tool)
runpy.run_path(str(tool),run_name='__main__')
'''
created.append(create('tools/fill_his.py',fill))
created.append(create('tools/tome_done.py',checker))

TMP=W/'work/tome_a_stop_build_readiness'
TMP.mkdir(parents=True,exist_ok=True)
LOG=R/'records/TOME_A_STOP_BUILD_LOGS'
LOG.mkdir(exist_ok=False)
RENDER=TMP/'edition_visuals'
RENDER.mkdir(exist_ok=False)
env=os.environ.copy()
env['TEXMF']='{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
env['TEXMFVAR']=str(TMP/'texmf-var')
env['TEXMFCONFIG']=str(TMP/'texmf-config')
env['TEXMFCACHE']=str(TMP/'texmf-cache')
env['TEXINPUTS']='./tools//:'
commands=[]
def run(command,label,cwd=R):
    start=utc()
    rr=subprocess.run(command,cwd=cwd,env=env,text=True,capture_output=True,timeout=50)
    (LOG/(label+'.stdout.txt')).write_text(rr.stdout)
    (LOG/(label+'.stderr.txt')).write_text(rr.stderr)
    commands.append({'started_at':start,'finished_at':utc(),'command':command,'cwd':str(cwd),'returncode':rr.returncode,
                     'stdout_sha256':sha(LOG/(label+'.stdout.txt')),'stderr_sha256':sha(LOG/(label+'.stderr.txt'))})
    assert rr.returncode==0,(label,rr.stdout[-2000:],rr.stderr[-1000:])
    return rr

fmt=TMP/'lualatex.fmt'
if not fmt.exists():
    run(['luahbtex','--ini','--jobname=lualatex','--progname=lualatex',
         '--interaction=nonstopmode','--halt-on-error','lualatex.ini'],'format',TMP)
run([sys.executable,'tools/fill_his.py','HIS_PASSAGES.tsv',str(pkg)],'fill_his')
checks=[]
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
    for passno in [1,2]:
        run(['lualatex','--fmt='+str(fmt),'--interaction=nonstopmode','--halt-on-error',stem+'.tex'],stem+'_pass'+str(passno))
        saved_log=LOG/(stem+'_pass'+str(passno)+'.log')
        saved_log.write_bytes((R/(stem+'.log')).read_bytes())
        text=(R/(stem+'.log')).read_text(errors='replace')
        widths=[float(x) for x in re.findall(r'Overfull \\hbox \(([0-9.]+)pt too wide',text)]
        check={'edition':stem,'pass':passno,'overfull_boxes':len(widths),
               'overfull_over_2pt':sum(x>2.0 for x in widths),'max_overfull_pt':max(widths,default=0),
               'missing_character_lines':[x for x in text.splitlines() if 'Missing character' in x],
               'native_opentype_loader_absent_fallback':'Error in luaotfload: reverting to OT1' in text,
               'log':str(saved_log.relative_to(R)),'log_sha256':sha(saved_log)}
        checks.append(check)
        assert not check['overfull_over_2pt'] and not check['missing_character_lines'],check
    run(['pdftoppm','-png','-r','120',str(R/(stem+'.pdf')),str(RENDER/(stem+'_page'))],stem+'_render')

check_result=run([sys.executable,'tools/tome_done.py',str(pkg)],'unchanged_tome_done')
assert check_result.stdout.rstrip().splitlines()[-1].startswith('not complete:'), 'A zero-chapter stop text cannot be complete.'
receipt={'created_at':utc(),'stopped_review':str(review_path.relative_to(R)),'stopped_review_sha256':sha(review_path),
         'edition_scope':'Editorial front matter only; zero mathematical chapters, statements and proofs.',
         'mathematical_completeness':False,'printed_mathematical_statements':0,'admitted_chapters':0,
         'inventory_modified':False,'progress_decision_made_by_this_script':False,
         'environment_adaptation':'Local LuaHBTeX format, explicit file-search paths, Type1 Latin Modern map; no source or checker altered.',
         'hislayer_adaptation':'Own front-only implementation, guarded by empty passage table and zero admitted chapters; no archive or fontspec loading.',
         'unchanged_supplied_tools':[{'path':str(pkg/'tools'/name),'sha256':sha(pkg/'tools'/name)} for name in ['fill_his.py','tome_done.py','hislayer.sty']],
         'created_source_files':[{'path':str(p.relative_to(R)),'sha256':sha(p)} for p in created],
         'commands':commands,'typesetting_checks':checks,
         'completion_checker_last_line':check_result.stdout.rstrip().splitlines()[-1],
         'pdfs':[{'path':stem+'.pdf','sha256':sha(R/(stem+'.pdf'))} for stem in ['TOME','TOME_WITH_HIS_TEXT']],
         'rendered_pages':[{'path':str(p),'sha256':sha(p)} for p in sorted(RENDER.glob('*.png'))],
         'visual_reading':'pending actual inspection by root; successful rendering is not visual review',
         'no_tome_b_access':True}
create('records/TOME_A_STOP_BUILD_RECEIPT.json',json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'built':True,'mathematical_completeness':False,'receipt':'records/TOME_A_STOP_BUILD_RECEIPT.json',
                  'checker':receipt['completion_checker_last_line'],'rendered_pages':[x['path'] for x in receipt['rendered_pages']]},indent=2))
