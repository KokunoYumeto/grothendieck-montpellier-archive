"""Prepare and record only the independently reviewed flags admissions.

Run with --prepare before compilation; run with --admit after examining the
build, quote candidates, and editorial differences. No decision is inferred
from an inherited status or from a lexical search. The per-row mathematical
decisions are the independent worker's signed candidate table.
"""
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime, timezone
import argparse
import csv
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
CHAPTER=ROOT/'chapters/01_flags.tex'
SOURCE=ROOT.parent/'source_tome'
NOW=datetime.now(timezone.utc).isoformat(timespec='seconds')
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'

def read_table(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream,delimiter='\t'))

def write_table(path,columns,rows):
    with path.open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=columns,delimiter='\t')
        w.writeheader();w.writerows(rows)

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

parser=argparse.ArgumentParser()
parser.add_argument('--prepare',action='store_true')
parser.add_argument('--admit',action='store_true')
args=parser.parse_args()
assert args.prepare != args.admit
candidates=read_table(ROOT/'records/flags_admission_candidates.tsv')
admitted=[r for r in candidates if r['coverage'] in ('full','refuted and corrected')]
assert len(admitted)==89
library={r['eid']:r for r in read_table(SOURCE/'index/LIBRARY.tsv')}

def target(eid):
    seen=set()
    while library[eid]['survivor']:
        assert eid not in seen, ('cyclic survivor',eid)
        seen.add(eid);eid=library[eid]['survivor']
        assert eid in library, ('external survivor requires explicit review',eid)
    return library[eid]

links=defaultdict(dict)
link_rows=[]
for row in admitted:
    if row['source_id'] not in library:continue
    entry=target(row['source_id'])
    for label in row['printed_labels'].split(';'):
        if label.startswith('eq:') or label.startswith('q:'):continue
        links[label][entry['library_number']]=entry['url']
        link_rows.append({'eid':row['source_id'],'library_number':entry['library_number'],
                          'tome':'TOME_IV','label':label})

if args.prepare:
    text=CHAPTER.read_text()
    # Each generated annotation occupies a full line; remove it before reruns.
    text=re.sub(r'^\\resultid\{.*\}\n','',text,flags=re.M)
    for label,entries in links.items():
        marker=r'\label{'+label+'}'
        assert text.count(marker)==1,label
        content='; '.join(r'\href{'+url.replace('#',r'\#')+'}{results library '+number+'}'
                         for number,url in sorted(entries.items(),key=lambda x:tuple(map(int,x[0].split('.')))))
        text=text.replace(marker,marker+'\n'+r'\resultid{'+content+'}')
    # Proof labels refer to the first page of the actual proof, including when
    # the statement and the proof start on different pages.
    starts=list(re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|definition|example|question)\}(?:\[[^]]*\])?\\label\{([^}]+)\}',text))
    inserts=[]
    for i,match in enumerate(starts):
        kind,label=match[1],match[2]
        if kind in ('definition','question'):continue
        end=starts[i+1].start() if i+1<len(starts) else len(text)
        segment=text[match.end():end]
        marker=r'\label{'+label+':proof}'
        if marker in segment:continue
        proof=segment.find(r'\begin{proof}')
        if proof>=0:
            pos=match.end()+proof+len(r'\begin{proof}')
        elif kind=='example':
            pos=match.end()
        else:raise AssertionError(('no actual proof',label))
        inserts.append((pos,marker))
    for pos,marker in reversed(inserts):text=text[:pos]+marker+text[pos:]
    text=re.sub(r'(?<!\\Needspace\{6\\baselineskip\}\n)(\\begin\{(?:theorem|lemma|proposition|corollary|definition|example|question)\})',lambda m:r'\Needspace{6\baselineskip}'+'\n'+m[1],text)
    CHAPTER.write_text(text)
    (ROOT/'records/FLAGS_LINK_PREPARATION.json').write_text(json.dumps({
       'prepared_at':NOW,'candidate_rows':len(admitted),'linked_statement_labels':len(links),
       'link_rows':len(link_rows),'chapter_sha256':sha(CHAPTER),
       'scope':'Editorial annotations only; no inventory status changed.'},indent=2)+'\n')
    print(json.dumps({'prepared_labels':len(links),'link_rows':len(link_rows)}))
    raise SystemExit

build=json.loads((ROOT/'records/build/BUILD_CHECK.json').read_text())
for stem,result in build.items():
    assert not result['log_problems'] and not result['overfull_above_2pt'],stem
    assert result['pdf_sha256']==sha(ROOT/(stem+'.pdf'))
    assert result['log_sha256']==sha(ROOT/(stem+'.log'))
assert (ROOT/'QUOTE_CANDIDATES.tsv').exists(),'Run the supplied checker first.'
quotes=read_table(ROOT/'QUOTE_CANDIDATES.tsv')
decided={r['passage_start'].lower().strip() for r in read_table(ROOT/'QUOTE_REVIEW.tsv') if r['decision'] and r['why']}
assert all(r['passage_start'].lower().strip() in decided for r in quotes)

aux=(ROOT/'TOME.aux').read_text()
pages={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]+)\}',aux)}
old_links=[r for r in read_table(ROOT/'LIBRARY_LINKS.tsv') if ':flags-' not in r.get('label','')]
for row in link_rows:
    row['theorem_number'],row['page']=pages[row['label']]
write_table(ROOT/'LIBRARY_LINKS.tsv',['eid','library_number','tome','label','theorem_number','page'],old_links+link_rows)

chapter=CHAPTER.read_text()
formal={r['label']:r for r in json.loads((ROOT/'records/FLAGS_PRINTED_STATEMENTS.json').read_text())}
def clean_statement(text):
    text=re.sub(r'\\resultid\{.*?\}\s*(?=An |The |Let |For |In |Every |A |Does |On |There |All |At )','',text)
    text=re.sub(r'\\label\{[^}]+:proof\}','',text)
    return text.strip()

# Definitions attached to equation labels retain all their domains and maps.
data=chapter[chapter.index('For \\(n\\geq1\\) we use'):chapter.index(r'\begin{lemma}[Chambers')]
for label in ('eq:flags-chamber','eq:flags-quotients','eq:flags-boundary'):
    formal[label]={'statement':data,'kind':'definition'}
link_position=chapter.index(r'\label{eq:flags-links}')
begin=chapter.rfind('\n\n',0,chapter.rfind(r'\begin{equation}',0,link_position))
end=chapter.index(r'\begin{lemma}',link_position)
formal['eq:flags-links']={'statement':chapter[begin:end].strip(),'kind':'definition'}

inventory=read_table(ROOT/'INVENTORY.tsv')
by_id={r['row_id']:r for r in inventory}
changes=[]
for decision in admitted:
    row=by_id[decision['row_id']]
    old=row.copy()
    labels=decision['printed_labels'].split(';')
    assert all(label in formal for label in labels),labels
    row['statement']=' \\par '.join(clean_statement(formal[label]['statement']) for label in labels)
    row['printed_label']=labels[0]
    row['place']='Chapter 1, '+', '.join(pages[label][0]+' (page '+pages[label][1]+')' for label in labels if label in pages)
    row['status']=decision['proposed_status']
    row['checks']='Current exact-scope independent review: records/flags_statement_verdicts.tsv and records/GATES_FLAGS.md; CHECK_EVENTS.tsv by printed label. Inherited checks preserved with all original fields in SOURCE_RECORDS.jsonl and flags_admission_candidates.tsv.'
    row['credited_to']='Human inputs and questions: PROVENANCE.tsv by printed label. Earlier AI authors and checkers: the inherited_credit_fields and historical_status_records of records/flags_admission_candidates.tsv, and original SOURCE_RECORDS.jsonl. New proof checks: GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_IV.'
    row['reason']=decision['reason']+' Full row and occurrence comparison by the independent worker is preserved in records/flags_admission_candidates.tsv; no claim is admitted by topic similarity.'
    changes.append({'row_id':row['row_id'],'before':old,'after':row.copy(),'reviewed_labels':labels})
write_table(ROOT/'INVENTORY.tsv',list(inventory[0]),inventory)
(ROOT/'records/FLAGS_ADMISSION_CHANGES.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
receipt={'admitted_at':NOW,'admitted_by':WHO,'chapter_sha256':sha(CHAPTER),
   'mathematical_audit':json.loads((ROOT/'records/FLAGS_AUDIT_RECEIPT.json').read_text()),
   'editorial_changes':'Results-library links, proof-page labels, bibliography metadata and a page-break control; mathematical audit text retained.',
   'rows_changed':len(changes),'admitted_statuses':dict(Counter(r['status'] for r in (v['after'] for v in changes))),
   'whole_inventory_statuses':dict(Counter(r['status'] for r in inventory)),
   'library_link_rows':len(link_rows),'pdfs':build,
   'structural_checker_scope':'The supplied checker is recorded separately. It necessarily reports the unfinished remaining inventory. The mandatory results-library URL also matches its overbroad owner-name rule; no URL or checker was altered to conceal this.'}
(ROOT/'records/FLAGS_ADMISSION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k not in ('pdfs','mathematical_audit')},indent=2))
