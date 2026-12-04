-- Rendering support for the supplied archive.sty. The attached corpus did not
-- contain its external archive_links.lua. Source locations are printed by
-- hislayer, while this authored adapter counts marks and reports scaling.
ARCH = {measure = false, maxw = 0, marks = 0, source = {}, resizes = 0}
function ARCH.mark(kind, source_id, line)
  ARCH.marks = ARCH.marks + 1
end
function ARCH.at(cote, scan, url)
  ARCH.source = {cote = cote, scan = scan, url = url}
end
function ARCH.resize(width, height, target_width, target_height, line)
  ARCH.resizes = ARCH.resizes + 1
  local sx = target_width >= 0 and target_width / math.max(width, 1) or nil
  local sy = target_height >= 0 and target_height / math.max(height, 1) or nil
  local scale = sx or sy or 1
  if sx and sy then scale = math.min(sx, sy) end
  texio.write_nl('log', string.format('ARCHIVE-RESIZE line %s scale %.5f', line, scale))
end
function ARCH.scale(kind, sx, sy, line)
  texio.write_nl('log', string.format('ARCHIVE-SCALE %s line %s x %.5f y %.5f', kind, line, sx, sy))
end
function ARCH.summary()
  texio.write_nl('log', string.format('ARCHIVE-SUMMARY marks %d explicit-resizes %d', ARCH.marks, ARCH.resizes))
end
