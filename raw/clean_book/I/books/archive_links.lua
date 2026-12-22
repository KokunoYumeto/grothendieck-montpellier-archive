-- Preserve alignment-row identity until LuaTeX finishes the alignment.
-- fin_row retains its row pointer across append_to_vlist and then marks that
-- exact node unset. Replacing it here strands an unfinished row inside a new
-- box, where fin_align cannot finalize it. The original glyphs then never
-- reach PDF output. Defer only lua-ul's pre-append handling of alignment rows;
-- its existing finalized h/v filters retain all cancellation attributes and
-- draw the unchanged depth-specific strike types. All other calls delegate.
do
 local callback_name = 'pre_append_to_vlist_filter'
 local callback_description = 'add underlines to list'
 assert(luatexbase.in_callback(callback_name, callback_description),
        'archive: expected lua-ul pre-append callback is absent')
 local descriptions = luatexbase.callback_descriptions(callback_name)
 assert(#descriptions == 1 and descriptions[1] == callback_description,
        'archive: review changed pre-append callback order before wrapping lua-ul')
 local original, description = luatexbase.remove_from_callback(callback_name, callback_description)
 assert(type(original) == 'function' and description == callback_description,
        'archive: could not retrieve the original lua-ul callback')
 luatexbase.add_to_callback(callback_name, function(box, location, previous_depth, mirrored)
  if location == 'alignment' then return box end
  return original(box, location, previous_depth, mirrored)
 end, description)
 texio.write_nl('log', 'ARCHIVE-LUAUL alignment-row identity guard installed')
end

-- Montpellier edition link audit, 2026-12-02.
-- Adapted from the supplied ARCHIVE_READERS_2 node traversal. Crucial changes:
-- every marker retains its own URL; no current-scan filter at shipout; trial
-- boxes are silent; PDF /NM records marker IDs for independent annotation audit.
ARCH = {measure=false, markers={}, by_source={}, links=0, pages=0, maxw=0}
local F=ARCH
local A=luatexbase.registernumber('ArchiveLinkAttribute')
local HLIST,VLIST,GLUE,KERN,WHATSIT,GLYPH,PENALTY,MATH=node.id('hlist'),node.id('vlist'),node.id('glue'),node.id('kern'),node.id('whatsit'),node.id('glyph'),node.id('penalty'),node.id('math')
local STARTLINK,ENDLINK,ACTION=node.subtype('pdf_start_link'),node.subtype('pdf_end_link'),node.subtype('pdf_action')
local inert={[GLUE]=true,[KERN]=true,[PENALTY]=true,[WHATSIT]=true,[MATH]=true}
local function escape(s) return (s:gsub('\\','\\\\'):gsub('%(','\\('):gsub('%)','\\)'):gsub('\r',''):gsub('\n','')) end
function F.at(cote,scan,url) F.cote=cote;F.scan=scan;F.url=url end
function F.mark(kind,source,line)
 if F.measure or not F.url or F.url=='' then return end
 local parent=tex.attribute[A] or 0;if parent<1 then parent=0 end
 if source=='' then source=F.cote..'_scan'..F.scan..':'..kind..':'..line end
 local id=F.by_source[source]
 if not id then
  id=#F.markers+1;F.by_source[source]=id
  F.markers[id]={id=id,kind=kind,cote=F.cote,scan=F.scan,url=F.url,source=source,line=line,parent=parent,runs=0,pages={},expansions=0}
 end
 local m=F.markers[id];m.expansions=m.expansions+1
 if parent~=id then m.parent=parent end
 tex.attribute[A]=id
end
local function collect(n,ids,url)
 local v=node.has_attribute(n,A)
 if v and v>0 and F.markers[v] then
  local seen={}
  while v and v>0 and F.markers[v] and F.markers[v].url==url and not seen[v] do
   seen[v]=true;ids[v]=true;v=F.markers[v].parent
  end
 end
 if (n.id==HLIST or n.id==VLIST) and n.head then for q in node.traverse(n.head) do collect(q,ids,url) end end
end
local function cover(id,seen)
 seen=seen or {};if seen[id] then return end;seen[id]=true
 local m=F.markers[id];if not m then return end
 m.runs=m.runs+1;m.pages[F.pages]=true
 if m.parent>0 then cover(m.parent,seen) end
end
local link_lists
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
   while q do collect(q,ids,F.markers[v].url);if q==last then break end;q=q.next end
   local sorted={};for id in pairs(ids) do sorted[#sorted+1]=id;cover(id) end;table.sort(sorted)
   local w,h,d=node.dimensions(box.glue_set,box.glue_sign,box.glue_order,n,last.next)
   local s=node.new(WHATSIT,STARTLINK);s.width=w;s.height=h;s.depth=d
   local a=node.new(WHATSIT,ACTION);a.action_type=3
   a.data='/Subtype/Link/Border[0 0 0]/NM(ARCH'..table.concat(sorted,',')..')/A<</Type/Action/S/URI/URI('..escape(F.markers[v].url)..')>>'
   s.action=a
   local e=node.new(WHATSIT,ENDLINK)
   box.head=node.insert_before(box.head,n,s);node.insert_after(box.head,last,e)
   F.links=F.links+1;n=e.next
  else
   if n.id==HLIST then link_runs(n) elseif n.id==VLIST then link_lists(n) end
   n=n.next
  end
 end
end
link_lists=function(box)
 if not box.head then return end
 for n in node.traverse(box.head) do
  if n.id==HLIST then link_runs(n) elseif n.id==VLIST then link_lists(n) end
 end
end
luatexbase.add_to_callback('pre_shipout_filter',function(box)
 F.pages=F.pages+1
 if box.id==HLIST then link_runs(box) elseif box.id==VLIST then link_lists(box) end
 return true
end,'archive.scanlinks')
luatexbase.add_to_callback('post_linebreak_filter',function(head)
 if F.measure then
  for line in node.traverse_id(HLIST,head) do
   if line.head then local w=node.dimensions(line.glue_set,line.glue_sign,line.glue_order,line.head);if w>F.maxw then F.maxw=w end end
  end
 end
 return head
end,'archive.margin.measure')
-- Discarded margin trials are not part of the printed page. Report every actual
-- overfull box with the engine's exact dimension, keeping trial counts separate.
luatexbase.add_to_callback('hpack_quality',function(incident,detail,head,first,last)
 if incident=='overfull' then
  if F.measure then F.trial_overfull=(F.trial_overfull or 0)+1
  else texio.write_nl('term and log',string.format('Overfull \\hbox (%.5fpt too wide) at lines %d--%d',detail/65536,first,last)) end
 elseif incident=='underfull' and not F.measure and detail>=1000 then
  texio.write_nl('log',string.format('Underfull \\hbox (badness %d) at lines %d--%d',detail,first,last))
 end
end,'archive.quality.report')
F.scales={}
function F.scale(kind,x,y,line)
 F.scales[#F.scales+1]={F.cote or '',F.scan or '',line,kind,x,y,(math.min(math.abs(x),math.abs(y))<0.7-0.00001) and 'below_0.7' or 'pass'}
 if math.min(math.abs(x),math.abs(y))<0.7-0.00001 then
  texio.write_nl('term and log',string.format('ARCHIVE-SCALE below0.7 source=%s/%s line=%d kind=%s x=%.5f y=%.5f',F.cote or '',F.scan or '',line,kind,x,y))
 end
end
function F.resize(w,h,tw,th,line)
 local x=(tw>=0 and w>0) and tw/w or nil
 local y=(th>=0 and h>0) and th/h or nil
 x=x or y or 1;y=y or x or 1
 F.scale('resizebox',x,y,line)
end
function F.summary()
 local f=assert(io.open(tex.jobname..'.archive-links.tsv','w'))
 f:write('marker\tkind\tcote\tscan\ttex_line\tparent\tlinked_runs\tphysical_pages\tsource_id\texpansions\turl\n')
 local missing=0
 for _,m in ipairs(F.markers) do
  local ps={};for p in pairs(m.pages) do ps[#ps+1]=p end;table.sort(ps)
  if m.runs==0 then missing=missing+1 end
  f:write(table.concat({m.id,m.kind,m.cote,m.scan,m.line,m.parent,m.runs,table.concat(ps,','),m.source,m.expansions,m.url},'\t'),'\n')
 end
 f:close()
 local g=assert(io.open(tex.jobname..'.archive-scales.tsv','w'))
 g:write('cote\tscan\ttex_line\tkind\tscale_x\tscale_y\tstatus\n')
 for _,r in ipairs(F.scales) do g:write(table.concat(r,'\t'),'\n') end;g:close()
 texio.write_nl('term and log',string.format('ARCHIVE-AUDIT markers=%d links=%d unlinked=%d pages=%d',#F.markers,F.links,missing,F.pages))
end

-- RESOURCE CONTROL CB-GC-001: collection timing only; no node or payload edits.
-- Lua 5.3 incremental collector. Keep ordinary automatic GC enabled.
do
 local previous_pause=collectgarbage('setpause',100)
 local previous_stepmul=collectgarbage('setstepmul',400)
 local completed_filters=0
 texio.write_nl('log',string.format(
  'ARCHIVE-RESOURCE-GC policy=CB-GC-001 lua=%s pause=100 stepmul=400 old_pause=%d old_stepmul=%d',
  _VERSION,previous_pause,previous_stepmul))
 luatexbase.add_to_callback('pre_shipout_filter',function(head)
  local before=collectgarbage('count')
  collectgarbage('collect')
  completed_filters=completed_filters+1
  if completed_filters % 64 == 0 then
   texio.write_nl('log',string.format(
    'ARCHIVE-RESOURCE-GC completed_filters=%d lua_kb_before=%.3f lua_kb_after=%.3f',
    completed_filters,before,collectgarbage('count')))
  end
  return true
 end,'archive.resource_gc.cb_gc_001')
 luatexbase.declare_callback_rule('pre_shipout_filter',
  'archive.resource_gc.cb_gc_001','after','archive.scanlinks')
end
