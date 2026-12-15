#!/usr/bin/env python3
"""Add an exact seventeen-occurrence inventory, without provenance verdicts."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, os, re

ROOT = Path(__file__).resolve().parents[3]
R = ROOT / 'SERIES_BOOK_I/TOME_I_B/records'
V = ROOT / 'inputs/TOME_I_B/volumes/VOL_III_C_PICARD'
P = V / 'papers/paper_07/VOL_III_C_PICARD_papers_07.tex'
CACHE = ROOT / 'work/input_registration_cache_B/PAPER_STATEMENTS.jsonl'
PREFIX = 'HUMAN_PICARD_05_IGUSA'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/deligne_sa12_check_register; effort not exposed by the session'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def bind(p): return {'path':str(p.relative_to(ROOT)), 'sha256':sha(p), 'bytes':p.stat().st_size}
def table(p):
    with p.open(newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def span(p,a,b):
    lines=p.read_bytes().splitlines(keepends=True)
    assert 1 <= a <= b <= len(lines)
    return {'source_path':str(p.relative_to(ROOT)), 'line_start':a, 'line_end':b,
            'sha256':hashlib.sha256(b''.join(lines[a-1:b])).hexdigest(), 'whole_file_sha256':sha(p),
            'byte_rule':'UTF-8 splitlines(keepends=True), one-based inclusive bounds'}
def new(p,o):
    fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o444)
    with os.fdopen(fd,'w') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
    return bind(p)

def main():
    moment=datetime.now(timezone.utc).isoformat()
    previous=json.loads((R/'HUMAN_PICARD_04_REMAINING_ENTRY_MAP.json').read_text())
    priorids={e['row_id'] for e in previous['entries']}
    crossed=[r for r in table(V/'CROSSWALK.tsv') if r['paper']=='paper_07']
    bylabel={r['paper_label']:r for r in crossed}
    cached=[json.loads(l) for l in CACHE.open() if '946b27b054cc' in l]
    cached=[c for c in cached if c['whole_file_sha256']==sha(P)]
    assert len(cached)==len(crossed)==17
    text=P.read_text();lines=text.splitlines()
    proofs=[]
    for m in re.finditer(r'\\begin\{proof\}(?:\[([^\n]*)\])?',text):
        end=text.index(r'\end{proof}',m.end())+len(r'\end{proof}')
        proofs.append((text.count('\n',0,m.start())+1,text.count('\n',0,end)+1,m.group(1) or ''))
    entries=[]
    for c in cached:
        assert len(c['row_ids'])==1
        rid=c['row_ids'][0];assert rid not in priorids
        a,b=c['line_start'],c['line_end']
        raw='\n'.join(lines[a-1:b]).strip()
        assert raw==c['raw_statement'] and hashlib.sha256(raw.encode()).hexdigest()==c['statement_sha256']
        selected=[]
        for pa,pb,title in proofs:
            if c['label'] in title: selected.append(span(P,pa,pb))
        if not selected:
            after=next(((pa,pb,title) for pa,pb,title in proofs if pa>b),None)
            nextstmt=min([v['line_start'] for v in cached if v['line_start']>b] or [len(lines)+1])
            if after and after[0]<nextstmt:selected=[span(P,after[0],after[1])]
        if c['environment'] in ['remark','example'] and not selected:selected=[span(P,a,b)]
        assert selected,c['label']
        entries.append({'row_id':rid,'case_key':c['label'],'paper':'paper_07',
                        'statement_label':c['label'],'environment':c['environment'],'title':c['title'],
                        'source_locators':[str(P.relative_to(ROOT))+f':{a}-{b}'],
                        'raw_text_sha256':c['statement_sha256'],'whole_file_sha256':sha(P),
                        'byte_identical_source_paths':c['source_paths'],
                        'proof_bindings':selected,'historical_crosswalk':bylabel[c['label']],
                        'crosswalk_propagated_to_E_or_AG':False,
                        'whole_entry_tier_proposed':None,'placement_state':'awaiting bounded primary-source comparison',
                        'mathematical_status':'review unfinished; no verdict','root_approval':False,
                        'independent_reconstruction':False,'printed':False})
    refs={x.strip() for c in crossed for x in c['check'].split(';') if x.strip()}
    events=[r for r in table(V/'CHECK_EVENTS.tsv') if r['event_id'] in refs]
    eids={e['event_id'] for e in events}
    extras=[bind(V/x) for x in sorted(refs-eids)]
    assert len(events)==17 and len(extras)==1
    hist={'packet':PREFIX,'recorded_at_utc':moment,'reader':WHO,
          'classification':'Inherited evidence only; no rerun, reapproval, source upgrade or present movement',
          'canonical_crosswalk_rows':crossed,
          'earlier_work_rows':[r for r in table(V/'OUR_EARLIER_WORK.tsv') if r['paper']=='paper_07'],
          'check_events':events,'additional_check_documents':extras,
          'reference_rows':[r for r in table(V/'LITERATURE.tsv') if r['paper']=='paper_07'],
          'source_bindings':[bind(V/n) for n in ['CROSSWALK.tsv','CHECK_EVENTS.tsv','OUR_EARLIER_WORK.tsv','LITERATURE.tsv']],
          'historical_report_reading':'REFEREE_07.md read in full as a historical source-aware report; its mathematical claims are not adopted as present verdicts.',
          'current_credits_added':0,'new_mathematical_verdicts':0,'central_mutations':0}
    obj={'packet':PREFIX,'recorded_at_utc':moment,'reader':WHO,
         'kind':'Exact scope and inherited-credit inventory; no provenance proposal yet',
         'entries':entries,'counts':{'new_occurrences':17,'new_provenance_groups':17,'existing_occurrences_01_to_04':42,
                                    'combined_selected_occurrences':59,'volume_statements':349,
                                    'volume_statements_outside_combined_selection':290,'new_inherited_events_bound':17,
                                    'tier_a':0,'tier_b':0,'tier_c':0,'tier_d':0,'pending':17},
         'target_bindings':[bind(P),bind(P.with_name('VOL_III_C_PICARD_papers_07_bibliography.tex'))],
         'standing_convention_binding':span(P,76,90),
         'inherited_ai_credit_bindings':[span(P,37,42),span(P,1138,1168)],
         'current_reading':'Entire canonical paper, all seventeen statements and all printed local proofs, its bibliography and complete REFEREE_07.md read. This is source-aware exposure, not independent reconstruction.',
         'history_file':'SERIES_BOOK_I/TOME_I_B/records/'+PREFIX+'_HISTORICAL_BINDINGS.json',
         'scope_boundaries':['Only the exact PAPER occurrences are selected; E-row relations remain relations.',
                            'Flatness, compatible abelian Picard subgroup and Albanese lifting are separate assertions.',
                            'Ordinary and supersingular cases, and Artinian versus entire mixed-characteristic trait scopes, remain explicit.',
                            'Historical claims against Chai and Partsch require fresh primary comparison; no mathematical endorsement here.'],
         'source_search_order':'Input credits; attached books; held human library and French-school texts; then open primary sources online.',
         'root_approval':False,'central_status_mutations':0,'independent_credits_added':0,'new_mathematical_verdicts':0,
         'printed_statements':[],'whole_volume_human_phase_complete':False,
         'prior_immutable_binding':bind(R/'HUMAN_PICARD_04_REMAINING_FREEZE.json'),'code':bind(Path(__file__))}
    out=[new(R/(PREFIX+'_HISTORICAL_BINDINGS.json'),hist),new(R/(PREFIX+'_SCOPE_INVENTORY.json'),obj)]
    os.chmod(Path(__file__),0o444)
    print(json.dumps({'recorded_at_utc':moment,'counts':obj['counts'],'outputs':out},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
