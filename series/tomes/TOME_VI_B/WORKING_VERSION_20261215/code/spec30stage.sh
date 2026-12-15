set -e
cd /tmp/SERIES_BOOK_VI/stage_spectral30
source /tmp/SERIES_BOOK_VI/tex-runtime/runtime_env.sh
export TEXINPUTS=.:/tmp/SERIES_BOOK_VI/source_b/tools:
python code/build_statement_status.py
python code/sync_literature_metadata.py
{ sed -n '1,/\\begin{document}/p' TOME.tex; echo '\setcounter{chapter}{7}\input{chapters/coefficient_tests}\bibliographystyle{plainnat}\bibliography{TOME_references}\end{document}'; } > check.tex
lualatex -interaction=nonstopmode -halt-on-error check.tex >check1.log
bibtex check > checkbib.log
lualatex -interaction=nonstopmode -halt-on-error check.tex >check2.log
lualatex -interaction=nonstopmode -halt-on-error check.tex >check3.log
grep -Ei 'warning|full|output written|error' check3.log >typeset.txt
cat typeset.txt
