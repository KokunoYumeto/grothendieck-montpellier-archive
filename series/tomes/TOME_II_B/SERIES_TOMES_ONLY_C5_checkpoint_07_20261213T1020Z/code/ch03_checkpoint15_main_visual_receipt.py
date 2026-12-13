"""Record completed model inspection and exact layout-only source transformations."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json

R=Path(__file__).resolve().parents[1]
out=R/'records/layout/ch03_checkpoint15/MAIN_VISUAL_REVIEW.json';assert not out.exists()
render=json.loads((out.parent/'PAGE_COMPARISON.json').read_text())
main=next(x for x in render['results'] if x['edition']=='TOME')
assert hashlib.sha256((R/'TOME.pdf').read_bytes()).hexdigest()==main['sha256']
before=(R/'records/history/ch03_before_author_year_suffix_fix/chapters/03_surface_zero_cycles.tex').read_text()
expected=before.replace(r'\section{Proposed surface argument: verification incomplete}',
  '\\section{Proposed surface argument}\n\\begingroup\n\\setlength{\\emergencystretch}{3em}')
expected=expected.replace(r'Adding a contractible presentation \(C\xrightarrow{1}C\) leaves',
 'Adding a contractible presentation\n\\[\n C\\xrightarrow{1}C\n\\]\nleaves')
expected=expected.replace('For \\(\\kappa<2\\), the integral Bloch--Kas--Lieberman theorem\napplies as in the initial reduction. Otherwise pass to a minimal\ngeneral-type model \\(X_0\\).',
 'When \\(\\kappa<2\\), we apply the integral theorem of Bloch,\nKas and Lieberman as in the initial reduction. Otherwise pass to a\nminimal general-type model \\(X_0\\).')
expected=expected.rstrip()+'\n\\par\\endgroup\n'
current=(R/'chapters/03_surface_zero_cycles.tex').read_text()
assert expected==current
log=json.loads((R/'records/BUILD_REPORT.json').read_text())
assert all(not log[n][k] for n in log for k in ['horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'])
checker=(R/'logs/tome_done_checkpoint15.txt').read_text().strip();assert checker=='complete'
d={'created_utc':datetime.now(timezone.utc).isoformat(),
 'reviewer':'/root; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; no human check',
 'pdf_sha256':main['sha256'],'physical_pages':335,
 'all_contact_pages_actually_viewed':main['rendered_pages'],
 'contact_images_actually_viewed':main['contact_parts'],
 'additional_full_size_pages_actually_viewed':[247,248,278,283,287,306],
 'extra_new_findings_page_actually_viewed':17,
 'extra_image':'records/layout/ch03_checkpoint15/extra_TOME/TOME_p17.png',
 'distinct_pages_actually_viewed':len(set(main['rendered_pages']+[17])),
 'observations':['All proposed-surface pages, physical278–308, inspected in contact images; dense displayed expressions and tables fit their columns.',
  'The explicit OPEN status is visible before both leading proposals and at the global Chow and motivic declarations; no cropping of status or theorem numbers.',
  'Supertrace citation paragraph and cofactor presentation now fit; prior overflow pages were inspected.',
  'The source norm and volume formulas, conjugation and positive coefficient are visible across physical247–248.',
  'New findings physical14–17 retain the four OPEN global qualifications, exact local scopes and proof-page references.',
  'Bibliography sample physical332–335 displays valid aa/ab year suffixes and no malformed brace label.',
  'Whole-document samples show consistent margins, headings and mathematical fonts; no clipping or collisions observed.'],
 'layout_defects_observed':[],
 'source_transform_verification':{'exact_reconstruction_from_pre_layout_snapshot':True,
  'current_source_sha256':hashlib.sha256(current.encode()).hexdigest(),
  'changes':'Only shortened heading, displayed pre-existing contractible formula, local emergency-stretch group and equivalent first proof sentence. No mathematical expression or hypothesis changed; earlier19-proof byte-preservation receipt is explicitly snapshot-specific.'},
 'build_report':log,'mechanical_checker':checker,
 'limits':'Rendered-page visual check and mechanical checker do not certify mathematical completeness. Reader-edition review and exact master application are separate. Chapter3 remains unadmitted at this receipt.'}
out.write_text(json.dumps(d,indent=2)+'\n')
print(json.dumps({'receipt':str(out.relative_to(R)),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'pages':d['distinct_pages_actually_viewed']},indent=2))
