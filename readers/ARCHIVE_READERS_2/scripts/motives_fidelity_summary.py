#!/usr/bin/env python3
"""Consolidate actual fidelity decisions by exact source ID and current witnesses.

Read-only for source pages, English pages, builder and existing audit reports.
Writes only MATHEMATICAL_FIDELITY_SUMMARY.json/.md. This is not a statement check.
"""
from pathlib import Path
from collections import Counter, defaultdict
import csv, datetime, hashlib, json, re

from build_readers import OUT, Annotator, patched, normalize_tikz, rows
from math_mark_audit import mask
from other_math_guard import project
from notation_argument_audit import inventory, COMMANDS
from motives_update import controlwords

R=OUT/'reports'
S=OUT.parent/'archive_work'
ISSUES=[]
EVIDENCE={}

def sha(b): return hashlib.sha256(b).hexdigest()
def load(name):
    p=R/name; b=p.read_bytes(); EVIDENCE[str(p.relative_to(OUT))]=sha(b)
    return json.loads(b)
def tab(name):
    p=R/name; b=p.read_bytes(); EVIDENCE[str(p.relative_to(OUT))]=sha(b)
    with p.open(newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
def issue(kind,**detail): ISSUES.append({'kind':kind,**detail})
def other_tsv_witness(s):
    # Exact inverse of scripts/other_math_guard_review.py's TSV writer.
    # This is representation decoding, not whitespace/token normalization.
    return s.replace(' ⏎ ','\n')
def index(data,key,label):
    d={}
    for i,x in enumerate(data,1):
        k=key(x)
        if k in d:issue('duplicate review or audit key',audit=label,key=k)
        d[k]=(i,x)
    return d
def exact_fields(actual,expected,fields,label):
    ak=set(actual);ek=set(expected)
    if ak!=ek:issue('fresh audit ID set differs',audit=label,new=sorted(ak-ek),missing=sorted(ek-ak))
    mismatches=[]
    for k in sorted(ak&ek):
        bad=[f for f in fields if actual[k].get(f)!=expected[k].get(f)]
        if bad:mismatches.append({'key':k,'fields':bad})
    if mismatches:issue('fresh audit witness differs',audit=label,items=mismatches)
    return {'same_keys':ak==ek,'same_witnesses':not mismatches,'coordinate_fields_excluded':True}

def main():
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    pages=rows(S/'records/PAGES.tsv')
    cotes={c for b in rows(S/'records/BOOKS.tsv') for c in b['cotes'].split()}
    patches=json.loads((OUT/'scripts/typesetting_patches.json').read_text())
    for name in ['scripts/build_readers.py','scripts/typesetting_patches.json','scripts/local_wrappers.json','scripts/source_id_overrides.json','scripts/math_mark_audit.py','scripts/book_nested_math_audit.py','scripts/notation_argument_audit.py','scripts/other_math_guard.py','scripts/other_math_guard_review.py','scripts/motives_fidelity_summary.py']:
        EVIDENCE[name]=sha((OUT/name).read_bytes())
    other_alignment=load('other_MATH_MARK_ALIGNMENT.json')
    current={}; texts={}; hashes=[]; main_candidates={}; modes={}; nested={}; notation={}
    main_count=nested_count=book_count=nonbook_count=0
    for p in pages:
        page=p['page'];isbook=p['cote'] in cotes;book_count+=isbook;nonbook_count+=not isbook
        data={};raws={};hs={'page':page,'book':isbook}
        for language,base in [('FR',S/'french'),('EN',OUT/'english_new')]:
            path=base/p['cote']/(page+'.tex');b=path.read_bytes();raw=b.decode();raws[language]=raw;hs[language+'_sha256']=sha(b)
            t=raw
            if isbook:
                t=patched(t,page,language,patches)
                t=re.sub(r'\\(deleted|uline|uuline|dashuline|uwave)\s+(\\[A-Za-z]+|[A-Za-z])',r'\\\1{\2}',t)
                t=normalize_tikz(t)
            try:
                an=Annotator(page,t,language);an.walk(t)
                data[language]={}
                for x in an.raw_records:
                    if (isbook and x['macro']=='graphicdeleted') or (not isbook and x['macro'] not in {'unsure','deleted','inserted'}):continue
                    sid=other_alignment.get(x['source_id'],x['source_id']) if language=='EN' and not isbook else x['source_id']
                    if sid in data[language]:issue('duplicate current source ID',page=page,language=language,source_id=sid)
                    data[language][sid]=x
            except Exception as ex:issue('fresh parse failure',page=page,language=language,error=str(ex))
        texts[page]=raws;hashes.append(hs);current[page]=data
        if set(data.get('FR',{}))!=set(data.get('EN',{})):
            issue('fresh bilingual source IDs differ',page=page,FR_only=sorted(set(data.get('FR',{}))-set(data.get('EN',{}))),EN_only=sorted(set(data.get('EN',{}))-set(data.get('FR',{}))))
        if isbook:
            for sid,fr in data.get('FR',{}).items():
                en=data.get('EN',{}).get(sid)
                if en is None:continue
                row={'source_id':sid,'page':page,'macro':fr['macro'],'French':fr['raw'],'English':en['raw'],'French math':fr['math'],'English math':en['math'],'French line after current layout patches':fr['line'],'English line after current layout patches':en['line']}
                if fr['math'] or en['math']:
                    main_count+=1
                    if mask(fr['raw'])!=mask(en['raw']):main_candidates[sid]=row
                    if fr['math']!=en['math']:modes[sid]=row
                if any(re.search(r'(?<!\\)\$|\\[\[(]|\\begin\{(?:aligned|array|matrix|tikzcd)',x['raw']) for x in [fr,en]):
                    nested_count+=1
                    fp=project(fr['raw'],fr['math']);ep=project(en['raw'],en['math'])
                    if fp!=ep:nested[sid]={**row,'French projection':fp,'English projection':ep}
        try:
            f=inventory(raws['FR']);e=inventory(raws['EN']);fc=Counter({k:len(v) for k,v in f.items()});ec=Counter({k:len(v) for k,v in e.items()})
            removed=[[[cmd,arg],n,f[(cmd,arg)]] for (cmd,arg),n in (fc-ec).items()]
            for (cmd,arg),n in (ec-fc).items():notation[(page,cmd,arg)]={'page':page,'command':cmd,'English argument':arg,'English lines':e[(cmd,arg)],'count':n,'French-only':removed}
        except Exception as ex:issue('fresh notation parse failure',page=page,error=str(ex))
    print('Fresh current source parsing complete:',book_count,'book pages,',nonbook_count,'nonbook pages',flush=True)
    by_page_hash={x['page']:x for x in hashes}

    old_main=load('MATH_MARK_AUDIT.json');old_nested=load('BOOK_NESTED_MATH_AUDIT.json');old_notation=load('NOTATION_ARGUMENT_FINAL.json')
    if main_count!=old_main['mathematical_records_compared']:issue('fresh main compared-record count differs',current=main_count,prior=old_main['mathematical_records_compared'])
    if nested_count!=old_nested['explicit_nested_math_records_compared']:issue('fresh nested compared-record count differs',current=nested_count,prior=old_nested['explicit_nested_math_records_compared'])
    old_main_ix={x['source_id']:x for x in old_main['candidates']};old_mode_ix={x['source_id']:x for x in old_main['mode_changes']};old_nested_ix={x['source_id']:x for x in old_nested['candidates']}
    main_fresh=exact_fields(main_candidates,old_main_ix,['French','English','French math','English math'],'main mathematical markers')
    mode_fresh=exact_fields(modes,old_mode_ix,['French','English'],'math/prose mode cases')
    nested_fresh=exact_fields(nested,old_nested_ix,['French','English','French projection','English projection'],'explicit nested mathematics')
    notation_fresh=exact_fields(notation,{(x['page'],x['command'],x['English argument']):x for x in old_notation['candidates']},['count','French-only','English lines'],'notation arguments')
    main_files=[('motives_MATH_MARK_DECISIONS.json',load('motives_MATH_MARK_DECISIONS.json')['decisions']),('topology_MATH_MARK_DISPOSITIONS.json',load('topology_MATH_MARK_DISPOSITIONS.json'))]
    main_reviews={}
    for filename,ds in main_files:
        for i,d in enumerate(ds,1):
            sid=d['source_id']
            if sid in main_reviews:issue('duplicate main decision ID',source_id=sid)
            main_reviews[sid]=(filename,i,d)
    main_coverage=[]
    for sid in sorted(set(main_candidates)|set(modes)):
        a=main_candidates.get(sid,modes.get(sid));d=main_reviews.get(sid)
        if d is None:issue('uncovered main or mode source ID',source_id=sid);continue
        filename,i,review=d
        fr=review.get('French argument',review.get('French'));en=review.get('English argument now',review.get('English_final'))
        matches=fr==a['French'] and en==a['English']
        if not matches:issue('main review witness mismatch',source_id=sid,review_file=filename,French_matches=fr==a['French'],English_matches=en==a['English'])
        main_coverage.append({'source_id':sid,'page':a['page'],'candidate':sid in main_candidates,'mode_change':sid in modes,'decision_file':filename,'decision_row':i,'decision':review['decision'],'reason':review['reason'],'current_argument_witnesses_match':matches,'current_French_argument_sha256':sha(a['French'].encode()),'current_English_argument_sha256':sha(a['English'].encode()),'current_French_line_after_layout_patches':a['French line after current layout patches'],'current_English_line_after_layout_patches':a['English line after current layout patches']})
    historical_repairs=[]
    for sid in sorted(set(main_reviews)-(set(main_candidates)|set(modes))):
        filename,i,d=main_reviews[sid];page=sid.rsplit('-',1)[0];fr=current[page]['FR'].get(sid);en=current[page]['EN'].get(sid);same=fr is not None and en is not None and fr['raw']==en['raw']
        if not same:issue('historical repaired marker does not now match source',source_id=sid)
        historical_repairs.append({'source_id':sid,'decision_file':filename,'decision_row':i,'decision':d['decision'],'reason':d['reason'],'current_French_English_arguments_identical':same,'current_argument':en['raw'] if en else None})

    nested_reviews={}
    for filename,ds in [('motives_NESTED_MATH_DISPOSITIONS.json',load('motives_NESTED_MATH_DISPOSITIONS.json')['dispositions']),('topology_NESTED_MATH_DISPOSITIONS.json',load('topology_NESTED_MATH_DISPOSITIONS.json'))]:
        for i,d in enumerate(ds,1):
            sid=d['source_id']
            if sid in nested_reviews:issue('duplicate nested decision ID',source_id=sid)
            nested_reviews[sid]=(filename,i,d)
    nested_coverage=[]
    for sid,a in sorted(nested.items()):
        hit=nested_reviews.get(sid)
        if hit is None:issue('uncovered nested source ID',source_id=sid);continue
        filename,i,d=hit;fr=d.get('French_argument',d.get('French'));en=d.get('English_argument',d.get('English'))
        matches=fr==a['French'] and en==a['English']
        if not matches:issue('nested review witness mismatch',source_id=sid,review_file=filename)
        nested_coverage.append({'source_id':sid,'page':a['page'],'decision_file':filename,'decision_row':i,'decision':d['decision'],'category':d.get('category',d['decision']),'reason':d['reason'],'current_argument_witnesses_match':matches,'French_projection':a['French projection'],'English_projection':a['English projection']})
    extra_nested=sorted(set(nested_reviews)-set(nested))
    if extra_nested:issue('nested decisions without current candidate',source_ids=extra_nested)

    notation_reviews=[]
    for filename,ds in [('motives_NOTATION_ARGUMENT_DECISIONS.json',load('motives_NOTATION_ARGUMENT_DECISIONS.json')['decisions']),('topology_NOTATION_DISPOSITIONS.json',load('topology_NOTATION_DISPOSITIONS.json'))]:
        for i,d in enumerate(ds,1):notation_reviews.append((filename,i,d,(d['page'],d['command'],d.get('English argument now',d['English argument']))))
    for i,d in enumerate(tab('other_NOTATION_ARGUMENT_REVIEW.tsv'),1):notation_reviews.append(('other_NOTATION_ARGUMENT_REVIEW.tsv',i,d,(d['page'],d['command'],d['English_argument_before_audit'])))
    nlookup={k:(filename,i,d) for filename,i,d,k in notation_reviews};notation_coverage=[]
    for key,a in sorted(notation.items()):
        hit=nlookup.get(key)
        if hit is None:issue('uncovered current notation argument',key=key);continue
        filename,i,d=hit
        notation_coverage.append({**a,'decision_file':filename,'decision_row':i,'decision':d.get('decision',d.get('disposition')),'reason':d['reason'],'matching_key':['page','command','English argument']})
    original_notation=load('NOTATION_ARGUMENT_CANDIDATES.json');removed_notation=[]
    for d in original_notation:
        key=(d['page'],d['command'],d['English argument'])
        if key not in notation:removed_notation.append({'page':key[0],'command':key[1],'former_English_argument':key[2]})

    guard=load('other_MATH_MARK_GUARD.json');nonbook_reviews=tab('other_MATH_MARK_DISPOSITIONS.tsv');gix=index(guard['candidates'],lambda d:d['source_id'],'nonbook candidate audit');dix=index(nonbook_reviews,lambda d:d['source_id'],'nonbook decisions');nonbook_coverage=[]
    if set(gix)!=set(dix):issue('nonbook candidate/decision ID coverage differs',uncovered=sorted(set(gix)-set(dix)),extra=sorted(set(dix)-set(gix)))
    for sid,(_,a) in sorted(gix.items()):
        if sid not in dix:continue
        i,d=dix[sid];page=a['page'];fr=current[page]['FR'].get(sid);en=current[page]['EN'].get(sid)
        matches=fr is not None and en is not None and fr['raw']==a['French']==other_tsv_witness(d['French_mark_content']) and en['raw']==a['English']==other_tsv_witness(d['English_mark_content'])
        if not matches:issue('nonbook guard or disposition current witness mismatch',source_id=sid)
        nonbook_coverage.append({'source_id':sid,'page':page,'decision_file':'other_MATH_MARK_DISPOSITIONS.tsv','decision_row':i,'category':d['category'],'decision':d['disposition'],'reason':d['reason'],'current_argument_witnesses_match':matches})
    wrapper_audit=load('other_MATH_MARK_TEXT_MASKED_CANDIDATES.json')+load('other_MATH_MARK_TEXT_MODE_WRAPPER_CANDIDATES.json');wix=index(wrapper_audit,lambda d:d['id'],'nonbook wrapper audit');wr=tab('other_MATH_MARK_WRAPPER_REVIEW.tsv');wrix=index(wr,lambda d:d['source_id'],'nonbook wrapper review');wrapper_coverage=[]
    if set(wix)!=set(wrix):issue('nonbook wrapper ID coverage differs',uncovered=sorted(set(wix)-set(wrix)),extra=sorted(set(wrix)-set(wix)))
    for sid,(_,a) in sorted(wix.items()):
        if sid not in wrix:continue
        i,d=wrix[sid];page=d['page'];fr=current[page]['FR'].get(sid);en=current[page]['EN'].get(sid)
        matches=fr is not None and en is not None and fr['raw']==other_tsv_witness(d['French']) and en['raw']==other_tsv_witness(d['English_final'])
        if not matches:issue('nonbook wrapper current witness mismatch',source_id=sid)
        wrapper_coverage.append({'source_id':sid,'page':page,'decision_file':'other_MATH_MARK_WRAPPER_REVIEW.tsv','decision_row':i,'decision':d['disposition'],'reason':d['reason'],'current_argument_witnesses_match':matches})
    guard_hashes=[]
    for h in guard['hashes']:
        ok=h['English_sha256']==by_page_hash[h['page']]['EN_sha256'];guard_hashes.append({'page':h['page'],'matches_current_English':ok})
        if not ok:issue('nonbook guard English hash stale',page=h['page'])

    cw=load('motives_CONTROLWORD_AUDIT.json');cw_candidates=load('motives_CONTROLWORD_CANDIDATES.json');cw_page_counts=load('motives_CONTROLWORD_PAGE_COUNTS.json');cw_reviews=tab('motives_CONTROLWORD_AUDIT.tsv');cw_ix=index(cw_reviews,lambda x:(x['page'],int(x['line'])),'motives control-word review');cw_old={(x['page'],x['line']):x for x in cw_candidates};cw_current={}
    for pr in cw_page_counts:
        page=pr['page'];f=texts[page]['FR'].splitlines();e=texts[page]['EN'].splitlines()
        for n,(a,b) in enumerate(zip(f,e),1):
            fc=controlwords(a);ec=controlwords(b)
            if fc!=ec:cw_current[(page,n)]={'French missing in English':dict(fc-ec),'English extra':dict(ec-fc)}
    cw_comparison=exact_fields(cw_current,cw_old,['French missing in English','English extra'],'motives control-word line deltas')
    if set(cw_current)!=set(cw_ix):issue('motives control-word review key gap',uncovered=sorted(set(cw_current)-set(cw_ix)),extra=sorted(set(cw_ix)-set(cw_current)))
    own_freeze=load('motives_FREEZE.json')
    for page,h in own_freeze['page_sha256'].items():
        if by_page_hash[page]['EN_sha256']!=h:issue('motives frozen page hash changed',page=page)
    ocw=load('other_COMMAND_TOKEN_AUDIT.json');ocwr=tab('other_COMMAND_TOKEN_REVIEW.tsv');ocw_ix=index(ocwr,lambda x:(x['page'],int(x['line']),x['kind']),'other control-word review');ocw_keys=set()
    for field,kind in [('line_inventory_diffs','control-word counts'),('line_order_diffs','control-word order'),('control_symbol_line_diffs','control-symbol counts')]:
        for a in ocw[field]:
            key=(a['page'],a['line'],kind);ocw_keys.add(key)
            if key not in ocw_ix:issue('uncovered other command difference',key=key)
    if set(ocw_ix)-ocw_keys:issue('extra other command review keys',keys=sorted(set(ocw_ix)-ocw_keys))
    for h in ocw['pages']:
        live=by_page_hash[h['page']]
        if live['FR_sha256']!=h['French_sha256'] or live['EN_sha256']!=h['English_sha256']:issue('other command review witness hash stale',page=h['page'])
    lexical_pages={x['page'] for x in cw_page_counts}|{x['page'] for x in ocw['pages']};lexical_uncovered=sorted(set(texts)-lexical_pages)

    corrections=load('other_FIDELITY_FINAL_CORRECTIONS.json');correction_checks=[]
    for c in corrections:
        live=texts[c['page']]['EN'].splitlines()[c['line']-1];ok=live==c['English_after_audit']
        if not ok:issue('final nonbook correction line not retained',page=c['page'],line=c['line'])
        correction_checks.append({'page':c['page'],'line':c['line'],'reason':c['reason'],'current_line_matches_final_correction':ok})
    sigma=texts['12_scan018']['EN'].splitlines()[34]
    if r'\unsure{i^\sigma|i_i^\sigma}' not in sigma:issue('sigma repair no longer present',page='12_scan018',line=35)
    integrity_changed=[]
    for h in hashes:
        page=h['page'];cote=page.split('_scan')[0]
        for lang,base in [('FR',S/'french'),('EN',OUT/'english_new')]:
            if sha((base/cote/(page+'.tex')).read_bytes())!=h[lang+'_sha256']:integrity_changed.append({'page':page,'language':lang})
    for rel,h in list(EVIDENCE.items()):
        if sha((OUT/rel).read_bytes())!=h:integrity_changed.append({'input':rel})
    if integrity_changed:issue('inputs changed during summary computation',items=integrity_changed)

    result={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'started_utc':started,'scope':'Technical fidelity of the supplied French transcription to frozen English; this is not mathematical proof checking, a new scan reading, or an assertion that the source mathematics is correct.','status':'covered within stated audit scopes' if not ISSUES else 'coverage or witness issues require resolution','pages':len(pages),'book_pages':book_count,'nonbook_pages':nonbook_count,'fresh_current_source_reconciliation':True,'freshness_note':'Main/nested audits were independently recomputed in memory using the current builder normalization and stable bilingual source IDs. Raw argument/projection witnesses and ID sets were compared exactly with the existing audits. Historical post-layout line coordinates were not treated as source identity. Raw English was not changed.','main_math_mark_audit':{'records_compared':main_count,'candidate_ids':len(main_candidates),'mode_case_ids':len(modes),'overlap_candidate_and_mode_ids':len(set(main_candidates)&set(modes)),'distinct_current_ids':len(set(main_candidates)|set(modes)),'decisions_indexed':len(main_reviews),'current_candidate_audit_matches':main_fresh,'current_mode_audit_matches':mode_fresh,'coverage':main_coverage,'historical_repaired_markers_now_exact':historical_repairs},'nested_math_audit':{'explicit_records_compared':nested_count,'candidate_ids':len(nested),'decision_ids':len(nested_reviews),'current_audit_matches':nested_fresh,'coverage':nested_coverage},'notation_argument_audit':{'commands':sorted(COMMANDS),'pages':len(pages),'current_groups':len(notation),'original_groups':len(original_notation),'current_audit_matches':notation_fresh,'coverage':notation_coverage,'five_former_groups_absent_after_corrections':removed_notation,'key_policy':'Font-argument groups have no invented marker ID: exact page + command + English argument is the reconciliation key, with original raw source line numbers retained.'},'nonbook_guard':{'pages':guard['pages'],'math_mode_records':guard['math_mode_records'],'projected_records_compared':guard['projected_records_compared'],'candidate_ids':len(gix),'decisions':len(dix),'coverage':nonbook_coverage,'wrapper_candidate_ids':len(wix),'wrapper_decisions':len(wrix),'wrapper_coverage':wrapper_coverage,'additional_page_label_marks':sum(len(x['FR']) for x in guard['lexical_extra_marks']),'additional_page_label_marks_identical':all(x['identical'] for x in guard['lexical_extra_marks']),'alignment':other_alignment,'current_English_hash_matches':guard_hashes,'corrections_still_present':correction_checks},'control_word_reviews':{'separate_current_reviewed_pages':len(lexical_pages),'motives_pages':len(cw_page_counts),'motives_line_delta_decisions':len(cw_reviews),'motives_current_line_deltas_match':cw_comparison,'motives_categories':cw['accepted_difference_categories'],'other_pages':len(ocw['pages']),'other_line_inventory_decisions':len(ocw['line_inventory_diffs']),'other_order_decisions':len(ocw['line_order_diffs']),'other_control_symbol_decisions':len(ocw['control_symbol_line_diffs']),'other_review_keys_match':set(ocw_ix)==ocw_keys,'sigma_repair':cw['repair'],'sigma_repair_retained':r'\unsure{i^\sigma|i_i^\sigma}' in sigma,'uncovered_by_separate_control_word_review':lexical_uncovered,'limitation':'No separate current broad control-word review is documented for the 484 topology pages or the 21 new cote10 pages. They remain covered by the book main/nested marker audits and the global notation audit. Stale COMMAND_TOKEN_* discovery snapshots are not counted as reviewed evidence.'},'uncovered_or_mismatched_candidates':ISSUES,'source_page_hashes':hashes,'evidence_file_sha256':EVIDENCE,'input_hashes_rechecked_at_end':not integrity_changed,'limitations':['These checks compare transcribed tokens and recorded contextual decisions; no mathematical theorem or assertion is certified. No CHECK_EVENTS were added.','The main text-command mask alone is insufficient; the explicit nested-math audit and the nonbook mode-aware guard provide separately reconciled coverage.','Counts from overlapping audit families must not be added as distinct mathematical statements or distinct source marks.','The summary validates the recorded decisions and their current witnesses; it does not claim that every cited prior contextual review was newly performed during consolidation.','Every final PDF still requires its own compilation, link/ink checks and actual visual review.']}
    result['nonbook_guard']['witness_representation_decoding']='The TSV writer in scripts/other_math_guard_review.py replaces each newline with the literal three-character representation space + U+23CE + space. Its exact inverse was applied before witness comparison; no other whitespace or mathematical-token normalization was applied to those witnesses.'
    id_overrides=json.loads((OUT/'scripts/source_id_overrides.json').read_text())
    result['source_id_alignment']={'English_to_French_overrides':len(id_overrides),'pages_with_overrides':len({x['page'] for x in id_overrides}),'stable_ids_used_for_all_book_reconciliation':True,'separate_nonbook_alignment':other_alignment}
    (R/'MATHEMATICAL_FIDELITY_SUMMARY.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    lines=['# Mathematical fidelity summary','',f"Recorded {result['recorded_utc']}. **{result['status']}.**",'',result['scope'],'','## Exact coverage reconciliation','','| Audit | Compared scope | Candidate/review reconciliation |','|---|---|---|',f'| Book mathematical markers | {book_count} pages; {main_count} mathematical records | {len(main_candidates)} candidate IDs and {len(modes)} mode cases; {len(set(main_candidates)|set(modes))} distinct current IDs, each matched to a decision |',f'| Explicit nested mathematics | {book_count} pages; {nested_count} nested records | {len(nested)} candidate IDs matched against 56 motives and 61 topology decisions |',f'| Math-font/operator arguments | {len(pages)} pages; {len(COMMANDS)} commands | {len(notation)} current groups matched by exact page/command/argument; 36 original groups |',f'| Nonbook mode-aware guard | {nonbook_count} pages; {guard["projected_records_compared"]} projected records | {len(gix)} candidate IDs and {len(wix)} separately reviewed wrapper IDs matched to their decisions |',f'| Separate control-word reviews | {len(lexical_pages)} pages | 103 motives line deltas; 86 other line inventories, 18 order cases and 5 control-symbol cases |','','## Current-source validation','',result['freshness_note'],'','Each candidate is represented individually in the JSON with its stable source ID (or the explicit notation-group key), decision file and row, decision and reason, and current-witness comparison. Every source page has French and English SHA-256 values. Report, parser, layout-patch and source-ID-map hashes are recorded and rechecked at the end.','',f'Fresh main candidates/modes/nested/notation match the prior audit witnesses: {main_fresh["same_keys"] and main_fresh["same_witnesses"]}/{mode_fresh["same_keys"] and mode_fresh["same_witnesses"]}/{nested_fresh["same_keys"] and nested_fresh["same_witnesses"]}/{notation_fresh["same_keys"] and notation_fresh["same_witnesses"]}.','',f'Uncovered, duplicate, stale or mismatched candidate/witness issues: **{len(ISSUES)}**.']
    if ISSUES:lines.extend(['','```json',json.dumps(ISSUES,ensure_ascii=False,indent=2),'```'])
    lines.extend(['','## Corrections retained','','The three formerly mistranslated fixed-part markers now have byte-identical French/English mathematical arguments: `12_scan076-U0007`, `12_scan077-U0009`, and `12_scan079-U0001`. Their decisions remain historical evidence even though they are no longer discrepancy candidates. The adjacent unmarked fixed-part exponents were repaired in the same recorded action.','',r'The restored `\sigma` in `12_scan018:35` is explicitly checked in the current frozen English. Its original corruption came from character-level hunk projection; the projection mechanism was guarded against changing control words.','', 'Five former font-argument groups no longer appear after corrections: `12_scan039` even/odd were restored to the source object exponents pair/impair; `156-4_scan069` disk. was restored to disc.; `120_scan007` Ens finite was restored to Ens fini; the second `156-3_scan026` elements alternative was corrected to element and now joins the singular group.','', 'The nonbook category label bisimpl. was restored inside Ab(...); ordinary French si became if; three remaining verbal barred-m signs became their English words. All six correction lines are checked against the live pages in the JSON.','','## Coverage limit for lexical reviews','',f'Only **{len(lexical_pages)} of {len(pages)} pages** have a separate, current broad control-word review in the available evidence. The **{len(lexical_uncovered)} other pages** are the 484 topology pages and 21 new cote10 pages. Their exact page IDs are listed in the JSON. This is a declared scope limit, not an unexplained difference in the covered mathematical candidates. No claim of a 1,168-page independent lexical audit is made.','',result['control_word_reviews']['limitation'],'','## Interpretation and limits',''])
    lines.extend('- '+x for x in result['limitations'])
    lines.extend(['','## Evidence','','The JSON includes the exact hashes of every audit and decision file used. Principal evidence is `MATH_MARK_AUDIT.json`, `BOOK_NESTED_MATH_AUDIT.json`, `NOTATION_ARGUMENT_FINAL.json`, the motives/topology decision files, `other_MATH_MARK_GUARD.json` and its candidate/wrapper reviews, and the motives/other control-word review files. The reproducible consolidator is `scripts/motives_fidelity_summary.py`.','',result['nonbook_guard']['witness_representation_decoding']])
    (R/'MATHEMATICAL_FIDELITY_SUMMARY.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps({'main_candidates':len(main_candidates),'mode_cases':len(modes),'nested':len(nested),'notation':len(notation),'nonbook_candidates':len(gix),'nonbook_wrapper':len(wix),'issues':ISSUES,'separate_lexical_pages':len(lexical_pages)},ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__':main()
