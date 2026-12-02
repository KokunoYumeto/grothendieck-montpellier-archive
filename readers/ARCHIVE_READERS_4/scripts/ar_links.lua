-- Node-level source links and breakable editorial strokes for LuaLaTeX.
-- No text, mathematical symbol, diagram or page is rescaled here.
AR = {markers={}, by_source={}, pages=0, links=0, measure=false,
      shortnotes=0, blocknotes=0, trial_overfull=0, maxw=0, scalings={}}
local F=AR
local A=luatexbase.registernumber('ARattr')
local D=luatexbase.registernumber('ARdecor')
local H,V,G,K,W,Y,P,M = node.id('hlist'),node.id('vlist'),node.id('glue'),node.id('kern'),node.id('whatsit'),node.id('glyph'),node.id('penalty'),node.id('math')
local inert={[G]=true,[K]=true,[P]=true,[W]=true,[M]=true}
local function esc(s) return (s:gsub('\\','\\\\'):gsub('%(','\\('):gsub('%)','\\)')) end
function F.at(page,url) F.page=page; F.url=url end
function F.mark(source,kind)
  if F.measure then return end
  local parent=tex.attribute[A] or 0
  if parent<1 then parent=0 end
  local id=F.by_source[source]
  if not id then
    id=#F.markers+1;F.by_source[source]=id
    F.markers[id]={source=source,kind=kind,page=F.page,url=F.url,parent=parent,runs=0,pages={},expansions=0}
  end
  local m=F.markers[id];m.expansions=m.expansions+1
  if id~=parent then m.parent=parent end
  tex.attribute[A]=id
end
function F.decorate(flag)
  local d=tex.attribute[D] or 0;if d<0 then d=0 end
  tex.attribute[D]=d | flag
end
function F.scale(natural,target,line)
  if F.measure or natural<=0 then return end
  F.scalings[#F.scalings+1]={F.page or 'front',line,natural/65536,target/65536,target/natural}
end
local function collect(n,ids)
  local v=node.has_attribute(n,A)
  if v and v>0 then ids[v]=true end
  if (n.id==H or n.id==V) and n.head then for q in node.traverse(n.head) do collect(q,ids) end end
end
local function cover(id,seen)
  if seen[id] then return end;seen[id]=true
  local m=F.markers[id];if not m then return end
  m.runs=m.runs+1;m.pages[F.pages]=true
  if m.parent>0 then cover(m.parent,seen) end
end
local function literal(code)
  local n=node.new(W,'pdf_literal');n.mode=0;n.data=code;return n
end
local function stroke(d,w)
  local t={'q'};w=w/65536*72/72.27
  if d & 1 ~=0 then t[#t+1]=string.format('0.58 G 0.26 w [0.30 1.25] 0 d 0 -1.65 m %.5f -1.65 l S [] 0 d',w) end
  if d & 2 ~=0 then t[#t+1]=string.format('0.35 G 0.35 w 0 2.5 m %.5f 2.5 l S',w) end
  if d & 4 ~=0 then t[#t+1]=string.format('0 G 0.34 w 0 -1.45 m %.5f -1.45 l S',w) end
  if d & 8 ~=0 then t[#t+1]=string.format('0 G 0.30 w 0 -2.7 m %.5f -2.7 l S',w) end
  t[#t+1]='Q';return table.concat(t,' ')
end
local link_lists
local function decorate_runs(box)
  local n=box.head
  while n do
    local d=node.has_attribute(n,D)
    if d and d>0 and not inert[n.id] then
      local last,m=n,n.next
      while m do
        if inert[m.id] then
        elseif node.has_attribute(m,D)==d then last=m
        else break end
        m=m.next
      end
      local w=node.dimensions(box.glue_set,box.glue_sign,box.glue_order,n,last.next)
      box.head=node.insert_before(box.head,n,literal(stroke(d,w)))
      n=last.next
    else
      if n.id==H then decorate_runs(n) elseif n.id==V then for q in node.traverse(n.head) do if q.id==H then decorate_runs(q) end end end
      n=n.next
    end
  end
end
local function link_runs(box)
  local n=box.head
  while n do
    local v=node.has_attribute(n,A)
    if v and v>0 and F.markers[v] and not inert[n.id] then
      local last,m=n,n.next
      while m do
        if inert[m.id] then
        elseif node.has_attribute(m,A)==v then last=m
        else break end
        m=m.next
      end
      local ids={};local q=n
      while q do collect(q,ids);if q==last then break end;q=q.next end
      local sorted={};local seen={}
      for id in pairs(ids) do sorted[#sorted+1]=id;cover(id,seen) end;table.sort(sorted)
      local w,h,d=node.dimensions(box.glue_set,box.glue_sign,box.glue_order,n,last.next)
      local s=node.new(W,'pdf_start_link');s.width=w;s.height=h;s.depth=d
      local a=node.new(W,'pdf_action');a.action_type=3
      a.data='/Subtype/Link/Border[0 0 0]/NM(AR'..table.concat(sorted,',')..')/A<</Type/Action/S/URI/URI('..esc(F.markers[v].url)..')>>'
      s.action=a
      local e=node.new(W,'pdf_end_link')
      box.head=node.insert_before(box.head,n,s);node.insert_after(box.head,last,e)
      F.links=F.links+1;n=e.next
    else
      if n.id==H then link_runs(n) elseif n.id==V then link_lists(n) end
      n=n.next
    end
  end
end
link_lists=function(box)
  for n in node.traverse(box.head) do
    if n.id==H then link_runs(n) elseif n.id==V then link_lists(n) end
  end
end
local function decorations(box)
  for n in node.traverse(box.head) do if n.id==H then decorate_runs(n) elseif n.id==V then decorations(n) end end
end
luatexbase.add_to_callback('pre_shipout_filter',function(box)
  F.pages=F.pages+1
  if box.id==H then decorate_runs(box);link_runs(box) elseif box.id==V then decorations(box);link_lists(box) end
  return true
end,'archive.source.links')
luatexbase.add_to_callback('post_linebreak_filter',function(head)
  if F.measure then
    for line in node.traverse_id(H,head) do
      if line.head then local w=node.dimensions(line.glue_set,line.glue_sign,line.glue_order,line.head);if w>F.maxw then F.maxw=w end end
    end
  end
  return head
end,'archive.measure.notes')
luatexbase.add_to_callback('hpack_quality',function(incident,detail,head,first,last)
  if incident=='overfull' then
    if F.measure then F.trial_overfull=F.trial_overfull+1
    else texio.write_nl('term and log',string.format('Overfull \\hbox (%.5fpt too wide) at lines %d--%d',detail/65536,first,last)) end
  elseif incident=='underfull' and not F.measure and detail>=1000 then
    texio.write_nl('log',string.format('Underfull \\hbox (badness %d) at lines %d--%d',detail,first,last))
  end
end,'archive.box.quality')
function F.summary()
  local f=assert(io.open(tex.jobname..'.links.tsv','w'))
  f:write('marker\tsource_id\tkind\tsource_page\tlinked_runs\tphysical_pages\texpansions\n')
  local missing=0
  for id,m in ipairs(F.markers) do
    local pages={};for p in pairs(m.pages) do pages[#pages+1]=p end;table.sort(pages)
    if m.runs==0 then missing=missing+1 end
    f:write(table.concat({id,m.source,m.kind,m.page,m.runs,table.concat(pages,','),m.expansions},'\t'),'\n')
  end
  f:close()
  local sf=assert(io.open(tex.jobname..'.scales.tsv','w'))
  sf:write('source_page\ttex_line\tnatural_width_pt\ttarget_width_pt\tscale_factor\n')
  for _,s in ipairs(F.scalings) do sf:write(table.concat(s,'\t'),'\n') end
  sf:close()
  texio.write_nl('term and log',string.format('AR-AUDIT markers=%d links=%d unlinked=%d pages=%d margin_short=%d margin_block=%d discarded_trial_overfull=%d',#F.markers,F.links,missing,F.pages,F.shortnotes,F.blocknotes,F.trial_overfull))
end
