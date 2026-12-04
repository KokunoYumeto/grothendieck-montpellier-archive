# Local typesetting probe

The system LuaHBTeX binary is present. Its default system format and filename databases were absent. A scratch-local workaround successfully generated the format. In an otherwise empty private directory (the tested path was /tmp/cotetex), set TEXMF to {/tmp/cotetex,/usr/share/texlive/texmf-dist,/usr/share/texmf}, TEXFORMATS to /tmp/cotetex: and TEXMFCACHE to /tmp/cotetex/cache. Create the cache directory. Make local symlinks language.dat, language.def and language.dat.lua to language.us, language.us.def and language.us.lua respectively under /usr/share/texlive/texmf-dist/tex/generic/config. Run luahbtex --ini --progname=lualatex --jobname=lualatex -interaction=nonstopmode lualatex.ini there.

This repaired format loading. The subsequent archive-style test still failed because ulem.sty and the required Lua underlining packages were absent from the system tree, and the system Lua font loader was incomplete. The test is not a successful build of either publication version.

In the subsequent production runs the portable archive style resolved the missing underline dependency. An explicitly mapped Latin Modern text and mathematical font set, AMS Euler and Ralph Smith fonts, and explicit Unicode character mappings permitted both editions to run under LuaHBTeX. POST.log and POST_WITH_HIS_TEXT.log are the publication build logs.
