"""Record root's actual rendered-page review of the first Chapter4 sections."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re

root=Path(__file__).resolve().parents[1]
out=root/'records/layout/ch04_initial_sections'
receipt=out/'VISUAL_REVIEW.json'
assert not receipt.exists()
render=json.loads((out/'RENDER_COMPARISON.json').read_text())
buildpath=root/'records/BUILD_REPORT.json'
build=json.loads(buildpath.read_text())
now=datetime.now(timezone.utc).isoformat()
result={'utc':now,'actor':'TOME_II_B; /root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human verification',
        'status':'passed at the current partial-chapter scope',
        'method':'All 18 contact sheets actually opened and visually inspected. Every changed page and a whole-book sample were included. Four corrected-overflow pages were also opened individually at the full rendered size.',
        'editions':{},'chapter_admitted':False}
for name,data in render['editions'].items():
    pdf=root/(name+'.pdf')
    assert hashlib.sha256(pdf.read_bytes()).hexdigest()==data['pdf_sha256']
    log=(root/(name+'.log')).read_text(errors='replace')
    h=[float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)',log)]
    assert not [x for x in h if x>2]
    assert 'Overfull \\vbox' not in log and 'Missing character:' not in log
    result['editions'][name]={'pdf_sha256':data['pdf_sha256'],'pages':data['new_pages'],
        'prior_identical_pages':len(data['identical_pages']),
        'changed_pages_reviewed':data['changed_pages'],'sample_reviewed':data['spread_sample'],
        'contacts_reviewed':data['contacts'],
        'individually_reviewed':([313,315] if name=='TOME' else [318,320]),
        'before_overflows_above_2pt':[21.10875,2.68362,17.00229],
        'after_overflows_above_2pt':[],'after_all_horizontal_overflows':h,
        'missing_characters':0,'vertical_overflows':0,'unresolved_references':0,
        'findings':'Headers, page boundaries, displays, equation numbers, proof endings, references and bibliography margins are legible and unclipped. Earlier body-page changes are bibliography year-letter changes after the new FGA/SGA entries. No additional visual defect identified.'}
    build[name]['visual_review']='passed; records/layout/ch04_initial_sections/VISUAL_REVIEW.json'
with receipt.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
with (out/'BUILD_REPORT_BEFORE_VISUAL_ACCEPTANCE.json').open('x') as f:
    f.write(buildpath.read_text())
buildpath.write_text(json.dumps(build,indent=2)+'\n')
with (root/'REPORT.md').open('a') as f:
    f.write(f'\n## {now} — Chapter4 first-section typesetting gate\n\nBoth editions compile and pass the current partial-section visual check:344 main pages and349 reader pages. The first build had three horizontal overflows above2pt in each edition (21.10875,2.68362,17.00229pt); after prose line-breaking repairs there are none. Neither edition has missing characters, vertical overflows or unresolved references. All693 current pages were compared with the admitted Chapter1–3 baseline:303 main and308 reader pages are pixel-identical. All41 changed pages in each edition, plus a spread sample, were rendered and actually viewed across18 contact sheets. The repaired overflow pages were additionally inspected individually. The remaining small horizontal overflows are at most1.78029pt. This is a layout gate for the current Chapter4 sections, not a Chapter4 admission or a complete-tome claim.\n')
print(json.dumps({'utc':now,'status':'passed','pages':[344,349],'changed_pages_reviewed':[41,41]},indent=2))
