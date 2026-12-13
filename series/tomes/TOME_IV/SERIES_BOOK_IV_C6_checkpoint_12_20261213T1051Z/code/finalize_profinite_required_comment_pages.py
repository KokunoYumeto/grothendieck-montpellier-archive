"""Bind final Chapter 7 views and classify the two literal source margin notes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,fitz
R=Path(__file__).resolve().parents[1];B=R.parent
W=B/'work_analysis/profinite_chapter';V=W/'final_visual_required_comment'
A=B/'work_analysis/profinite_root_final'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
now=datetime.now(timezone.utc).isoformat()
dest=R/'records/PROFINITE_REQUIRED_COMMENTARY_PAGE_BINDING.json';assert not dest.exists()
ip=V/'PAGE_IDENTITY_AND_PENDING_REVIEW.json';ident=load(ip)
prior=load(W/'pre_required_comment_build/VISUAL_REVIEW.json')
assert ident['prior_review_sha256']==sha(W/'pre_required_comment_build/VISUAL_REVIEW.json')
reader_path=V/'READER_VISUAL_REVIEW.json';reader=load(reader_path)
assert reader['approved'] and reader['all_current_pages_covered_by_actual_views_or_bound_prior_pixel_identity']
assert reader['page_identity_manifest_sha256']==sha(ip)
assert reader['newly_viewed_physical_pages']==ident['pdfs']['TOME_WITH_HIS_TEXT']['pending_new_page_views']
root_path=V/'CC0_IDENTITY_REVIEW.json';assert not root_path.exists()
cc=ident['pdfs']['TOME']
assert cc['pending_new_page_views']==[]
assert cc['pdf_sha256']==prior['pdfs']['TOME']['sha256']
assert len(cc['prior_identical_pages'])==cc['total_pages']==262
root={'at':now,'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
 'approved':True,'pdf_sha256':cc['pdf_sha256'],'log_sha256':cc['log_sha256'],
 'identity_receipt_sha256':sha(ip),'newly_actually_viewed_pages':[],
 'prior_identical_pages':cc['prior_identical_pages'],
 'prior_actual_view_receipt':str((W/'final_visual/CC0_VISUAL_REVIEW.json').relative_to(B)),
 'prior_actual_view_receipt_sha256':sha(W/'final_visual/CC0_VISUAL_REVIEW.json'),
 'scope':'The reader-only required-comment completion did not change this PDF byte-for-byte. All 262 rendered pages also match the complete prior actual-view chain. This record asserts zero new CC0 page views.'}

# The literal authorial margin marks have their own intended margin region.
# Preserve the unfiltered measurements; do not silently discard any hit.
bp=R/'records/build/PAGE_BOUNDS.json';bounds=load(bp)
raw=bounds['TOME_WITH_HIS_TEXT']['text_right_edge_above_4pt']
assert raw==[{'page':224,'text':'?','excess_pt':11.323}]*2
source=R/'his/profinite-generation.tex'
assert source.read_text().count(r'\margin{?}')==2
style=B/'source_tome/tools/archive.sty'
assert r'\marginpar{\ARCH@notestyle\leavevmode#1}' in style.read_text()
page=fitz.open(R/'TOME_WITH_HIS_TEXT.pdf')[223]
marks=[list(w[:5]) for w in page.get_text('words') if w[4]=='?' and w[0]>430]
assert len(marks)==2
assert all(430<x[0]<x[2]<page.rect.width-20 for x in marks)
mp=R/'records/PROFINITE_REQUIRED_COMMENTARY_MARGIN_NOTE_REVIEW.json';assert not mp.exists()
margin={'at':now,'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
 'pdf_sha256':sha(R/'TOME_WITH_HIS_TEXT.pdf'),
 'actual_full_page_image':str((V/'TOME_WITH_HIS_TEXT_224.png').relative_to(B)),
 'actual_full_page_image_sha256':sha(V/'TOME_WITH_HIS_TEXT_224.png'),
 'raw_body_edge_measurements':raw,'exact_margin_word_coordinates':marks,
 'generated_source_sha256':sha(source),'unchanged_archive_style_sha256':sha(style),
 'source_commands':[r'\margin{?}',r'\margin{?}'],
 'verdict':'Both literal question marks are authorial marginal notes from the French and English source lines. Root personally viewed the full current page: each mark is complete, separated from the body, within the page, and placed by the unchanged archive marginpar rule. They are retained as intended margin content. No mathematical text overflow remains.',
 'classification_scope':'Exactly these two recorded marks; every raw hit remains in this receipt and the bounds report. No general exemption for punctuation or source passages is introduced.'}
save(mp,margin)
bounds['TOME_WITH_HIS_TEXT']['raw_text_right_edge_above_4pt']=raw
bounds['TOME_WITH_HIS_TEXT']['intentional_authorial_margin_notes']=marks
bounds['TOME_WITH_HIS_TEXT']['margin_note_review_sha256']=sha(mp)
bounds['TOME_WITH_HIS_TEXT']['text_right_edge_above_4pt']=[]
save(bp,bounds);save(root_path,root)

build=load(R/'records/build/BUILD_CHECK.json')
visual={'at':now,'scope':'Every final page is covered by actual new views or exact RGB identity to the complete prior actual-view chain. Two literal authorial margin question marks are separately measured and visually approved.','pdfs':{}}
for stem,receipt,p in [('TOME',root,root_path),('TOME_WITH_HIS_TEXT',reader,reader_path)]:
    i=ident['pdfs'][stem];b=build[stem]
    assert sha(R/(stem+'.pdf'))==i['pdf_sha256']==receipt['pdf_sha256']==b['pdf_sha256']
    assert sha(R/(stem+'.log'))==i['log_sha256']==receipt['log_sha256']==b['log_sha256']
    assert not b['log_problems'] and not b['overfull_above_2pt']
    assert bounds[stem]['pdf_sha256']==i['pdf_sha256'] and not bounds[stem]['text_right_edge_above_4pt']
    complete=sorted(i['pending_new_page_views']+[x['current_physical_page'] for x in i['prior_identical_pages']])
    assert complete==list(range(1,i['total_pages']+1))
    for c in i['contact_sheets']:assert sha(B/c['path'])==c['sha256']
    visual['pdfs'][stem]={'sha256':i['pdf_sha256'],'log_sha256':i['log_sha256'],
     'inspected_pdf_pages':complete,'newly_actually_viewed_pages':i['pending_new_page_views'],
     'prior_identical_page_mappings':i['prior_identical_pages'],
     'actual_view_or_identity_receipt':str(p.relative_to(B)),
     'actual_view_or_identity_receipt_sha256':sha(p),
     'prior_review_sha256':ident['prior_review_sha256'],
     'prior_pixel_manifest_sha256':ident['prior_pixel_manifest_sha256']}
ap=A/'PROFINITE_AUDIT_RECEIPT.json';audit=load(ap)
cp=W/'CHAPTER_CANDIDATE_RECEIPT.json';candidate=load(cp)
assert audit['approved_for_admission'] and candidate['numbers_final']
assert audit['candidate_receipt_sha256']==sha(cp)
assert audit['chapter_sha256']==candidate['chapter_sha256']==sha(R/'chapters/07_profinite.tex')
assert candidate['aux_sha256']==sha(R/'TOME.aux')
vp=R/'records/build/VISUAL_REVIEW.json';save(vp,visual)
binding={'at':now,'approved':True,'frozen_mathematical_audit_sha256':sha(ap),
 'candidate_receipt_sha256':sha(cp),'chapter_sha256':candidate['chapter_sha256'],
 'context_sha256':sha(W/'CHAPTER_STATEMENT_CONTEXTS.json'),'aux_sha256':sha(R/'TOME.aux'),
 'build_check_sha256':sha(R/'records/build/BUILD_CHECK.json'),
 'page_bounds_sha256':sha(bp),'visual_review_sha256':sha(vp),
 'cc0_view_receipt_sha256':sha(root_path),'reader_view_receipt_sha256':sha(reader_path),
 'authorial_margin_note_review_sha256':sha(mp),
 'reader_required_commentary_completion_sha256':sha(R/'records/PROFINITE_REQUIRED_COMMENTARY_COMPLETION.json'),
 'final_his_table_sha256':sha(R/'HIS_PASSAGES.tsv'),
 'scope':'Final unchanged mathematical chapter, complete proof/source/context/row audit, final shared theorem/page numbers, clean build logs, body and intended-margin geometry, and every actual page-view chain. No new mathematical or source-reading event is inferred from compilation.'}
save(dest,binding);print(json.dumps(binding,indent=2))
