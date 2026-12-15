set -e
D=/workspace/library-files/SERIES_BOOK_VI_build/space39
mkdir -p "$D"/{build,code}
B=$(pwd)
cp -r chapters his TOME*.{tex,bbl,aux,toc,out} "$D"/
cp *.tex *.sty "$D"/ 2>/dev/null || true
export MALLOC_ARENA_MAX=1 MALLOC_TRIM_THRESHOLD_=65536
source ../../../tex-runtime/runtime_env.sh
export TEXINPUTS=".:$B/../../../source_b/tools/:$B/:/tmp/SERIES_BOOK_VI/tex-extra//:"
cd "$D"
sed -i '/\\emph{\\LastSlideWords}/s/\\fi$/\\fi\\space/' chapters/after_localization.tex
for k in TOME TOME_WITH_HIS_TEXT
do
 lualatex -interaction=nonstopmode -halt-on-error "$k.tex" >"build/$k.space39.stdout" || { tail -20 "build/$k.space39.stdout";exit 1; }
 cmp "$B/$k.aux" "$k.aux"
 cmp "$B/$k.toc" "$k.toc"
 cmp "$B/$k.out" "$k.out"
 date -u
done
