"""Refresh exact Chapter 4 library annotations without changing mathematical text."""
from pathlib import Path
from datetime import datetime, timezone
from collections import defaultdict
import csv
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
CHAPTER=ROOT/"chapters/04_basis_triangles.tex"
text=CHAPTER.read_text()
before=hashlib.sha256(text.encode()).hexdigest()
text=re.sub(r"^\\resultid\{.*\}\n","",text,flags=re.M)
math_hash=hashlib.sha256(text.encode()).hexdigest()
source=ROOT.parent/"work_analysis/basis_triangles/CHAPTER_LIBRARY_LINK_CANDIDATES.tsv"
with source.open(newline="") as stream:
    rows=list(csv.DictReader(stream,delimiter="\t"))
by=defaultdict(dict)
for row in rows:
    by[row["label"]][row["library_number"]]=row["url"]
for label,entries in by.items():
    marker=r"\label{"+label+"}"
    assert text.count(marker)==1,label
    end_of_line=text.index("\n",text.index(marker))+1
    content="; ".join(r"\href{"+url.replace("#",r"\#")+"}{results library "+number+"}"
                     for number,url in sorted(entries.items(),key=lambda item:tuple(map(int,item[0].split(".")))))
    text=text[:end_of_line]+r"\resultid{"+content+"}\n"+text[end_of_line:]
assert hashlib.sha256(re.sub(r"^\\resultid\{.*\}\n","",text,flags=re.M).encode()).hexdigest()==math_hash
CHAPTER.write_text(text)
receipt={"at":datetime.now(timezone.utc).isoformat(),
         "who":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root",
         "before_sha256":before,
         "chapter_sha256":hashlib.sha256(CHAPTER.read_bytes()).hexdigest(),
         "mathematical_text_sha256_excluding_resultid_lines":math_hash,
         "library_link_rows":len(rows),"linked_labels":len(by),
         "source_candidate_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
         "scope":"Editorial annotations only; removing resultid lines exactly recovers the input mathematical text.",
         "inventory_changes":0}
(ROOT/"records/BASIS_LINK_PREPARATION.json").write_text(json.dumps(receipt,indent=2)+"\n")
print(json.dumps(receipt,indent=2))
