-- Provenance log for excerpts printed by the standalone bilingual reader.
-- The archival styles supply the visible uncertainty, deletion and insertion marks.
-- Each excerpt carries its cote, scan, physical line range and edition link in print.
local context = "excerpt"
local totals = {mark = 0, scale = 0, resize = 0}
local function record(kind, detail)
  totals[kind] = totals[kind] + 1
  texio.write_nl("log", "BOOK-EXCERPT " .. context .. " " .. kind .. " " .. detail)
end
ARCH = {}
function ARCH.at(cote, scan, url)
  context = tostring(cote) .. "/" .. tostring(scan)
  texio.write_nl("log", "BOOK-EXCERPT source " .. context .. " " .. tostring(url))
end
function ARCH.mark(kind, source, line)
  record("mark", string.format("%s %s line %s", kind, source, line))
end
function ARCH.resize(width, height, target_width, target_height, line)
  record("resize", string.format("%s x %s sp -> %s x %s sp, line %s",
    width, height, target_width, target_height, line))
end
function ARCH.scale(kind, x, y, line)
  record("scale", string.format("%s factors %s, %s, line %s", kind, x, y, line))
end
function ARCH.summary()
  texio.write_nl("log", string.format("BOOK-EXCERPT totals: marks %d, resizes %d, scales %d",
    totals.mark, totals.resize, totals.scale))
end
