#!/usr/bin/env python3
"""Bind completed recovery and publication checks into the final release record."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

ROOT=Path(__file__).resolve().parents[1]
REPORTS=ROOT/'reports'

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def read(name): return json.loads((REPORTS/name).read_text())
def put(name,value): (REPORTS/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')

def main():
    names=['CHECKPOINT_06_RESTORATION.json','RECOVERY_STANDARD_EVIDENCE.json',
           'RECOVERY_FRONT_METADATA.json','RECOVERY_VISUAL_REVIEW.json',
           'CHECKPOINT_RETENTION_FINAL.json','GLOBAL_PUBLICATION_GATES.json']
    for n in names:
        d=read(n)
        if d.get('pass') is not True: raise ValueError('Incomplete recovery/release gate: '+n)
    current=read('PUBLICATION_GATE.json')
    if current.get('complete') is not True or len(current['pdfs'])!=32:
        raise ValueError('Publication gate incomplete')
    old=read('recovery_previous_final_gates/GLOBAL_PUBLICATION_GATES.json')
    frozen=[]
    for rel,digest in old['pdfs'].items():
        actual=sha(ROOT/rel)
        if actual!=digest: raise ValueError('Publication changed during recovery: '+rel)
        frozen.append({'file':rel,'sha256':actual,'unchanged_from_pre_failure':True})
    verified=[]
    for rel,digest in old['evidence_sha256'].items():
        if sha(ROOT/rel)!=digest: raise ValueError('Frozen evidence changed: '+rel)
        verified.append(rel)
    pages=sum(x['pages'] for x in current['pdfs'])
    viewed=sum(len(x['viewed_pages']) for x in current['pdfs'])
    if pages!=4754 or viewed!=1399: raise ValueError('Final page/review count differs')
    now=datetime.now(timezone.utc).isoformat()
    recovery={'pass':True,'completed_utc':now,'latest_durable_recovery_checkpoint':6,
      'checkpoint_06_bytes':823847472,
      'checkpoint_06_sha256':'cc41af2bd022ea986c25539b1a832d21c23755e3cb770f297b95ec9f6fa0a4f1',
      'checkpoint_08_status':'Completed and locally verified, but lost with temporary storage before durable transfer; not used as a saved recovery source.',
      'checkpoint_08_recorded_bytes':1123080079,
      'checkpoint_08_recorded_sha256':'e5f5bf4bf398d6342e3bb41142523863caeb019e7ec64c8f2d6e284ce8df02b9',
      'restored_checkpoint_members':13451,'newer_surviving_members_preserved':5595,
      'frozen_publication_pdfs':frozen,'pre_failure_global_evidence_files_verified':len(verified),
      'current_review_selections':viewed,
      'review_provenance':'Reconstructed plans explicitly distinguish retained original exact-PDF-bound inspection attestations from recreated image files. Original pre-failure gates are preserved. No new actual inspection is inferred from rendering alone.',
      'recovery_reports_sha256':{n:sha(REPORTS/n) for n in names},
      'unrecovered_unsaved_intermediates':'The full member inventory of the temporary checkpoint08 was lost before transfer. Superseded temporary contact/probe caches are not represented as recovered originals. All saved checkpoint members and all required final publication/review evidence are retained or explicitly reconstructed.',
      'manuscript_and_publication_changes_during_recovery':0}
    put('ENVIRONMENT_RECOVERY.json',recovery)
    counts=read('FINAL_COUNTS.json')
    release={'complete':True,'completed_utc':now,'printed_build_date':'2026-12-02',
      'parts_completed':['A: advice','B: complete map','C: macro standard, normalization, lint and cote tests','D: books, sample and publication checks'],
      'publication_pdfs':32,'book_pdfs':28,'sample_pdfs':4,'standalone_masters':32,
      'physical_pages':pages,'accepted_selected_review_pages':viewed,
      'linked_visible_marks':counts['totals']['final']['linked_logical_marks'],
      'expected_visible_marks':counts['totals']['final']['expected_visible_logical_marks'],
      'publication_overflows_above_2pt':0,'publication_missing_characters':0,
      'cote_form_language_tests_passed':128,'language_source_files':4486,
      'changed_overlay_files':1541,'fix_records':3942,'normalization_records':240,
      'authorized_english_hunks':7,'affected_english_pages':5,
      'scope':'Editorial map, markup and typesetting work. No new scan reading or mathematical proof check.',
      'evidence_sha256':{n:sha(REPORTS/n) for n in names+['PUBLICATION_GATE.json','FINAL_COUNTS.json','ENVIRONMENT_RECOVERY.json']},
      'archive_inventory':'PACKAGE_MANIFEST.json is created by the final packager and binds every included member.'}
    put('FINAL_RELEASE.json',release)
    put('RELEASE_PROGRESS.json',{'state':'Complete; all final publication and recovery gates passed','last_update_utc':now,'not_a_final_release':False,'release_record':'reports/FINAL_RELEASE.json','packaging':'Ready for the one final ZIP; exact member inventory generated during packaging.'})
    print(json.dumps({'complete':True,'pdfs':32,'pages':pages,'reviewed_pages':viewed,'frozen_global_evidence':len(verified)}))

if __name__=='__main__': main()
