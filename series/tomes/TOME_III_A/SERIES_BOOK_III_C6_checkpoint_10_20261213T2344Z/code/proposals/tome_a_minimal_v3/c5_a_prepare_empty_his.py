#!/usr/bin/env python3
"""Proposed initial HIS preparation: original front, zero selected passages.

Run only after root adopts and reviews HIS_FRONT.tex. This executes the exact
supplied A generator in a private stage, verifies its output, and creates only
the previously absent authored his/front.tex. It is not a transcription task.
"""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,shutil,subprocess,sys

sys.dont_write_bytecode=True
A=Path(__file__).resolve().parents[3]
AUX=Path('/workspace/library-files/SERIES_BOOK_III_C5_auxiliary')
SOURCE_ROOT=AUX/'tome_a_inputs'
GENERATOR=SOURCE_ROOT/'tools/fill_his.py'
GENERATOR_SHA='fc96116158996a2011ccfb0d59c8c0fe59a3afaf8b15d51dd98f2a6f70e3835c'
AUTHOR='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / a_inventory_ops (agent theta_explicit_fresh)'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--execute',action='store_true');p.add_argument('--root-authorized',action='store_true')
    p.add_argument('--identity',required=True);p.add_argument('--receipt',type=Path,required=True)
    args=p.parse_args();assert args.execute and args.root_authorized and args.identity
    table=A/'HIS_PASSAGES.tsv';front=A/'HIS_FRONT.tex';dest=A/'his/front.tex'
    assert front.is_file() and not front.is_symlink() and not dest.exists() and not args.receipt.exists()
    with table.open(newline='') as f:
        rows=csv.DictReader(f,delimiter='\t')
        assert rows.fieldnames==['id','cote','page_file','first_line','last_line','why','commentary']
        assert list(rows)==[], 'This guarded initial profile accepts no selected manuscript passages.'
    assert sha(GENERATOR)==GENERATOR_SHA
    hashes={str(table):sha(table),str(front):sha(front),str(GENERATOR):sha(GENERATOR)}
    started=datetime.now(timezone.utc).isoformat();tag=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')
    stage=AUX/'tome_a_his_preparation'/tag;assert not stage.exists();stage.mkdir(parents=True)
    command=[sys.executable,'-I','-B',str(GENERATOR),str(table),str(SOURCE_ROOT)]
    proc=subprocess.run(command,cwd=stage,capture_output=True,text=True)
    stdout=stage/'fill_his.stdout';stderr=stage/'fill_his.stderr';stdout.write_text(proc.stdout);stderr.write_text(proc.stderr)
    assert proc.returncode==0,(proc.returncode,proc.stdout,proc.stderr)
    generated=stage/'his/front.tex'
    assert sorted(p.name for p in (stage/'his').iterdir())==['front.tex']
    assert sha(generated)==hashes[str(front)] and proc.stdout.strip()=='0 passages written to his/, and his/front.tex'
    assert all(sha(Path(path))==digest for path,digest in hashes.items())
    dest.parent.mkdir(exist_ok=True)
    with generated.open('rb') as source,dest.open('xb') as output:shutil.copyfileobj(source,output,1024*1024)
    assert sha(dest)==sha(front)
    args.receipt.parent.mkdir(parents=True,exist_ok=True)
    receipt=dict(schema='C5_A_EMPTY_HIS_PREPARATION_1',started_at_utc=started,completed_at_utc=datetime.now(timezone.utc).isoformat(),execution_identity=args.identity,driver_author=AUTHOR,
        completed=True,selected_passage_count=0,generator=str(GENERATOR),generator_sha256=GENERATOR_SHA,generator_command=command,generator_cwd=str(stage),generator_exit_code=proc.returncode,
        stdout=proc.stdout,stderr=proc.stderr,stdout_path=str(stdout),stdout_sha256=sha(stdout),stderr_path=str(stderr),stderr_sha256=sha(stderr),
        passage_table=str(table),passage_table_sha256=sha(table),HIS_FRONT=str(front),HIS_FRONT_sha256=sha(front),generated_front=str(dest),generated_front_sha256=sha(dest),
        source_root=str(SOURCE_ROOT),source_root_scope='Selective supplied A input root; no claim that its full manuscript corpora have been extracted.',
        source_page_read_scope='Zero passage rows imply zero calls to the supplied generator page-reading function. This is a deterministic empty-input code-path observation, not an operating-system file-access trace.',
        input_files_unchanged=True,canonical_files_created=[str(dest)],canonical_files_overwritten=[],transcription_credit=0,translation_credit=0,mathematical_credit=0,actual_pdf_views=0,
        limitation='This initial empty-selection profile must not be used to approve or generate later selected passages. Those require exact source pages, locators, commentary and their own reviewed generation binding.')
    with args.receipt.open('x') as f:json.dump(receipt,f,ensure_ascii=False,indent=2);f.write('\n')
    print(json.dumps(dict(receipt=str(args.receipt),sha256=sha(args.receipt),selected_passages=0,generated_front_sha256=sha(dest)),indent=2))
if __name__=='__main__':main()
