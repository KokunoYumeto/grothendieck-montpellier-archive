#!/usr/bin/env python3
"""Measure constructed and shipped glyphs in every canceled aligned environment.

This scratch diagnostic adds only a Lua attribute assignment immediately before
and after each existing environment: no TeX group, box, kern, or extra glyph.
It runs full book masters with their settled auxiliary files. Its callbacks
observe the lists before lua-ul modifies them and again at shipout. These are
technical glyph-presence checks, not a proof of transcription correctness.
"""
from pathlib import Path
import argparse,csv,hashlib,json,re,shutil,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor,as_completed
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(Path(__file__).resolve().parent))
from archive_walker import occurrences,group_end
from census_deleted_alignments import alignment_ranges
from census_canceled_operators import construct_end,TARGETS
from tex_environment import environment

LUA=r'''
AlignmentInkAudit={stack={},records={},lookup={},pages=0}
local F=AlignmentInkAudit
local A=luatexbase.registernumber('ArchiveAlignmentAuditAttribute')
local H,V,G=node.id('hlist'),node.id('vlist'),node.id('glyph')
function F.begin(name)
 local old=tex.attribute[A] or -2147483647
 local id=F.lookup[name]
 if not id then id=#F.records+1;F.lookup[name]=id;F.records[id]={name=name,parent=(old>0 and old or 0),max=0,ship=0,maxchars={},shipchars={},pages={}} end
 F.stack[#F.stack+1]=old;tex.attribute[A]=id
end
function F.finish()
 assert(#F.stack>0,'alignment audit stack underflow')
 tex.attribute[A]=table.remove(F.stack)
end
local function collect(head,out)
 if not head then return end
 for n in node.traverse(head) do
  if n.id==G then
   local id=node.has_attribute(n,A)
   local seen={}
   while id and id>0 and F.records[id] and not seen[id] do
    seen[id]=true
    local r=out[id] or {total=0,chars={}};out[id]=r;r.total=r.total+1
    local key=tostring(n.char)
    r.chars[key]=(r.chars[key] or 0)+1
    id=F.records[id].parent
   end
  elseif n.id==H or n.id==V then collect(n.head,out) end
 end
end
local function built(head)
 if ARCH and ARCH.measure then return head end
 local sums={};collect(head,sums)
 for id,s in pairs(sums) do
  local r=F.records[id]
  if s.total>r.max then r.max=s.total;r.maxchars=s.chars end
 end
 return head
end
for _,cb in ipairs({'hpack_filter','vpack_filter'}) do
 luatexbase.add_to_callback(cb,built,'archive.alignment.ink.before')
 luatexbase.declare_callback_rule(cb,'archive.alignment.ink.before','before','add underlines to list')
end
luatexbase.add_to_callback('pre_append_to_vlist_filter',function(box) built(box);return box end,'archive.alignment.ink.before')
luatexbase.declare_callback_rule('pre_append_to_vlist_filter','archive.alignment.ink.before','before','add underlines to list')
luatexbase.add_to_callback('pre_shipout_filter',function(box)
 F.pages=F.pages+1;local sums={};collect(box,sums)
 for id,s in pairs(sums) do
  local r=F.records[id];r.ship=r.ship+s.total;r.pages[F.pages]=true
  for c,n in pairs(s.chars) do r.shipchars[c]=(r.shipchars[c] or 0)+n end
 end
 return true
end,'archive.alignment.ink.shipped')
function F.summary()
 local f=assert(io.open(tex.jobname..'.alignment-ink.tsv','w'))
 f:write('id\tmaximum_constructed_glyphs\tshipped_glyphs\tphysical_pages\tmissing_from_maximum\n')
 for _,r in ipairs(F.records) do
  local ps={};for p in pairs(r.pages) do ps[#ps+1]=p end;table.sort(ps)
  local absent=0;for c,n in pairs(r.maxchars) do absent=absent+math.max(0,n-(r.shipchars[c] or 0)) end
  f:write(table.concat({r.name,r.max,r.ship,table.concat(ps,','),absent},'\t'),'\n')
 end
 f:close();assert(#F.stack==0,'alignment audit stack not empty')
end
'''

PREAMBLE=r'''
\newattribute\ArchiveAlignmentAuditAttribute
\directlua{dofile('alignment_ink.lua')}
\protected\def\ArchiveAlignmentAuditBegin#1{\directlua{AlignmentInkAudit.begin('\luaescapestring{#1}')}}
\protected\def\ArchiveAlignmentAuditEnd{\directlua{AlignmentInkAudit.finish()}}
\AtEndDocument{\clearpage\directlua{AlignmentInkAudit.summary()}}
'''

def active_full(text):
    clean=list(text)
    for m in re.finditer(r'\\ArchiveDoubt\{',text):
        e=group_end(text,m.end()-1);op=e+1
        while op<len(text) and text[op].isspace():op+=1
        if op<len(text) and text[op]=='{':
            end=group_end(text,op)
            for k in range(op+1,end):
                if clean[k]!='\n':clean[k]=' '
    return ''.join(clean)

def instrument(text,targets):
    inventory=[]
    def block(m):
        page,lang,body=m[1],m[2],m[3]
        if (lang,page) not in targets:return m[0]
        clean=active_full(body)
        expected=targets[lang,page]
        collected=[];dels=[o for o in occurrences(clean,collected) if o['macro'] in ('deleted','xout')]
        kinds={r.get('audit_kind','aligned') for r in expected}
        ranges=[]
        if 'aligned' in kinds:
            ranges.extend((s,e,'aligned') for s,e,v in alignment_ranges(clean) if any(d['start']<s and e<=d['end'] for d in dels))
        if 'operator' in kinds:
            ranges.extend((s,construct_end(clean,s,macro),'operator') for kind,macro,s,math,inside in collected
                          if kind=='cmd' and macro in TARGETS and any(d['start']<s<d['end'] for d in dels))
        ranges.sort()
        assert len(ranges)==len(expected),(lang,page,len(ranges),len(expected))
        edits=[]
        counters={}
        for (s,e,kind),source in zip(ranges,expected):
            assert kind==source.get('audit_kind','aligned'),(lang,page,kind,source)
            counters[kind]=counters.get(kind,0)+1
            ident=f'{lang}:{page}:{kind}{counters[kind]:03d}'
            inventory.append(dict(source,audit_id=ident))
            edits.extend([(s,r'\ArchiveAlignmentAuditBegin{'+ident+'}'),(e,r'\ArchiveAlignmentAuditEnd ')])
        for offset,extra in sorted(edits,reverse=True):body=body[:offset]+extra+body[offset:]
        return m[0][:m.start(3)-m.start()]+body+m[0][m.end(3)-m.start():]
    text=re.sub(r'% BEGIN_SOURCE (\S+) (fr|en) [^\n]*\n(.*?)% END_SOURCE \1',block,text,flags=re.S)
    text=text.replace(r'\begin{document}',PREAMBLE+'\n'+r'\begin{document}',1)
    return text,inventory

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--masters',type=Path,required=True);p.add_argument('--style',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);p.add_argument('--jobs',type=int,default=3)
    p.add_argument('--book',action='append');p.add_argument('--passes',type=int,default=1)
    p.add_argument('--plain',action='store_true',help='Compile the identical masters without diagnostic attribute assignments; compare their PDFs separately.')
    p.add_argument('--scope',choices=['aligned','operators','all'],default='aligned')
    p.add_argument('--all-books',action='store_true',help='Include full books with no censused objects, for complete glyph-control builds.')
    p.add_argument('--settle',action='store_true',help='Stop when aux/toc/out bytes are unchanged, up to --passes.')
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    census=[]
    if a.scope in ('aligned','all'):
        census.extend(dict(r,audit_kind='aligned') for r in json.loads((ROOT/'reports/canceled_alignments/CANCELED_ALIGNMENT_CENSUS.json').read_text())['alignments'])
    if a.scope in ('operators','all'):
        census.extend(dict(r,audit_kind='operator') for r in json.loads((ROOT/'reports/canceled_operators/CANCELED_OPERATOR_CENSUS.json').read_text())['constructs'])
    targets={}
    for r in census:targets.setdefault((r['language'],r['page']),[]).append(r)
    for r in targets.values():r.sort(key=lambda x:x['start_offset'])
    jobs=[]
    for path in sorted(a.masters.glob('*.tex')):
        if not any(k in path.stem for k in ('EN_full','FR_complet')):continue
        if a.book and path.stem not in a.book:continue
        source,inventory=instrument(path.read_text(),targets)
        if a.plain:source=path.read_text()
        if inventory or a.all_books:jobs.append((path,source,inventory))
    def one(job):
        path,source,inventory=job;folder=a.output/path.stem;folder.mkdir(exist_ok=True)
        for f in a.masters.glob('*.sty'):shutil.copy2(f,folder/f.name)
        for f in a.masters.glob('archive*.lua'):shutil.copy2(f,folder/f.name)
        shutil.copy2(a.style,folder/'archive.sty')
        for ext in ('.aux','.toc','.out'):
            src=path.with_suffix(ext)
            if src.exists():shutil.copy2(src,folder/src.name)
        (folder/path.name).write_text(source);(folder/'alignment_ink.lua').write_text(LUA)
        (folder/'inventory.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2)+'\n')
        results=[]
        for n in range(1,a.passes+1):
            def auxhash():
                return hashlib.sha256(b''.join((folder/(path.stem+e)).read_bytes() if (folder/(path.stem+e)).exists() else b'' for e in ('.aux','.toc','.out'))).hexdigest()
            previous_aux=auxhash()
            start=time.time();r=subprocess.run(['lualatex','-halt-on-error','-interaction=nonstopmode','-file-line-error',path.name],cwd=folder,env=environment(),capture_output=True,text=True,timeout=300)
            (folder/f'pass{n}.stdout').write_text(r.stdout+r.stderr)
            ink=folder/(path.stem+'.alignment-ink.tsv')
            rows=list(csv.DictReader(ink.open(),delimiter='\t')) if ink.exists() else []
            result=dict(book=path.stem,pass_number=n,instrumented=not a.plain,result='pass' if r.returncode==0 else 'fail',returncode=r.returncode,seconds=round(time.time()-start,2),expected_environments=len(inventory),measured_environments=len(rows),zero_shipped=[x['id'] for x in rows if int(x['shipped_glyphs'])==0],partial_loss=[x for x in rows if int(x['missing_from_maximum'])>0],rows=rows,master_sha256=hashlib.sha256((folder/path.name).read_bytes()).hexdigest(),style_sha256=hashlib.sha256((folder/'archive.sty').read_bytes()).hexdigest())
            result['auxiliary_files_stable']=previous_aux==auxhash()
            results.append(result);print(json.dumps({k:v for k,v in result.items() if k!='rows'}),flush=True)
            if r.returncode:break
            if a.settle and result['auxiliary_files_stable']:break
        (folder/'results.json').write_text(json.dumps(results,indent=2)+'\n');return results
    allresults=[]
    with ThreadPoolExecutor(a.jobs) as pool:
        for future in as_completed([pool.submit(one,j) for j in jobs]):allresults.extend(future.result())
    (a.output/'results.json').write_text(json.dumps(allresults,indent=2)+'\n')
    last_by_book={r['book']:r for r in allresults}
    if any(r['result']!='pass' for r in allresults) or (a.settle and any(not r['auxiliary_files_stable'] for r in last_by_book.values())):
        raise SystemExit(1)
if __name__=='__main__':main()
