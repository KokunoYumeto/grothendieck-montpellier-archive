-- Locally authored support for the 23 excerpts selected in Tome II.A.
-- The supplied archive.sty referred to this file, but no supplied archive
-- contained it. This helper audits marks and explicit scaling; it is not a
-- recovered original and does not create per-mark source hyperlinks.
-- The selected excerpts use no ArchiveContext or ArchiveFit calls. Their
-- marginal notes are rendered as blocks by TOME_PREAMBLE, not measured here.
ARCH = {maxw = 0, counts = {}, scaling_operations = 0}
setmetatable(ARCH, {
  __index = function(_, key)
    if key == "measure" then return false end
  end,
  __newindex = function(table, key, value)
    if key == "measure" then
      if value then
        error("Archive margin measurement is unsupported by this excerpt helper; use the documented block-note rendering.")
      end
    else
      rawset(table, key, value)
    end
  end
})

function ARCH.at(cote, scan, url)
  error("ArchiveContext is unsupported by this excerpt helper; the missing original source-link implementation is required.")
end

function ARCH.mark(kind, source_id, line)
  if ARCH.measure then return end
  ARCH.counts[kind] = (ARCH.counts[kind] or 0) + 1
end

function ARCH.scale(kind, horizontal, vertical, line)
  if ARCH.measure then return end
  ARCH.scaling_operations = ARCH.scaling_operations + 1
  if math.min(math.abs(horizontal), math.abs(vertical)) < 0.7 then
    tex.error("Archive excerpt scaled below 0.7", {
      "Review the explicit " .. tostring(kind) .. " at input line " .. tostring(line) .. "."
    })
  end
end

function ARCH.resize(width, height, target_width, target_height, line)
  local x = target_width >= 0 and width > 0 and target_width / width or nil
  local y = target_height >= 0 and height > 0 and target_height / height or nil
  ARCH.scale("resizebox", x or y or 1, y or x or 1, line)
end

function ARCH.summary()
  local file = assert(io.open(tex.jobname .. ".archive_audit.tsv", "w"))
  file:write("kind\tcount\n")
  local kinds = {}
  for kind in pairs(ARCH.counts) do kinds[#kinds + 1] = kind end
  table.sort(kinds)
  for _, kind in ipairs(kinds) do
    file:write(kind, "\t", tostring(ARCH.counts[kind]), "\n")
  end
  file:write("scaling_operations\t", tostring(ARCH.scaling_operations), "\n")
  file:close()
  texio.write_nl("term and log", "ARCHIVE-EXCERPT-AUDIT: mark counts and explicit scaling recorded.")
end
