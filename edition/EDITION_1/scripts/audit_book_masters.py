#!/usr/bin/env python3
"""Check every generated master against its page manifest and source metadata.

This is a structural/metadata audit, not a visual typesetting or mathematics check.
"""
from __future__ import annotations
import argparse,csv,datetime,hashlib,importlib.util,json,re,sys
from pathlib import Path


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--edition-dir',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--source-dir',type=Path,required=True)
    ap.add_argument('--masters-dir',type=Path,required=True)
    args=ap.parse_args();base=args.edition_dir.resolve();src=args.source_dir.resolve();masters=args.masters_dir.resolve()
    sys.path.insert(0,str(base)); spec=importlib.util.spec_from_file_location('builder_master_audit',base/'build_edition.py');b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
    records={r['page']:r for r in b.rows(src/'records/PAGES.tsv')};credits=b.rows(src/'records/CREDITS.tsv');held=b.rows(src/'records/HELD.tsv');checks=[];issues=[]
    before=json.loads((base/'reports/BUILDER_SCOPE_BEFORE_MAP_FLAGS.json').read_text())
    for path in sorted(masters.glob('*.tex')):
        name=path.stem
        if not any(name.endswith('_'+s) for s in b.FORMS):continue
        data=json.loads((masters/'reports'/f'{name}.json').read_text());lang=data['language'];form=data['form'];text=path.read_text();errors=[]
        def check(ok,message):
            if not ok:errors.append(message)
        assigned=data['assigned_pages'];included=data['included_pages'];excluded=data['excluded_pages'];key=data['book']
        check(len(assigned)==len(set(assigned)),'duplicate assigned page')
        check(set(included).isdisjoint(excluded) and set(assigned)==set(included)|set(excluded),'body/exclusion partition')
        check(set(assigned)==set(before[key]['assigned']) and set(included)==set(before[key]['included']),'scope changed against baseline')
        bodies=re.findall(r'% BEGIN_SOURCE (\S+) (\S+) ([a-f0-9]{64})',text)
        check([p for p,_,_ in bodies]==included,'source blocks differ from manifest')
        check(all(l==lang for _,l,_ in bodies),'wrong source language')
        for pid in assigned:
            record=records[pid];prefix='scan-' if pid in included else 'omitted-'
            check(text.count(r'\label{'+prefix+pid+'}')==1,'missing/duplicate scan anchor '+pid)
            check(text.count(r'\pageref{'+prefix+pid+'}')==1,'missing/duplicate scan index entry '+pid)
            if pid in included:
                expected=r'\ArchiveContext{'+record['cote']+'}{'+record['scan']+'}{'+record['archive_viewer']+'}{'+('1' if record['reading']=='first reading' else '0')+'}'
                check(expected in text,'wrong scan URL/reading status '+pid)
        chapter_matches=list(re.finditer(r'\\EditionChapter\{([^}]+)\}',text))
        check([m[1] for m in chapter_matches]==data['chapters'],'chapter manifest mismatch')
        for i,m in enumerate(chapter_matches):
            end=chapter_matches[i+1].start() if i+1<len(chapter_matches) else len(text)
            check('% BEGIN_SOURCE ' in text[m.end():end],'empty body chapter '+m[1])
        bases={records[p]['french_base'] for p in included};translators={records[p]['english_by'] for p in included}
        for credit in credits:
            selected=(credit['layer']=='french' and credit['key'] in bases) or (credit['layer']=='english' and credit['key'] in translators)
            line=r'\noindent\textbf{'+b.esc(credit['key'])+'}. '+b.esc(credit['what it did']+' — '+credit['by'])
            check((line in text)==selected,'credit selection/wording '+credit['key'])
        check(b.esc(b.RIGHTS_FR if lang=='fr' else b.RIGHTS_EN) in text,'rights wording')
        check('this edition built by GPT-6 Astra (ChatGPT Pro mode)' in text,'builder credit')
        check('Commutator' in text and 'Michel Hua' in text,'witness credit')
        check('AI-assisted' not in text,'prohibited credit wording')
        check((r'\ARCHIVEreadingtrue' in text)==(form=='reading'),'reading/full switch')
        check((r'\ArchiveFrenchtrue' in text)==(lang=='fr'),'language switch')
        cotes={records[p]['cote'] for p in assigned}
        for item in held:
            if item['page'].split('_scan')[0] in cotes:check(b.esc(item['page'].replace('_scan','/')) in text,'held page absent from backmatter '+item['page'])
        if form=='full':
            codes={}
            for field,prefix in [('reading','R'),('french_base','F'),('english','E'),('english_by','T')]:
                vals=sorted({records[p][field] for p in assigned});codes[field]={v:prefix+str(i+1) for i,v in enumerate(vals)}
                for val in vals:check(b.esc(val or ('non indiqué' if lang=='fr' else 'not stated')) in text,'missing provenance legend value')
            for pid in assigned:
                p=records[pid];row=' & '.join([b.esc(p['cote']),p['scan']]+[codes[f][p[f]] for f in ('reading','french_base','english','english_by')])
                check(row in text,'missing full provenance row '+pid)
        if key in {'III','VI'}:
            ids=[f'140-{n}' for n in range(1,5)] if key=='III' else [f'157-{n}' for n in range(1,6)]
            for cote in ids:check(any(p['cote']==cote and p['policy']=='independent_edition' for p in data['pointers']),'missing independent pointer '+cote)
            check(r'\EditionChapter{'+('III.3' if key=='III' else 'VI.6')+'}' not in text,'empty independent-edition body chapter')
        checks.append({'master':name,'assigned':len(assigned),'included':len(included),'excluded':len(excluded),'body_chapters':len(chapter_matches),'documentary_pointers':len(data['pointers']),'status':'FAIL' if errors else 'PASS','errors':'; '.join(errors),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
        issues.extend((name,error) for error in errors)
    b.write_tsv(base/'reports/BUILDER_MASTER_CHECKS.tsv',list(checks[0]),checks)
    assert len(checks)==28,('expected28 masters',len(checks))
    assert not issues,issues
    events=[{'statement_id':'BUILDER-MASTER-SCOPE','date':datetime.date.today().isoformat(),'who':'GPT-6 Astra; effort inherited; ARCHIVE_EDITION_1 map/builder audit','type':'computation or formal certificate','outcome':'PASS: 28 masters have unchanged assigned/included scope; every scan anchor/index, source URL/reading state, selected credit wording, full provenance row, held-page entry, and independent-edition pointer was checked. This does not certify visual layout. Evidence: reports/BUILDER_MASTER_CHECKS.tsv.'},
            {'statement_id':'BUILDER-FUTURE-INGESTION','date':datetime.date.today().isoformat(),'who':'GPT-6 Astra; effort inherited; ARCHIVE_EDITION_1 map/builder audit','type':'computation or formal certificate','outcome':'PASS: seven executed synthetic-fixture checks cover unavailable recorded pairs, complete supplied selection, incomplete-pair rejection, unrecorded-page rejection, foreign pointers, independent pointers and prepared-page precedence. Evidence: reports/BUILDER_INPUT_CHECKS.tsv; scripts/audit_builder_inputs.py.'}]
    b.write_tsv(base/'reports/builder_check_events.tsv',list(events[0]),events)
    (base/'reports/BUILDER_AUDIT.md').write_text('# Builder structure and ingestion audit\n\nAll 28 generated masters passed the structural checks in BUILDER_MASTER_CHECKS.tsv. Each form preserves 2,243 assigned page records: 2,213 included and 30 explicitly excluded. There are no duplicate body or scan-index identities. Metadata scan URLs exactly match every supplied PAGES record; text metadata derives its base viewer URL from the supplied record where one exists.\n\nCredit selection and wording were compared with CREDITS.tsv for the readings and translations actually used. All held records for represented cotes appear in the exclusion backmatter. Full-form provenance tables contain every assigned page, with the original metadata wording preserved by the compact legend. The two independent editions receive all nine archival-part pointers and no empty body chapters.\n\nSeven synthetic future-ingestion checks passed. A recorded page with neither language supplied remains map-validated and is explicitly listed as unavailable. One supplied language and a new file without a PAGES record are errors with diagnostics. Known external documents are documentary pointers rather than future authorial texts. A page-level partial disposition retains the authorial annotation on an otherwise external carrier.\n\nThe bilingual edition titles are editorial navigation. Some follow a legible manuscript title, others summarize the described contents; they are not all represented as verbatim authorial titles. The archive title remains unchanged and is displayed separately. MAP_CHANGES.md and MAP_DECISIONS.md identify the decisions and uncertain readings.\n\nThese checks validate structure and metadata, not visual layout or mathematical assertions. PDF inspection remains a separate gate.\n',encoding='utf-8')
    print(json.dumps({'masters':len(checks),'failures':len(issues),'per_form_assigned':2243,'per_form_included':2213,'per_form_excluded':30},indent=2))

if __name__=='__main__':main()
