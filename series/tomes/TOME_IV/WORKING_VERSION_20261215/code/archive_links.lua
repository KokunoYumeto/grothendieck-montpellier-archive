-- Original compatibility adapter for the archive.sty supplied with Book IV.
-- That input style requests archive_links.lua, which was absent from all inputs
-- and from a Drive filename search. This file is newly written, not the missing
-- original. The selected hisblock passages have explicit source URLs supplied
-- by fill_his.py; this adapter records marks and scale operations and measures
-- marginal notes. It does not claim per-glyph hyperlinks from the absent file.

ARCH = {measure=false, maxw=0, marks={}, scales={}, context={}}

local function safe(value)
  return tostring(value or ''):gsub('[\t\r\n]', ' ')
end

function ARCH.at(cote, scan, url)
  ARCH.context = {cote=cote, scan=scan, url=url}
end

function ARCH.mark(kind, source_id, line)
  if ARCH.measure then return end
  ARCH.marks[#ARCH.marks+1] = {
    kind=kind, source_id=source_id, line=line,
    cote=ARCH.context.cote or '', scan=ARCH.context.scan or '',
    url=ARCH.context.url or ''
  }
end

local function scale_record(kind, sx, sy, line)
  if not sx or not sy or sx <= 0 or sy <= 0 then
    tex.error('Archive scale has a nonpositive or nonnumeric factor')
    return
  end
  ARCH.scales[#ARCH.scales+1] = {kind=kind, sx=sx, sy=sy, line=line}
  if math.min(sx, sy) < 0.7 then
    tex.error('Archive object scaled below 0.7',
      {'Repair the object spacing or break the display before delivery.'})
  end
end

function ARCH.scale(kind, sx, sy, line)
  scale_record(kind, sx, sy, line)
end

function ARCH.resize(width, height, target_width, target_height, line)
  local sx, sy = 1, 1
  if target_width >= 0 and width > 0 then sx=target_width/width end
  if target_height >= 0 and height > 0 then sy=target_height/height end
  if target_width < 0 then sx=sy end
  if target_height < 0 then sy=sx end
  scale_record('resizebox', sx, sy, line)
end

local hlist_id=node.id('hlist')
local function measure_lines(head)
  if not ARCH.measure then return head end
  for item in node.traverse(head) do
    if item.id == hlist_id and item.head then
      -- Natural width is a conservative test for the ragged-right trial notes
      -- used by archive.sty. It never silently accepts a shrunken wide object.
      local width=node.dimensions(item.head)
      ARCH.maxw=math.max(ARCH.maxw, width or 0)
    end
  end
  return head
end
luatexbase.add_to_callback('post_linebreak_filter', measure_lines,
  'TOME_IV archive marginal-note measurement')

function ARCH.summary()
  local path=tex.jobname .. '.archive_audit.tsv'
  local output=assert(io.open(path, 'w'))
  output:write('kind\tsource_id\tline\tcote\tscan\turl\tscale_x\tscale_y\n')
  for _, mark in ipairs(ARCH.marks) do
    output:write(table.concat({safe(mark.kind),safe(mark.source_id),
      safe(mark.line),safe(mark.cote),safe(mark.scan),safe(mark.url),'',''},'\t'),'\n')
  end
  for _, scale in ipairs(ARCH.scales) do
    output:write(table.concat({safe(scale.kind),'',safe(scale.line),'','','',
      safe(scale.sx),safe(scale.sy)},'\t'),'\n')
  end
  output:close()
  texio.write_nl('term and log', 'TOME_IV archive adapter: ' .. #ARCH.marks ..
    ' source marks; ' .. #ARCH.scales .. ' explicit scale operations; audit ' .. path)
end
