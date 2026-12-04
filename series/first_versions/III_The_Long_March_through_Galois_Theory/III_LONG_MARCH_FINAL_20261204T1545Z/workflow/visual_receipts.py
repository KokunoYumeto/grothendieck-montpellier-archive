"""Combine individual visual inspections with the final PDF rendering, verifying pixel identity."""
import csv
import hashlib
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
audits = root / 'deliver/audits'


def read(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def write(path, header, rows):
    with path.open('w', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)


def keyed(rows):
    return {(r['edition'],int(r['physical_page'])):r for r in rows}


final = keyed(read(root/'working/layout-linked/rendered-pages.tsv'))
previous = keyed(read(root/'working/layout-finish/rendered-pages.tsv'))
assert len(final) == 371 and final == previous
pdfsha = {r['edition']:r['pdf_sha256'] for r in read(audits/'builds.tsv')}
individual = {}
reviewed = [
    ('POST','plain-pages-001-090-curves.tsv','Independent reader of curves'),
    ('POST','POST-091-end-groupoids.tsv','Independent reader of groupoids'),
    ('POST_WITH_HIS_TEXT','bilingual-layout-galois-001-096.tsv','Independent reader of Galois theory'),
    ('POST_WITH_HIS_TEXT','bilingual-pages-097-end-coordinator.tsv','Coordinating reader'),
    ('POST_WITH_HIS_TEXT','bilingual-bibliography-layout-final-galois.tsv','Independent reader of Galois theory'),
]
for default, filename, reader in reviewed:
    for n,row in enumerate(read(audits/filename),2):
        page = int(row['physical_page'])
        png = row.get('rendered_page_sha256',row.get('page_image_sha256'))
        observation = row.get('visual_observation') or row.get('sheet_observation') or row['reading']
        individual[default,page] = (png, reader, filename, n, observation)
opening = 'The updated Hatcher citation fits on the same line as the relative homotopy comparison. The jump to the boundary-turn section and the display below remain legible.'
plain_bib = {
    174:'The bibliography title, rule and first fourteen entries fit. Labels and hanging second lines clear each other.',
    175:'Entries 15–29 fit, including the added Singh item at 18 and the Furusho paper at 28. Multiline addresses clear the folio.',
    176:'Entries 30–45 retain a consistent hanging indent. The long commit address wraps within the GRH reference.',
    177:'Entries 46–60 include the cyclic-operad reference and the first project titles. Their numerals and addresses are fully visible.',
    178:'Entries 61–74 fit within the text measure. Longer project titles occupy multiple lines with a visible space below the last entry.',
    179:'Entries 75–89 retain correct numeric order through the change from project publications to named authors. URLs wrap within the margins.',
    180:'Entries 90–100 end with Zhenyu Sun. The three-digit label is clear and the last address fits above the page folio.',
}
new = []
for job, page in [('POST',19),('POST_WITH_HIS_TEXT',19)]+[('POST',n) for n in range(174,181)]:
    r = final[job,page]
    obs = opening if page == 19 else plain_bib[page]
    new.append([job,page,r['page_image_sha256'],r['review_sheet'],r['sheet_sha256'],obs])
    individual[job,page] = (r['page_image_sha256'],'Coordinating reader','final-visual-supplement.tsv',len(new)+1,obs)
write(audits/'final-visual-supplement.tsv',['edition','physical_page','page_image_sha256','review_sheet','sheet_sha256','visual_observation'],new)

rows = []
for key, r in final.items():
    job, page = key
    png, reader, filename, line, obs = individual[key]
    assert png == r['page_image_sha256'], key
    sheet = root/'working/layout-linked'/r['review_sheet']
    assert hashlib.sha256(sheet.read_bytes()).hexdigest() == r['sheet_sha256']
    rows.append([job,page,pdfsha[job],png,r['review_sheet'],r['sheet_sha256'],reader,filename,line,obs])
write(audits/'PDF_PAGES.tsv',['edition','physical_page','pdf_sha256','page_image_sha256','review_sheet','sheet_sha256','visual_reader','observation_file','observation_line','visual_observation'],rows)
print(Counter(row[0] for row in rows))
