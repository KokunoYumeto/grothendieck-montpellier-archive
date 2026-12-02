-- Scan hyperlinks are added to actual glyph/math runs at shipout. No content is
-- scaled here. A single annotation can cover several nested source marks.
AR={measure=false,maxw=0,markers={},by_source={},links=0,pages=0,overflows={},trial_overfull=0}
local F=AR
local A=luatexbase.registernumber('ARattr')
local H,V,G,K,W,Y,P,M=node.id('hlist'),node.id('vlist'),node.id('glue'),node.id('kern'),node.id('whatsit'),node.id('glyph'),node.id('penalty'),node.id('math')
local SL,EL,ACT=node.subtype('pdf_start_link'),node.subtype('pdf_end_link'),node.subtype('pdf_action')
local inert={[G]=true,[K]=true,[P]=true,[W]=true,[M]=true}
local function register(kind,source,line)
  local id=F.by_source[source]
  if not id then
    id=#F.markers+1;F.by_source[source]=id
    F.markers[id]={id=id,source=source,kind=kind,cote=F.cote,scan=F.scan,url=F.url,line=line,parent=0,runs=0,pages={},expansions=0,proxy=false,extras={}}
  end
  return id
end
function F.at(cote,scan,url,hidden,reading,all)
  F.cote=cote;F.scan=scan;F.url=url;F.current=cote..'_scan'..string.format('%03d',tonumber(scan))
  F.proxies={}
  for source,kind in string.gmatch(all or hidden,'([^,:]+):([^,]+)') do
    local id=register(kind,source,tex.inputlineno)
    F.markers[id].proxy=reading and string.find(','..hidden..',',','..source..':'..kind..',',1,true)~=nil
    F.proxies[#F.proxies+1]=id
  end
end
function F.mark(kind,source,line)
  if F.measure or not F.cote then return end
  local parent=tex.attribute[A];if not parent or parent<1 then parent=0 end
  local id=register(kind,source,line);local m=F.markers[id]
  m.expansions=m.expansions+1
  if id~=parent then m.parent=parent end
  if kind=='scan' then m.extras=F.proxies or {} end
  tex.attribute[A]=id
end
local function collect(n,ids,url)
  local v=node.has_attribute(n,A)
  -- Underline templates are cached by lua-ul and may retain the attribute
  -- of their first use. A reused rule is not a second source occurrence.
  if v and v>0 and F.markers[v].url==url then
    ids[v]=true
    for _,extra in ipairs(F.markers[v].extras or {}) do ids[extra]=true end
  end
  if (n.id==H or n.id==V) and n.head then for q in node.traverse(n.head) do collect(q,ids,url) end end
end
local function cover(id,seen)
  local m=F.markers[id];if not m or seen[id] then return end;seen[id]=true
  m.runs=m.runs+1;m.pages[F.pages]=true
  if m.parent>0 then cover(m.parent,seen) end
end
local lists
local function runs(box)
  local n=box.head
  while n do
    local v=node.has_attribute(n,A)
    if v and v>0 and F.markers[v] and not inert[n.id] then
      local last,m=n,n.next
      while m do
        if inert[m.id] then elseif node.has_attribute(m,A)==v then last=m else break end
        m=m.next
      end
      local ids={};local q=n
      while q do collect(q,ids,F.markers[v].url);if q==last then break end;q=q.next end
      local sorted={};for id in pairs(ids) do sorted[#sorted+1]=id;cover(id,{}) end;table.sort(sorted)
      local w,h,d=node.dimensions(box.glue_set,box.glue_sign,box.glue_order,n,last.next)
      local s=node.new(W,SL);s.width=w;s.height=h;s.depth=d
      local a=node.new(W,ACT);a.action_type=3
      a.data='/Subtype/Link/Border[0 0 0]/NM(AR'..table.concat(sorted,',')..')/A<</Type/Action/S/URI/URI('..F.markers[v].url..')>>'
      s.action=a;local e=node.new(W,EL)
      box.head=node.insert_before(box.head,n,s);node.insert_after(box.head,last,e)
      F.links=F.links+1;n=e.next
    else
      if n.id==H then runs(n) elseif n.id==V then lists(n) end
      n=n.next
    end
  end
end
lists=function(box)
  if box.head then for n in node.traverse(box.head) do if n.id==H then runs(n) elseif n.id==V then lists(n) end end end
end
luatexbase.add_to_callback('pre_shipout_filter',function(box)
  F.pages=F.pages+1
  if box.id==H then runs(box) elseif box.id==V then lists(box) end
  return true
end,'archive.scanlinks')
luatexbase.add_to_callback('post_linebreak_filter',function(head)
  if F.measure then
    for line in node.traverse_id(H,head) do
      if line.head then local w=node.dimensions(line.glue_set,line.glue_sign,line.glue_order,line.head);if w>F.maxw then F.maxw=w end end
    end
  end
  return head
end,'archive.marginmeasure')
luatexbase.add_to_callback('hpack_quality',function(incident,detail,head,first,last)
  if incident=='overfull' then
    if F.measure then F.trial_overfull=F.trial_overfull+1
    else
      texio.write_nl('term and log',string.format('Overfull \\hbox (%.5fpt too wide) at lines %d--%d',detail/65536,first,last))
      F.overflows[#F.overflows+1]={F.current or 'front',detail/65536,first,last}
    end
  end
end,'archive.boxreport')
function F.summary()
  local f=assert(io.open(tex.jobname..'.ar-links.tsv','w'))
  f:write('marker\tkind\tcote\tscan\ttex line\tparent\tlinked runs\tphysical pages\tsource id\texpansions\tscan proxy\n')
  local missing=0
  for _,m in ipairs(F.markers) do
    local ps={};for p in pairs(m.pages) do ps[#ps+1]=p end;table.sort(ps)
    if m.runs==0 then missing=missing+1 end
    f:write(table.concat({m.id,m.kind,m.cote,m.scan,m.line,m.parent,m.runs,table.concat(ps,','),m.source,m.expansions,tostring(m.proxy)},'\t'),'\n')
  end;f:close()
  local g=assert(io.open(tex.jobname..'.ar-overflow.tsv','w'));g:write('source page\tpoints\tfirst line\tlast line\n')
  for _,r in ipairs(F.overflows) do g:write(table.concat(r,'\t'),'\n') end;g:close()
  texio.write_nl('term and log',string.format('AR-AUDIT markers=%d links=%d unlinked=%d pages=%d discarded_margin_trials=%d',#F.markers,F.links,missing,F.pages,F.trial_overfull))
end
