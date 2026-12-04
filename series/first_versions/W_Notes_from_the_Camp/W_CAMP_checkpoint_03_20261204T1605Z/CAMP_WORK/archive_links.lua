-- Authored portability adapter for the selected Camp-reader passages.
-- Retains source-context and mark counts; no source text or inferred links are emitted.
ARCH = {marks = 0, scales = 0, contexts = 0}
function ARCH.mark(kind, id, line) ARCH.marks = ARCH.marks + 1 end
function ARCH.at(cote, scan, url) ARCH.contexts = ARCH.contexts + 1 end
function ARCH.resize(w,h,tw,th,line)
  local ratio = 1
  if tw > 0 and w > 0 then ratio = math.min(ratio, tw/w) end
  if th > 0 and h > 0 then ratio = math.min(ratio, th/h) end
  ARCH.scale('resizebox',ratio,ratio,line)
end
function ARCH.scale(kind,x,y,line)
  ARCH.scales = ARCH.scales + 1
  if x < .7 or y < .7 then tex.error('Camp reader: source object scaled below 0.7 at line '..tostring(line)) end
end
function ARCH.summary() texio.write_nl('Camp source layer: '..ARCH.marks..' marks; '..ARCH.contexts..' contexts; '..ARCH.scales..' reviewed scale operations.') end
