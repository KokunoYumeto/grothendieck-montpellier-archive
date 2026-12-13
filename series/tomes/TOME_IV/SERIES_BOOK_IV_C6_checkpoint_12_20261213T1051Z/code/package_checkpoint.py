"""Package all current own work, excluding input copies and earlier ZIPs."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib
import json
import re
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[2]
NUMBER=int(sys.argv[1])
name=f'SERIES_BOOK_IV_checkpoint_{NUMBER:02d}'
destination=ROOT/(name+'.zip')
if destination.exists():
    raise SystemExit('Refusing to overwrite an earlier checkpoint.')
directories=[ROOT/'TOME_IV']
analysis=ROOT/'work_analysis'
directories.extend(p for p in analysis.iterdir() if p.is_dir() and p.name not in {'tex_runtime','human_sources','human_source_cache','checkpoint_uploads'})
files=[]
excluded=[]
excluded_sources=[]
admitted_build_trees={
    'work_analysis/basis_triangles/chapter_build',
    'work_analysis/regular_figures/chapter_build',
    'work_analysis/incidence_order/chapter_build',
}
old_render_trees={
    'work_analysis/basis_triangles/chapter_final_visual',
    'work_analysis/regular_figures/chapter_final_visual',
}
if (ROOT/'TOME_IV/records/CONVOLUTION_MASTER_ASSEMBLY.json').is_file():
    old_render_trees.add('work_analysis/incidence_order/final_visual')
if (ROOT/'work_analysis/convolution_chapter/final_visual_bibliography/PAGE_IDENTITY_AND_PENDING_REVIEW.json').is_file():
    old_render_trees.add('work_analysis/convolution_chapter/final_visual')
if (ROOT/'work_analysis/convolution_chapter/final_visual_aliases/PAGE_IDENTITY_AND_PENDING_REVIEW.json').is_file():
    old_render_trees.add('work_analysis/convolution_chapter/final_visual_bibliography')
if (ROOT/'TOME_IV/records/PROFINITE_REQUIRED_COMMENTARY_PAGE_BINDING.json').is_file():
    old_render_trees.add('work_analysis/profinite_chapter/final_visual_after_reader_comment')
if (ROOT/'TOME_IV/records/PROFINITE_ADMISSION_RECEIPT.json').is_file():
    old_render_trees.add('work_analysis/convolution_chapter/final_visual_aliases')
    old_render_trees.add('work_analysis/pdf_review')
# Keep all conformal JSON, diff and written-review receipts while omitting
# superseded build/candidate copies and the first two render payloads.
conformal_copy_trees={
    'work_analysis/conformal_chapter/bibliography_tail_repair_01/before',
    'work_analysis/conformal_chapter/source_credit_intermediate_baseline',
    'work_analysis/conformal_chapter/layout_repair_01',
}
conformal_old_render_trees=set()
if (ROOT/'work_analysis/conformal_chapter/final_visual_03/FINAL_PAGE_BINDING_CANDIDATE.json').is_file():
    conformal_old_render_trees={
        'work_analysis/conformal_chapter/final_visual',
        'work_analysis/conformal_chapter/final_visual_02',
    }
    old_render_trees.update(conformal_old_render_trees)
if (ROOT/'work_analysis/conformal_quote_followup/coordinated_visual_01/PAGE_IDENTITY_AND_PENDING_REVIEW.json').is_file():
    conformal_old_render_trees.add('work_analysis/conformal_chapter/final_visual_03')
    old_render_trees.add('work_analysis/conformal_chapter/final_visual_03')
bounds=json.loads((ROOT/'TOME_IV/records/build/PAGE_BOUNDS.json').read_text())
# A completed derivative supplies exact old-payload exclusions, with byte guards.
# An unfinished working amendment never makes its predecessor obsolete here.
arithmetic_exclusions={}
arithmetic_amendment=ROOT/'work_analysis/arithmetic_chapter_amendment_01'
if (arithmetic_amendment/'AMENDMENT_COMPLETION_RECEIPT.json').is_file():
    x=json.loads((arithmetic_amendment/'CHECKPOINT_EXCLUSION_CANDIDATES.json').read_text())
    for item in x['exclude_payloads']:
        q=ROOT/item['path']
        assert q.is_file() and hashlib.sha256(q.read_bytes()).hexdigest()==item['sha256'],item['path']
        arithmetic_exclusions[item['path']]=item['reason']
def archival_copy_reason(path):
    relative=path.relative_to(ROOT)
    parts=relative.parts
    if relative.as_posix() in arithmetic_exclusions:
        return arithmetic_exclusions[relative.as_posix()]
    if parts[:3]==('work_analysis','arithmetic_chapter','assembly_versions'):
        if path.suffix=='.json' and re.search(r'(RECEIPT|SNAPSHOT|MANIFEST)',path.stem):
            return None
        return 'Superseded complete private arithmetic source/build copy; exact assembly deltas, hashes and actual snapshot/review receipts remain.'
    if relative.as_posix()=='work_analysis/arithmetic_source_recovery/presentation_addendum_01/RECONSTRUCTED_PRE_LAYOUT_733.tex':
        return 'Inverse-reconstructed earlier presentation copy; the complete exact operation diff, old/current hashes and explicit reconstruction limits remain.'
    if (len(parts)>3 and parts[:2]==('work_analysis','conformal_quote_followup')
            and parts[2].startswith('checker_') and parts[3] in {'book_view','source_overlay'}):
        return 'Private unchanged-checker input view; duplicate book inputs and linked original source payloads are excluded, while the wrapper, exact hashes, run receipts and logs are retained.'
    receipt_suffixes={'.diff','.md'}
    retained_receipt=(path.suffix in receipt_suffixes or (path.suffix=='.json' and re.search(r'(RECEIPT|BINDING|CHECK|AMENDMENT|AUDIT|FREEZE|MANIFEST|SNAPSHOT|REPAIR|CORRECTION)',path.stem)))
    if parts[:3]==('work_analysis','arithmetic_chapter_gates','reviewed_drafts_snapshot_01'):
        if path.suffix=='.diff' or (path.suffix=='.json' and path.stem.endswith('RECEIPT')):
            return None
        return 'Earlier full gate-draft or helper copy; original hashes, the actual review snapshot receipt, and exact field-by-field amendments are retained.'
    if (parts[:2]==('work_analysis','conformal_quote_followup')
            and path.name in {'08_conformal_PROPOSED.tex','08_conformal_WITH_CREDIT_PROPOSED.tex'}
            and (ROOT/'TOME_IV/records/conformal_quote_followup/CURRENT_SOURCE_BINDING.json').is_file()):
        return 'Applied complete proposal copy; current authoritative chapter and exact prose/credit diffs, hashes and actual approval receipts are retained.'
    if ('batch_84_torsors_extensions_00033_00036' in parts and 'proof_build' in parts
            and (any(x in parts for x in {'renders','print_renders'})
                 or path.name in {'INDEPENDENT_DERIVATIONS.pdf','INDEPENDENT_DERIVATIONS.aux','INDEPENDENT_DERIVATIONS.log','INDEPENDENT_DERIVATIONS.out','compilation.log','print_compile_1.log','print_compile_2.log'})):
        return 'Superseded proof-layout build or render payload; frozen mathematical source, exact layout diffs and actual PDF review receipts remain with the current print derivative.'
    if parts[:3]==('work_analysis','conformal_quote_followup','pre_root_wording_amendments'):
        if retained_receipt:
            return None
        return 'Earlier quotation-proposal or helper copy; the exact final delta, original hashes and actual review receipts are retained with the current proposed text.'
    if relative.as_posix()=='work_analysis/conformal_chapter/bibliography_tail_repair_01/before/candidate/CHAPTER_BIBLIOGRAPHY_RECORDS.json':
        return None
    if parts[:3]==('work_analysis','conformal_chapter','candidate_history') and retained_receipt:
        return None
    if any(relative.as_posix().startswith(x+'/') for x in conformal_copy_trees):
        if retained_receipt:
            return None
        return 'Superseded conformal candidate/build copy; actual receipt JSON, exact diffs and written reviews are retained with the current source and final03 build.'
    if any(relative.as_posix().startswith(x+'/') for x in conformal_old_render_trees) and 'bound_input' in parts:
        if retained_receipt:
            return None
        return 'Earlier conformal render input PDF/log; exact source, pixel and actual-view receipts and the final03 inputs remain retained.'
    if 'master_assembly_before' in parts or path.name=='build_before_reader_overlay.py':
        return 'Earlier master or reader-build adapter copy; current files and exact change/hash receipts are retained.'
    if any(part in {'candidate_history','chapter_history','source_history','assembly_history'} for part in parts):
        return 'Earlier candidate or manuscript state; current files and change/hash receipts are retained.'
    if any(part.endswith('_correction_before') for part in parts):
        return 'Rollback copy preceding a recorded correction; the exact diff, current source and original hashes are retained.'
    if 'FINAL_MATHEMATICAL_CANDIDATE_SNAPSHOT' in parts:
        return 'Duplicate frozen candidate copy; the exact matching current packet and audit hashes are retained.'
    if any(re.fullmatch(r'pre_chapter\d+_build',part) for part in parts) and path.suffix!='.json':
        return 'Earlier complete book build/source copy; its image identity and review receipts are retained.'
    if 'before' in parts and any(part.endswith('_admission_transaction') for part in parts):
        return 'Rollback copy of earlier authoritative tables; current tables and exact admission changes/hashes are retained.'
    if relative.parent.as_posix()=='work_analysis/convolution_chapter' and path.stem=='preview' and path.suffix!='.tex' and (ROOT/'TOME_IV/records/CONVOLUTION_MASTER_ASSEMBLY.json').is_file():
        return 'Superseded isolated convolution preview; the current complete master source/build and preview check records are retained.'
    if relative.parent.as_posix()=='work_analysis/profinite_chapter' and path.name.startswith('preview') and path.suffix!='.tex' and (ROOT/'TOME_IV/records/PROFINITE_ADMISSION_RECEIPT.json').is_file():
        return 'Superseded isolated profinite preview; current master source/build and exact private-build receipts are retained.'
    if relative.as_posix().startswith('work_analysis/profinite_chapter/final_visual/TOME_WITH_HIS_TEXT') and path.suffix=='.png' and (ROOT/'TOME_IV/records/PROFINITE_READER_COMMENTARY_REPAIR.json').is_file():
        return 'Reader image before the recorded duplicate-comment repair; current reader PDF, changed-page images and complete pixel/view chain are retained.'
    if any(relative.as_posix().startswith(x+'/') for x in admitted_build_trees) and path.suffix not in {'.json','.md'}:
        return 'Superseded isolated chapter preview/build; the current master build is retained.'
    if any(relative.as_posix().startswith(x+'/') for x in old_render_trees) and path.suffix=='.png':
        return 'Earlier book-render image; original actual-view and pixel-hash receipts are retained.'
    if parts[:2]==('work_analysis','pdf_review') and path.suffix=='.png':
        m=re.fullmatch(r'(TOME(?:_WITH_HIS_TEXT)?)_(contact_)?(\d{3})\.png',path.name)
        if not m or int(m[3])>bounds[m[1]]['pages']:
            return 'Earlier auxiliary rendered view; current complete page renders and exact visual receipts are retained.'
    return None
for directory in directories:
    for path in directory.rglob('*'):
        if path.is_file() and path.suffix not in {'.zip','.pyc'} and '__pycache__' not in path.parts:
            if 'source_views' in path.parts and path.suffix.lower() in {'.pdf','.png','.jpg','.jpeg','.webp','.txt','.html','.xml','.tex','.json'}:
                excluded_sources.append({'path':str(path.relative_to(ROOT)),'bytes':path.stat().st_size,
                  'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                  'reason':'Downloaded human source or whole-page rendering; citation, source hash and actual-read receipts are retained.'})
                continue
            reason=archival_copy_reason(path)
            if reason:
                excluded.append({'path':str(path.relative_to(ROOT)),'bytes':path.stat().st_size,
                  'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'reason':reason})
            else:files.append(path)
runtime=analysis/'tex_runtime'
for relative in ['tex_environment.json','RECEIPT.json','FORMAT_BUILD.txt','formats/lualatex.log']:
    path=runtime/relative
    if path.is_file():files.append(path)
out=ROOT/'TOME_IV'/(name+'_out.md')
if not out.is_file():raise SystemExit('Outgoing checkpoint note is required.')
payloads={p:p.read_bytes() for p in sorted(set(files))}
manifest={'checkpoint':name,'created_at':datetime.now(timezone.utc).isoformat(),
          'scope':'All current own deliverables and working packets; earlier manuscript/build/candidate copies are represented only by their hashes and review/change receipts. No original input tree, downloaded human source, font/package bytes, or earlier checkpoint ZIP.',
          'excluded_earlier_state_copies':excluded,
          'excluded_source_copies':excluded_sources,
          'files':[{'path':str(p.relative_to(ROOT)),'bytes':len(payloads[p]),
                    'sha256':hashlib.sha256(payloads[p]).hexdigest()} for p in sorted(payloads)]}
manifest_path=ROOT/'TOME_IV/records'/f'{name}_manifest.json'
manifest_path.write_text(json.dumps(manifest,indent=2)+'\n')
files.append(manifest_path)
payloads[manifest_path]=manifest_path.read_bytes()
with zipfile.ZipFile(destination,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
    for path in sorted(set(files)):
        archive.writestr(str(path.relative_to(ROOT)),payloads[path])
receipt={'path':str(destination),'bytes':destination.stat().st_size,
         'sha256':hashlib.sha256(destination.read_bytes()).hexdigest(),
         'file_count':len(set(files)),'created_at':manifest['created_at']}
(ROOT/'TOME_IV/records'/f'{name}_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
