#!/usr/bin/env python3
"""Exercise future page availability and pointer ingestion without TeX compilation.

Uses tiny synthetic page bodies and copies only edition configuration into a
TemporaryDirectory. No attached source text is copied into deliverables.
"""
from __future__ import annotations
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile


def write(path, fields, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(data)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--edition-dir',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--source-dir',type=Path,required=True)
    args=ap.parse_args(); edition=args.edition_dir.resolve(); src=args.source_dir.resolve()
    sys.path.insert(0,str(edition))
    spec=importlib.util.spec_from_file_location('edition_builder_audited',edition/'build_edition.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    source_rows=mod.rows(src/'records/PAGES.tsv')
    selected=[next(r for r in source_rows if r['cote']==c) for c in ('26','48')]
    results=[]
    def record(name,detail):results.append({'check':name,'result':'PASS','detail':detail})
    with tempfile.TemporaryDirectory(prefix='archive_builder_inputs_') as td:
        base=Path(td); conf=base/'edition'; inputs=base/'input';out=base/'output'
        conf.mkdir(); (conf/'reports').mkdir()
        for name in ('MAP.csv','NAMES.csv'):
            shutil.copyfile(edition/name,conf/name)
        shutil.copyfile(edition/'reports/MAP_TEXT_FLAGS.tsv',conf/'reports/MAP_TEXT_FLAGS.tsv')
        mod.HERE=conf
        write(inputs/'records/PAGES.tsv',list(selected[0]),selected)
        write(inputs/'records/COTES.tsv',['cote','edition_elsewhere'],[{'cote':r['cote'],'edition_elsewhere':''} for r in selected])
        write(inputs/'records/CREDITS.tsv',['layer','key','what it did','by'],[])
        write(inputs/'records/HELD.tsv',['page','why it is not in this package'],[])
        first,missing=selected
        for lang in ('fr','en'):
            p=inputs/'pages'/lang/first['cote']/(first['page']+'.tex');p.parent.mkdir(parents=True,exist_ok=True);p.write_text('Synthetic page for input validation.\n')
        ed=mod.Edition(inputs,out,None,'2026-12-02')
        assert ed.availability_counts=={'available':1,'not supplied':1}
        assert len(ed.unit_by_page)==2
        target=ed.build('I','FR_lecture')
        manifest=json.loads((out/'reports/I_FR_lecture.json').read_text())
        assert manifest['assigned_pages']==[first['page']]
        assert manifest['unavailable_recorded_pages']==[missing['page']]
        assert missing['page'] not in manifest['included_pages']
        record('recorded but absent pairs','All records remain map-validated; absent pair is reported and listed, not selected as available.')
        record('provided pair selection','Only the supplied FR+EN pair enters the body and assigned-page inventory.')
        lone=inputs/'pages/fr'/missing['cote']/(missing['page']+'.tex');lone.parent.mkdir(parents=True);lone.write_text('French-only fixture.\n')
        try:mod.Edition(inputs,out,None,'2026-12-02')
        except ValueError:
            diagnostic=mod.rows(out/'reports/SOURCE_DIAGNOSTICS.tsv')
            assert any(r['kind']=='incomplete language pair' for r in diagnostic)
        else:raise AssertionError('An incomplete pair was silently accepted')
        lone.unlink();record('incomplete language pair','Fails with an explicit SOURCE_DIAGNOSTICS row.')
        unknown=inputs/'pages/fr/999/999_scan002.tex';unknown.parent.mkdir(parents=True);unknown.write_text('Unrecorded fixture.\n')
        try:mod.Edition(inputs,out,None,'2026-12-02')
        except ValueError:
            diagnostic=mod.rows(out/'reports/SOURCE_DIAGNOSTICS.tsv')
            assert any(r['kind']=='unrecorded page file' for r in diagnostic)
        else:raise AssertionError('An unrecorded new page was silently ignored')
        unknown.unlink();record('unrecorded new page','Fails with an instruction to supply a matching PAGES record and MAP allocation.')
        ed=mod.Edition(inputs,out,None,'2026-12-02')
        text=ed.build('W','EN_reading').read_text()
        assert r'\EditionChapter{' not in text
        for line in text.splitlines():
            if 'Delzant' in line and r'\EditionPlanned' in line:
                assert 'external document not reproduced' in line and 'to come' not in line
                break
        else:raise AssertionError('Missing Delzant documentary ToC pointer')
        record('absent external document','Delzant appears as an external reference, not a future authorial text; no pointer-only body chapter is created.')
        for book,chapter,identities in [('III','III.3',[f'140-{n}' for n in range(1,5)]),('VI','VI.6',[f'157-{n}' for n in range(1,6)])]:
            text=ed.build(book,'EN_reading').read_text()
            assert r'\EditionChapter{'+chapter+'}' not in text
            assert 'Independent editions and documentary references' in text
            manifest=json.loads((out/'reports'/f'{book}_EN_reading.json').read_text())
            for cote in identities:
                assert any(p['cote']==cote and p['policy']=='independent_edition' for p in manifest['pointers'])
        record('independent editions','All nine archival parts receive ToC/backmatter references; neither III.3 nor VI.6 starts an empty body chapter.')
        # The root can be overridden one language at a time; missing overrides
        # fall back to the supplied source, never to an unrecorded new body.
        override=base/'override';p=override/'fr'/first['cote']/(first['page']+'.tex');p.parent.mkdir(parents=True);p.write_text('Prepared French override.\n')
        ed=mod.Edition(inputs,out,override,'2026-12-02')
        assert ed.source_paths[first['page'],'fr']==p
        assert ed.source_paths[first['page'],'en']==inputs/'pages/en'/first['cote']/(first['page']+'.tex')
        record('prepared page precedence','Prepared language override wins; other language falls back to the registered supplied source.')
    write(edition/'reports/BUILDER_INPUT_CHECKS.tsv',['check','result','detail'],results)
    print(json.dumps(results,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
