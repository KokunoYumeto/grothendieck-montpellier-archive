#!/usr/bin/env python3
"""Compare actual PDF glyph/path inventories for plain and diagnostic builds."""
from pathlib import Path
import argparse,collections,csv,hashlib,json
import fitz

def glyphs(page):
    return collections.Counter((s['font'],c[0],c[1]) for s in page.get_texttrace() for c in s['chars'])

def drawings(page):
    return collections.Counter((d['type'],d.get('fill'),d.get('color'),round(d.get('width') or 0,4),
                                tuple(round(x,3) for x in d['rect']),tuple(str(x) for x in d['items']))
                               for d in page.get_drawings())

def comparison(a,b):
    left,right=fitz.open(a),fitz.open(b);changes=[]
    if len(left)!=len(right):return dict(left_pages=len(left),right_pages=len(right),page_count_mismatch=True,changes=[])
    for i in range(len(left)):
        ga,gb=glyphs(left[i]),glyphs(right[i]);da,db=drawings(left[i]),drawings(right[i])
        added,removed=gb-ga,ga-gb;dadded,dremoved=db-da,da-db
        if added or removed or dadded or dremoved:
            changes.append(dict(physical_page=i+1,added_glyphs=sum(added.values()),removed_glyphs=sum(removed.values()),
                                added_paths=sum(dadded.values()),removed_paths=sum(dremoved.values()),
                                added_unicode=''.join(chr(k[1])*n for k,n in added.items()),
                                removed_unicode=''.join(chr(k[1])*n for k,n in removed.items())))
    return dict(left_pages=len(left),right_pages=len(right),page_count_mismatch=False,changes=changes)

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--plain',type=Path,required=True)
    p.add_argument('--diagnostic',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    builds=[];environments=[]
    for plain in sorted(a.plain.glob('*/*.pdf')):
        name=plain.stem;diagnostic=a.diagnostic/name/plain.name;baseline=a.baseline/plain.name
        if not diagnostic.exists():continue
        inventory=json.loads((a.diagnostic/name/'inventory.json').read_text());byid={r['audit_id']:r for r in inventory}
        measured=list(csv.DictReader((a.diagnostic/name/(name+'.alignment-ink.tsv')).open(),delimiter='\t'))
        parity=comparison(plain,diagnostic);delta=comparison(baseline,plain)
        builds.append(dict(book=name,plain_pdf_sha256=sha(plain),diagnostic_pdf_sha256=sha(diagnostic),baseline_pdf_sha256=sha(baseline),
                           actual_pdf_plain_vs_diagnostic=parity,actual_pdf_baseline_vs_plain=delta))
        for row in measured:
            source=byid[row['id']];pages={int(x) for x in row['physical_pages'].split(',') if x}
            changes=[x for x in parity['changes'] if x['physical_page'] in pages]
            environments.append(dict(book=name,audit_id=row['id'],file=source['file'],source_line=source['line'],
                uncertainty_marks=source['unsure_marks']+source['illegible_marks'],
                maximum_constructed_glyphs=int(row['maximum_constructed_glyphs']),shipped_glyphs=int(row['shipped_glyphs']),
                missing_from_maximum=int(row['missing_from_maximum']),physical_pages=row['physical_pages'],
                plain_pdf_page_glyph_and_vector_parity='pass' if not changes and not parity['page_count_mismatch'] else 'fail'))
    failures=[r for r in environments if r['shipped_glyphs']<1 or r['missing_from_maximum'] or r['plain_pdf_page_glyph_and_vector_parity']!='pass']
    whole_parity_faults=[b['book'] for b in builds if b['actual_pdf_plain_vs_diagnostic']['changes'] or b['actual_pdf_plain_vs_diagnostic']['page_count_mismatch']]
    result=dict(scope='All69source-canceled aligned/alignedat environments, including29without uncertain/illegible marks. Diagnostic attributes add no groups, boxes or glyphs. Because instrumentation perturbed the old bug, the plain PDF must independently match the diagnostic PDF.',
                books=len(builds),environments=len(environments),environments_without_uncertainty=sum(r['uncertainty_marks']==0 for r in environments),
                glyphs_constructed=sum(r['maximum_constructed_glyphs'] for r in environments),glyphs_shipped=sum(r['shipped_glyphs'] for r in environments),
                failures=failures,whole_pdf_parity_faults=whole_parity_faults,builds=builds)
    (a.output/'CANCELED_ALIGNMENT_INK.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    with (a.output/'CANCELED_ALIGNMENT_INK.tsv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(environments[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(environments)
    print(json.dumps({k:v for k,v in result.items() if k not in ('builds','scope')}))
    if len(environments)!=69 or failures or whole_parity_faults:raise SystemExit(1)
if __name__=='__main__':main()
