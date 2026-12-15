set -eu
mkdir -p reading/XIV; cd reading/XIV
get_one(){ if [ ! -f "$1.pdf" ];then curl -LfsS --retry 2 "$2" -o "$1.pdf";fi
pdftotext -layout "$1.pdf" "$1.txt"
}
get_one CF https://arxiv.org/pdf/2008.03643 &
get_one hovey https://arxiv.org/pdf/math/9909024v1 &
get_one krause https://www.math.uni-bielefeld.de/~hkrause/flatcover.pdf &
get_one GPS https://arxiv.org/pdf/1306.2072v2 &
get_one Tull https://arxiv.org/pdf/1801.09532v2 &
wait
for file in *.txt;do echo "$file";head -3 "$file";done
