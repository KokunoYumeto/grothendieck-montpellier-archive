#!/usr/bin/env python3
"""Independent source-inventory -> master-selection -> shipped PDF mark audit.

Does not import the builder or use its reading_visible column to decide what is
expected. Native page markup determines reading visibility, the complete mark
inventory supplies semantic IDs, and a separate parser checks master branches.
Actual PDF URI annotations are reconciled with the shipout trace as a final
independent physical-file check. No source, master, style, or PDF is modified.
"""
from __future__ import annotations
import argparse
import collections
import csv
import hashlib
import json
import pathlib
import re
from dataclasses import dataclass
import fitz

ROOT = pathlib.Path(__file__).resolve().parents[1]
TARGET = {'unsure', 'illegible'}
NATIVE = {'unsure','illegible','deleted','inserted','handwritten','uline','uuline','margin','ARvisualcancel'}
SHORT = {'unsure':'u','illegible':'g','deleted':'d','inserted':'i','handwritten':'h','uline':'l','uuline':'ll','margin':'m','ARvisualcancel':'c'}
MASTER_MARKS = {'ARdoubt':'unsure','ARdotted':'unsure','ARillegible':'illegible','ARgap':'illegible'}

def read_tsv(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def write_tsv(p, fields, rows):
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t'); w.writerow(fields); w.writerows(rows)

def command(s, i):
    """One TeX control sequence, including escaped special characters."""
    assert s[i] == '\\'
    j = i + 1
    if j == len(s): return '', j
    if s[j].isalpha() or s[j] == '@':
        j += 1
        while j < len(s) and (s[j].isalpha() or s[j] == '@'): j += 1
    else: j += 1
    return s[i+1:j], j

def comment_end(s, i):
    j = s.find('\n', i)
    return len(s) if j < 0 else j + 1

def skip_space(s, i):
    while i < len(s):
        if s[i].isspace(): i += 1
        elif s[i] == '%': i = comment_end(s, i)
        else: break
    return i

def group(s, i):
    i = skip_space(s, i)
    if i >= len(s) or s[i] != '{':
        raise ValueError(f'Expected a group at {i}: {s[i:i+80]!r}')
    start = i + 1; depth = 1; j = start
    while j < len(s):
        if s[j] == '\\': _, j = command(s, j); continue
        if s[j] == '%': j = comment_end(s, j); continue
        if s[j] == '{': depth += 1
        elif s[j] == '}':
            depth -= 1
            if not depth: return s[start:j], j + 1, start
        j += 1
    raise ValueError(f'Unclosed group at {i}')

def arguments(s, i, count):
    out = []
    for _ in range(count):
        body, i, start = group(s, i); out.append((body, start))
    return out, i

def alternatives(s):
    """Top-level textual bars, respecting braces, escapes, and dollar math."""
    spans = []; start = 0; level = 0; math = False; i = 0
    while i < len(s):
        c = s[i]
        if c == '\\': _, i = command(s, i); continue
        if c == '%': i = comment_end(s, i); continue
        if c == '$': math = not math
        elif c == '{': level += 1
        elif c == '}': level -= 1
        elif c == '|' and level == 0 and not math:
            spans.append((start, i)); start = i + 1
        i += 1
    spans.append((start, len(s)))
    return spans

def native_projection(s):
    """Reading text used only to establish clear empty-content suppressions."""
    out = []; i = 0
    while i < len(s):
        if s[i] == '%': i = comment_end(s, i); continue
        if s[i] != '\\': out.append(s[i]); i += 1; continue
        name, j = command(s, i); k = skip_space(s, j)
        if k < len(s) and s[k] == '{':
            body, end, _ = group(s, k)
            if name in {'deleted','ARvisualcancel'}: value = ''
            elif name == 'illegible': value = '[...]'
            elif name == 'unsure':
                a, b = alternatives(body)[0]; value = native_projection(body[a:b])
            elif name in NATIVE: value = native_projection(body)
            else: value = s[i:k+1] + native_projection(body) + '}'
            out.append(value); i = end
        else: out.append(s[i:j]); i = j
    return ''.join(out)

def has_content(s):
    return bool(re.sub(r'[\s{}]', '', native_projection(s)))

def key(kind, sid):
    # TeX's detokenize inserts a space after control words. Whitespace is not
    # part of a folio's semantic identity; exact trace spellings are retained.
    return kind, re.sub(r'\s+', '', sid) if kind == 'mspage' else sid

@dataclass
class NativeMark:
    sid: str
    kind: str
    page: str
    line: int
    source: str
    visible: bool
    reason: str

class SourcePage:
    def __init__(self, text, page, inventory, cancellations):
        self.text = text; self.page = page; self.inventory = inventory
        self.cancellations = cancellations; self.counts = collections.Counter()
        self.marks = []; self.folios = []; self.scans = []; self.errors = []

    def walk(self, s=None, base=0, hidden=''):
        if s is None: s = self.text
        i = 0
        while i < len(s):
            if s[i] == '%': i = comment_end(s, i); continue
            if s[i] != '\\': i += 1; continue
            name, j = command(s, i); k = skip_space(s, j)
            if k >= len(s) or s[k] != '{': i = j; continue
            body, end, start = group(s, k)
            line = self.text.count('\n', 0, base+i) + 1
            reason = hidden
            if not reason:
                for a, b in self.cancellations:
                    if a <= line <= b:
                        reason = f'graphical cancellation {self.page}:L{a}–{b}'; break
            if name in NATIVE:
                self.counts[name] += 1; ordinal = self.counts[name]
                rec = self.inventory.get((name, ordinal))
                sid = rec['source_id'] if rec else f'{self.page}-{SHORT[name]}{ordinal:04}'
                if rec is None:
                    self.errors.append(('native mark missing from inventory', sid, str(line)))
                if name in TARGET:
                    own_reason = reason
                    if name == 'unsure':
                        a, b = alternatives(body)[0]
                        if not own_reason and not has_content(body[a:b]):
                            own_reason = 'first alternative is empty after deletion/selection'
                    self.marks.append(NativeMark(sid,name,self.page,line,body,not own_reason,own_reason))
                if name == 'unsure':
                    for n, (a, b) in enumerate(alternatives(body)):
                        child_reason = reason or (f'unchosen alternative {n+1} of {sid}' if n else '')
                        self.walk(body[a:b], base+start+a, child_reason)
                else:
                    child_reason = reason
                    if not child_reason and name in {'deleted','ARvisualcancel'}:
                        child_reason = f'{"graphical cancellation" if name == "ARvisualcancel" else "deleted ancestor"} {sid}'
                    if not child_reason and name == 'illegible':
                        child_reason = f'illegible argument replaced by gap {sid}'
                    self.walk(body, base+start, child_reason)
            else:
                if name == 'mspage': self.folios.append((body,line,not reason,reason))
                if name == 'scanpage': self.scans.append((body,line,not reason,reason))
                self.walk(body, base+start, reason)
            i = end

def conditional_parts(s, start):
    """Find one ifARfull's matching else/fi, allowing nested TeX conditionals."""
    depth = 1; split = None; i = start
    while i < len(s):
        if s[i] == '%': i = comment_end(s, i); continue
        if s[i] != '\\': i += 1; continue
        name, end = command(s, i)
        if name.startswith('if'): depth += 1
        elif name == 'fi':
            depth -= 1
            if depth == 0:
                return (s[start:split[0]] if split else s[start:i],
                        s[split[1]:i] if split else '', end)
        elif name == 'else' and depth == 1: split = (i,end)
        i = end
    raise ValueError('Unclosed ifARfull')

class MasterPage:
    def __init__(self, page, full):
        self.page = page; self.full = full; self.keys = set(); self.folios = []
        self.scans = []; self.fallback = []; self.selected_vars = {}
        self.parents = collections.defaultdict(set)

    def walk(self, s, ancestors=()):
        i = 0
        while i < len(s):
            if s[i] == '%': i = comment_end(s,i); continue
            if s[i] != '\\': i += 1; continue
            name, j = command(s,i)
            if name == 'ifARfull':
                a,b,end = conditional_parts(s,j); self.walk(a if self.full else b,ancestors); i=end; continue
            if name == 'var':
                args,end = arguments(s,j,4)
                self.selected_vars[args[3][0]] = args[0 if self.full else 1][0]
                self.walk(args[0 if self.full else 1][0],ancestors); i=end; continue
            if name in MASTER_MARKS:
                args,end = arguments(s,j,1 if name == 'ARgap' else 2)
                ident=key(MASTER_MARKS[name],args[0][0]);self.keys.add(ident);self.parents[ident].update(ancestors)
                if len(args)>1: self.walk(args[1][0],ancestors+(ident,))
                i=end; continue
            k = skip_space(s,j)
            if k < len(s) and s[k] == '{':
                body,end,_ = group(s,k)
                if name == 'mspage':
                    sid = self.page+'-ms-'+body; self.folios.append((sid,body));ident=key('mspage',sid);self.keys.add(ident);self.parents[ident].update(ancestors)
                elif name == 'scanpage':
                    sid=self.page+'-scan'; self.scans.append((sid,body));ident=key('scan',sid);self.keys.add(ident);self.parents[ident].update(ancestors)
                elif name in TARGET: self.fallback.append((name,body))
                self.walk(body,ancestors+(ident,) if name in {'mspage','scanpage'} else ancestors); i=end
            else: i=j

def master_pages(text):
    out = []; i=0
    while True:
        m=re.search(r'\\ARscanbegin\s*\{',text[i:])
        if not m: return out
        start=i+m.start(); args,end=arguments(text,start+len('\\ARscanbegin'),3)
        finish=text.index('\\ARendScan',end)
        out.append((args[0][0],args[1][0],text[end:finish])); i=finish+len('\\ARendScan')

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--source',type=pathlib.Path,default=ROOT.parent/'source')
    parser.add_argument('--output',type=pathlib.Path,default=ROOT/'qa/source_mark_audit')
    opt=parser.parse_args(); out=opt.output; out.mkdir(parents=True,exist_ok=True)
    source=opt.source; books=read_tsv(source/'records/BOOKS.tsv'); pages=read_tsv(source/'records/PAGES.tsv')
    cancellations=collections.defaultdict(list)
    cp=ROOT/'review/topos_formal/CUSTOM_CANCELLATIONS.json'
    for r in json.loads(cp.read_text()): cancellations[r['page']].append((r['start_line'],r['end_line']))
    diffs=[]; expected_rows=[]; suppressed=[]; summaries=[]; master_summaries=[]; uri_rows=[]; fingerprints={}
    nm_rows=[]; link_count_rows=[]; inherited_rows=[]; reading_flag_rows=[]
    def track(p): fingerprints[str(p.relative_to(ROOT) if p.is_relative_to(ROOT) else p)]=hashlib.sha256(p.read_bytes()).hexdigest()
    def difference(form,stage,kind,sid,detail): diffs.append([form,stage,kind,sid,detail])
    for metadata in [source/'records/BOOKS.tsv',source/'records/PAGES.tsv',cp,pathlib.Path(__file__).resolve()]:track(metadata)
    for book in books:
        b=book['book']; invpath=ROOT/'records'/f'{b}_marks.tsv'; inv=read_tsv(invpath); track(invpath)
        pp=[r for r in pages if r['cote'] in book['cotes'].split()]; pmap={r['page']:r for r in pp}
        for lang in ('FR','EN'):
            master=ROOT/f'{b}_{lang}_master.tex'; text=master.read_text(); track(master)
            blocks=master_pages(text); blockmap={p:(u,t) for p,u,t in blocks}
            label=f'{b}_{lang}'
            if len(blocks)!=len(blockmap): difference(label,'master scans','scan','', 'duplicate ARscanbegin source page')
            for p in set(pmap)-set(blockmap): difference(label,'master scans','scan',p,'source page absent from master')
            for p in set(blockmap)-set(pmap): difference(label,'master scans','scan',p,'master page absent from PAGES inventory')
            langinv=[r for r in inv if r['language']==lang]
            bypage=collections.defaultdict(dict)
            seen_ids=set()
            for r in langinv:
                ident=(r['kind'],int(r['ordinal']))
                if ident in bypage[r['page']]: difference(label,'inventory','duplicate',r['source_id'],'repeated local kind/ordinal')
                if r['source_id'] in seen_ids:difference(label,'inventory','duplicate',r['source_id'],'semantic source ID reused by two native annotation occurrences')
                seen_ids.add(r['source_id'])
                bypage[r['page']][ident]=r
            source_marks={}; source_folios={}; source_scans={}; actual_master={False:set(),True:set()}; expected={False:set(),True:set()}
            masterparents={False:collections.defaultdict(set),True:collections.defaultdict(set)}
            for page,r in pmap.items():
                path=(source/'french' if lang=='FR' else ROOT/'english_new')/r['cote']/(page+'.tex')
                raw=path.read_text(); track(path); parsed=SourcePage(raw,page,bypage[page],cancellations[page]); parsed.walk()
                for why,sid,detail in parsed.errors: difference(label,'source inventory','annotation',sid,why+': '+detail)
                nativekeys={key(m.kind,m.sid) for m in parsed.marks}
                invkeys={key(x['kind'],x['source_id']) for x in bypage[page].values() if x['kind'] in TARGET}
                for k in invkeys-nativekeys: difference(label,'source inventory',*k,'inventory ID absent from native page traversal')
                for k in nativekeys-invkeys: difference(label,'source inventory',*k,'native source ID absent from inventory')
                source_marks.update({key(m.kind,m.sid):m for m in parsed.marks})
                flags={r['source_id']:r['reading_visible'] for r in bypage[page].values() if r['kind'] in TARGET}
                for m in parsed.marks:
                    if flags.get(m.sid)!=str(m.visible):
                        reading_flag_rows.append([label,m.sid,m.page,m.line,flags.get(m.sid,''),str(m.visible),m.reason,'inventory flag is ancestry metadata, not a fully projected reading expectation'])
                # Full expectations come from the complete inventory, not from
                # a trace or the subset that the builder instantiated.
                expected[True]|=invkeys
                expected[False]|={key(m.kind,m.sid) for m in parsed.marks if m.visible}
                if page not in blockmap: continue
                url,body=blockmap[page]
                if url!=r["archive's viewer"]: difference(label,'scan URL','scan',page,'master URL differs from PAGES.tsv')
                projections={}
                for full in (False,True):
                    obj=MasterPage(page,full);obj.walk(body);projections[full]=obj;actual_master[full]|=obj.keys
                    for child,parents in obj.parents.items():masterparents[full][child].update(parents)
                    for name,content in obj.fallback: difference(label,'untransformed source mark',name,page,content)
                fullp=projections[True]
                if len(parsed.scans)!=1 or len(fullp.scans)!=1:
                    difference(label,'scan occurrence','scan',page,f'native={len(parsed.scans)}, master={len(fullp.scans)}, required=1')
                expected[True].add(key('scan',page+'-scan'))
                if any(x[2] for x in parsed.scans): expected[False].add(key('scan',page+'-scan'))
                source_scans[key('scan',page+'-scan')]=(page,parsed.scans[0][1] if parsed.scans else 0)
                if len(parsed.folios)!=len(fullp.folios):
                    difference(label,'folio occurrence','mspage',page,f'native={len(parsed.folios)}, master={len(fullp.folios)}')
                for (rawfolio,line,visible,why),(sid,masterfolio) in zip(parsed.folios,fullp.folios):
                    k=key('mspage',sid);expected[True].add(k)
                    if visible: expected[False].add(k)
                    source_folios[k]=(page,line,sid,rawfolio,visible,why)
            for full in (False,True):
                form=f'{b}_{lang}_{("complet" if full else "lecture") if lang=="FR" else ("full" if full else "reading")}'
                e=expected[full];masterset=actual_master[full]
                for k in e-masterset: difference(form,'source -> master',*k,'expected live source mark absent from selected master branch')
                for k in masterset-e: difference(form,'source -> master',*k,'selected master contains a mark excluded by native source selection')
                master_summaries.append([form,len(e),len(masterset),len(e-masterset),len(masterset-e)])
                linkpath=ROOT/(form+'.links.tsv');trace=read_tsv(linkpath);track(linkpath)
                trace=[x for x in trace if x['kind'] in TARGET|{'scan','mspage'}]
                linked={key(x['kind'],x['source_id']) for x in trace if int(x['linked_runs'])>0}
                registered={key(x['kind'],x['source_id']) for x in trace}
                for k in e-linked: difference(form,'source -> shipout trace',*k,'expected live source ID has no positive linked run')
                for k in linked-e: difference(form,'source -> shipout trace',*k,'trace links an ID excluded from the source expectation')
                by_number={int(x['marker']):x for x in trace}
                def source_info(k):
                    if k in source_marks:
                        m=source_marks[k];return m.page,m.line,m.sid,m.source
                    if k in source_folios:
                        page,line,sid,arg,_,_=source_folios[k];return page,line,sid,arg
                    page,line=source_scans.get(k,('',0));return page,line,k[1],''
                for x in trace:
                    if not int(x['linked_runs']): difference(form,'PDF zero-ink registration',x['kind'],x['source_id'],'registered but no linked PDF run')
                    if x['source_page'] not in pmap: difference(form,'trace source page',x['kind'],x['source_id'],x['source_page'])
                    nativepage=source_info(key(x['kind'],x['source_id']))[0]
                    if nativepage and nativepage!=x['source_page']:
                        difference(form,'trace source page',x['kind'],x['source_id'],f'native page={nativepage}; trace page={x["source_page"]}')
                # Read physical PDF annotations. Each /NM AR<n,...> identifies
                # the source markers carried by that actual annotation. Check
                # its exact URI for every named marker, not URL-set membership.
                pdfpath=ROOT/(form+'.pdf');track(pdfpath);pdf=fitz.open(pdfpath)
                directcounts=collections.Counter();coveredcounts=collections.Counter();coveredpages=collections.defaultdict(set)
                pdfcounts=collections.Counter();uri_errors=0
                for physical,leaf in enumerate(pdf,1):
                    for link in leaf.get_links():
                        uri=link.get('uri');nm=link.get('id','')
                        if uri:pdfcounts[uri]+=1
                        if not nm.startswith('AR'):
                            if uri:difference(form,'physical PDF /NM','URI',uri,f'URI annotation on p.{physical} has no AR marker name')
                            continue
                        ids=[int(n) for n in nm[2:].split(',')];direct=set()
                        for number in ids:
                            x=by_number.get(number)
                            if x is None:
                                difference(form,'physical PDF /NM','marker',str(number),'PDF annotation names an unregistered marker');continue
                            k=key(x['kind'],x['source_id']);direct.add(k)
                            nativepage=source_info(k)[0]
                            expectedurl=pmap.get(nativepage,{}).get("archive's viewer",'')
                            good=bool(expectedurl) and uri==expectedurl and x['source_page']==nativepage
                            nm_rows.append([form,physical,link.get('xref',''),nm,number,x['kind'],x['source_id'],x['source_page'],nativepage,expectedurl,uri,'OK' if good else 'DIFFERENT'])
                            if not good:
                                uri_errors+=1;difference(form,'physical PDF exact marker URI',x['kind'],x['source_id'],f'p.{physical}: actual={uri}; expected={expectedurl}; trace page={x["source_page"]}; native page={nativepage}')
                        covered=set(direct)
                        for k in direct:covered.update(masterparents[full].get(k,set()))
                        for k in direct:directcounts[k]+=1
                        for k in covered:
                            coveredcounts[k]+=1;coveredpages[k].add(physical)
                            if k not in direct:
                                inherited_rows.append([form,physical,nm,k[0],source_info(k)[2],','.join(source_info(c)[2] for c in sorted(direct) if k in masterparents[full].get(c,set())),'nested parent annotation covers child ink'])
                actual=set(coveredcounts)
                for k in e-actual:difference(form,'source -> physical PDF',*k,'expected live source ID is absent from actual /NM coverage')
                for k in actual-e:difference(form,'source -> physical PDF',*k,'actual /NM coverage includes a source-suppressed ID')
                for x in trace:
                    k=key(x['kind'],x['source_id']);same=int(x['linked_runs'])==coveredcounts[k]
                    pages_in_trace={int(n) for n in x['physical_pages'].split(',') if n}
                    samepages=pages_in_trace==coveredpages[k]
                    link_count_rows.append([form,x['marker'],x['kind'],x['source_id'],x['linked_runs'],directcounts[k],coveredcounts[k],x['physical_pages'],','.join(map(str,sorted(coveredpages[k]))),'OK' if same and samepages else 'DIFFERENT'])
                    if not same:difference(form,'trace -> physical PDF count',*k,f'trace={x["linked_runs"]}; actual coverage={coveredcounts[k]}; direct /NM mentions={directcounts[k]}')
                    if not samepages:difference(form,'trace -> physical PDF pages',*k,f'trace={sorted(pages_in_trace)}; actual={sorted(coveredpages[k])}')
                for k in sorted(e):
                    page,line,sourceid,sourcearg=source_info(k)
                    expected_rows.append([form,k[0],sourceid,page,line,'yes' if k in masterset else 'no','yes' if k in linked else 'no','yes' if k in actual else 'no',sourcearg])
                if not full:
                    for k,m in source_marks.items():
                        if not m.visible:suppressed.append([form,m.kind,m.sid,m.page,m.line,m.reason,m.source])
                    for k,(page,line,sid,arg,visible,why) in source_folios.items():
                        if not visible:suppressed.append([form,'mspage',sid,page,line,why,arg])
                tracecounts=collections.Counter();actualcounts=collections.Counter()
                for x in trace:
                    if x['source_page'] in pmap:
                        url=pmap[x['source_page']]["archive's viewer"]
                        tracecounts[url]+=int(x['linked_runs']);actualcounts[url]+=coveredcounts[key(x['kind'],x['source_id'])]
                for url in set(pdfcounts)|set(tracecounts):
                    uri_rows.append([form,url,tracecounts[url],actualcounts[url],pdfcounts[url],'OK' if tracecounts[url]==actualcounts[url] else 'DIFFERENT'])
                bykind=collections.Counter(k[0] for k in e)
                summaries.append([form,len(e),len(linked),len(actual),len(e-actual),len(actual-e),len(registered-linked),bykind['unsure'],bykind['illegible'],bykind['scan'],bykind['mspage'],sum(tracecounts.values()),sum(pdfcounts.values()),uri_errors,len(pdf)])
    write_tsv(out/'PDF_MARK_AUDIT.tsv',['PDF form','expected live IDs','trace linked IDs','actual PDF covered IDs','missing IDs','unexpected IDs','registered zero-ink IDs','expected doubts','expected illegibles','expected scans','expected folios','trace marker covering runs','physical PDF URI annotations','wrong exact marker URIs','physical PDF pages'],summaries)
    write_tsv(out/'SOURCE_MASTER_AUDIT.tsv',['PDF form','expected source IDs','selected master IDs','missing from master','unexpected in master'],master_summaries)
    write_tsv(out/'EXPECTED_SOURCE_MARKS.tsv',['PDF form','kind','source ID','source page','source line','selected in master','positive shipout trace','covered in actual PDF /NM','source argument'],expected_rows)
    write_tsv(out/'SUPPRESSED_SOURCE_MARKS.tsv',['PDF form','kind','source ID','source page','source line','justification','source argument'],suppressed)
    write_tsv(out/'MARK_AUDIT_DIFFERENCES.tsv',['PDF form','stage','kind','source ID or URI','detail'],diffs)
    write_tsv(out/'PDF_URI_RECONCILIATION.tsv',['PDF form','archive URI','trace marker covering runs','actual marker covering runs','actual unique PDF annotations','result'],uri_rows)
    write_tsv(out/'PDF_NM_URI_AUDIT.tsv',['PDF form','physical page','PDF xref','PDF /NM','marker number','kind','source ID','trace source page','native source page','exact expected URI','actual annotation URI','result'],nm_rows)
    write_tsv(out/'PDF_MARK_LINK_COUNTS.tsv',['PDF form','marker number','kind','source ID','trace covering runs','direct /NM mentions','actual covering runs including nested parents','trace physical pages','actual physical pages','result'],link_count_rows)
    write_tsv(out/'PDF_PARENT_COVERAGE.tsv',['PDF form','physical page','PDF /NM','parent kind','parent source ID','covered child source IDs','reason'],inherited_rows)
    write_tsv(out/'READING_FLAG_COMPARISON.tsv',['master','source ID','source page','source line','inventory reading_visible','independent reading visibility','justification','interpretation'],reading_flag_rows)
    stability=[]
    for name,digest in sorted(fingerprints.items()):
        path=pathlib.Path(name);path=path if path.is_absolute() else ROOT/path
        current=hashlib.sha256(path.read_bytes()).hexdigest();same=digest==current
        stability.append([name,digest,current,'stable' if same else 'CHANGED DURING AUDIT'])
        if not same:difference('all','concurrent input change','file',name,'rerun against final stable inputs')
    write_tsv(out/'INPUT_STABILITY.tsv',['input file','SHA256 used','SHA256 at audit end','status'],stability)
    # Repeat after stability checks so a concurrent rebuild cannot be hidden.
    write_tsv(out/'MARK_AUDIT_DIFFERENCES.tsv',['PDF form','stage','kind','source ID or URI','detail'],diffs)
    write_tsv(out/'INPUT_FINGERPRINTS.tsv',['input file','SHA256'],sorted(fingerprints.items()))
    print(f'{len(summaries)} PDFs; {len(expected_rows)} expected source IDs; {len(suppressed)} justified reading suppressions; {len(diffs)} differences.')
    for x in diffs[:30]:print('\t'.join(map(str,x)))
    return 0 if not diffs else 1

if __name__=='__main__':raise SystemExit(main())
