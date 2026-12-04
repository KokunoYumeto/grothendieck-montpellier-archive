-- Book IV metadata auditor. No source text is read, rewritten, or exported.
-- The supplied style expects this interface, but its original Lua file was
-- absent from the source bundle. Passage headings supply the visible source links.
ARCH = {measure=false, maxw=0, events={}, context={}}
function ARCH.at(cote,scan,url)
  ARCH.context={cote=cote,scan=scan,url=url}
end
function ARCH.mark(kind,source,line)
  table.insert(ARCH.events,{kind=kind,source=source,line=line,cote=ARCH.context.cote or '',scan=ARCH.context.scan or ''})
end
function ARCH.resize(w,h,tw,th,line)
  local scale=1
  if tw>0 and w>0 then scale=tw/w elseif th>0 and h>0 then scale=th/h end
  ARCH.scale('resizebox',scale,scale,line)
end
function ARCH.scale(kind,x,y,line)
  if math.min(x,y)<0.7 then
    tex.error('Book IV source object below 70 percent scale',{'Review the source object at line '..line})
  end
end
function ARCH.summary()
  texio.write_nl('log','BOOK-IV-ARCHIVE-MARKS '..#ARCH.events)
end
