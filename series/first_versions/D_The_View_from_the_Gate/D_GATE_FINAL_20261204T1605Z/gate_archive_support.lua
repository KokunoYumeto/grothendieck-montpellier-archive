-- Authored support for the selected Gate companion passages.
-- The source packet does not contain its edition-wide link-overlay module.
-- Visible transcription marks are provided by archive.sty, without overlays.
ARCH = {measure=false,maxw=0}
function ARCH.mark(...) end
function ARCH.at(...) end
function ARCH.summary() texio.write_nl("Gate companion: selected source passages rendered; no scan-overlay module used.") end
function ARCH.resize(w,h,tw,th,line)
 local scale=1
 if tw>0 and w>0 then scale=tw/w elseif th>0 and h>0 then scale=th/h end
 texio.write_nl("Gate source resize at line "..line..", factor "..scale)
 if scale<0.7 then tex.error("Source scaling below 0.7 requires editorial repair") end
end
function ARCH.scale(kind,x,y,line)
 texio.write_nl("Gate source scaling at line "..line..", factors "..x..", "..y)
 if math.min(x,y)<0.7 then tex.error("Source scaling below 0.7 requires editorial repair") end
end
