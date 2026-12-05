-- TOME_II_A adapter for the missing archive_links.lua dependency.
-- The original archive.sty supplies all visible reading marks. This adapter
-- measures marginal-note lines and records marks/scaling; it does not claim
-- to reproduce the unavailable helper's per-glyph hyperlink machinery.
ARCH = {measure=false, maxw=0, marks={}, scales={}, context={}}

function ARCH.at(cote, scan, url)
  ARCH.context = {cote=cote, scan=scan, url=url}
end

function ARCH.mark(kind, source, line)
  if ARCH.measure then return end
  ARCH.marks[kind] = (ARCH.marks[kind] or 0) + 1
end

function ARCH.scale(kind, sx, sy, line)
  table.insert(ARCH.scales, {kind, sx, sy, line})
  if math.min(sx, sy) < 0.7 then
    tex.error('Historical object scaled below 0.7',
      {'Repair this object before releasing the PDF.'})
  end
end

function ARCH.resize(w, h, tw, th, line)
  local sx = tw > 0 and tw / w or nil
  local sy = th > 0 and th / h or nil
  local s = sx and sy and math.min(sx, sy) or sx or sy or 1
  ARCH.scale('resizebox', s, s, line)
end

luatexbase.add_to_callback('post_linebreak_filter', function(head)
  if ARCH.measure then
    for n in node.traverse_id(node.id('hlist'), head) do
      if n.head then
        local w = node.dimensions(n.glue_set, n.glue_sign,
                                  n.glue_order, n.head)
        ARCH.maxw = math.max(ARCH.maxw, w)
      end
    end
  end
  return head
end, 'tome_archive_note_measurement')

function ARCH.summary()
  local names = {}
  for k in pairs(ARCH.marks) do names[#names+1] = k end
  table.sort(names)
  local f = assert(io.open(tex.jobname .. '.archive_audit.tsv', 'w'))
  f:write('kind\tcount\n')
  for _,k in ipairs(names) do
    f:write(k, '\t', ARCH.marks[k], '\n')
    texio.write_nl('log', 'TOME-ARCHIVE-MARK ' .. k .. ' ' .. ARCH.marks[k])
  end
  f:write('scaling_operations\t', #ARCH.scales, '\n')
  f:close()
  texio.write_nl('log', 'TOME-ARCHIVE-ADAPTER visible reading marks retained; '
    .. 'source links supplied by passage headings; per-glyph links unavailable')
end
