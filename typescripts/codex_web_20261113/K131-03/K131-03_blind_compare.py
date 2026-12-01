from pathlib import Path
from difflib import SequenceMatcher
import csv, re, unicodedata

BASE=Path(__file__).resolve().parent
ID="K131-03"

def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def groups(text, name):
    for match in re.finditer(r"\\"+name+r"\s*\{",text):
        start=match.end()
        level=1
        for i in range(start,len(text)):
            if text[i]=="{" and text[i-1]!="\\": level+=1
            if text[i]=="}" and text[i-1]!="\\":
                level-=1
                if not level:
                    yield text[start:i]
                    break

def simplify(text):
    # Compare the first alternative, preserving letter, sign and case.
    for value in list(groups(text, "unsure")):
        text=text.replace("\\unsure{"+value+"}",value.split("|")[0])
    text=re.sub(r"\\mathbb\s*(?:\{\s*N\s*\}|N\b)", "ℕ", text)
    text=re.sub(r"\\(?:bigl|bigr|Bigl|Bigr|left|right)(?![A-Za-z])","",text)
    text=re.sub(r"\\(?:deleted|inserted|margin|handwritten|uline|uuline|mathrm|text|operatorname|mathord|mathop|mathrel|mathbin|textnormal|mathit|textrm|ensuremath)\s*\{","{",text)
    for a,b in [(r"\longrightarrow",r"\to"),(r"\rightarrow",r"\to"),(r"\ast","*"),(r"\coprod",r"\amalg")]:
        text=text.replace(a,b)
    text=text.replace("\\,","").replace("\\;","").replace("\\!","").replace(r"\ "," ").replace("\\displaystyle","").replace(r"\limits","")
    text=re.sub(r"(?<!\\)&","",text)
    return re.sub(r"[\s{}~$]","",unicodedata.normalize("NFC",text))

def areas(text, place):
    scope=re.search(r"\[(deleted|inserted|margin|handwritten|pencil|ms)\]",place)
    if not scope: return [text]
    key=scope[1]
    if key=="pencil": return re.findall(r"% archive sheet number:\s*(\d+)",text)
    return list(groups(text,"mspage" if key=="ms" else key))

def locate(text,place,reading):
    target=simplify(reading)
    return any(target and target in simplify(region) for region in areas(text,place))

def nearest(text,place,reading):
    target=simplify(reading)
    candidates=[simplify(a) for a in areas(text,place)] or [simplify(text)]
    best=""
    longest=0
    for value in candidates:
        match=SequenceMatcher(None,target,value,autojunk=False).find_longest_match(0,len(target),0,len(value))
        if match.size>longest:
            longest=match.size
            start=max(0,match.b-match.a)
            best=value[max(0,start-10):start+len(target)+10]
    return best

def read_scan(n):
    return (BASE/"pages"/f"{ID}_131_scan{n:03d}.tex").read_text(encoding="utf-8")

def run():
    rows=table(BASE/(ID+"_blind.tsv"))
    base={(r["scan"],r["place"]):r for r in table(BASE/(ID+"_blind_first_pass.tsv"))}
    decisions={(r["scan"],r["place"]):r["ink and resolution"] for r in table(BASE/(ID+"_blind_resolutions.tsv"))}
    lines=["# Blind reading compared with the page files","","The blind record gives short readings, separated by ‖ when a place has several parts. The comparison uses the first candidate of each doubt mark and ignores spacing and typographic wrappers. A named state in square brackets limits the search to that layer. Wording, arrow direction and the extent of crossings and insertions were also compared visually. The first-pass table records the result before corrections. Changes during the witness check may affect the current-file column.","","| Scan | Place | Blind reading | First pass | Current file | Ink and resolution |","|---|---|---|---|---|---|"]
    total=0
    def esc(s): return s.replace("|","&#124;").replace("\n"," ")
    for row in rows:
        n=int(row["scan"]); key=(str(n),row["place"]); value=row["what the crop shows"]; anchors=value.split(" ‖ ")
        matched=all(locate(read_scan(n),row["place"],a) for a in anchors)
        initial=base[key]
        if matched and initial["agreement"]=="yes" and key not in decisions: continue
        total+=1
        why=decisions.get(key,"The match varies with the final reading or markup. See the scan audit and witness entry.")
        lines.append("| "+" | ".join(map(esc,[str(n),key[1],value,initial["page evidence"],"matches" if matched else "different",why]))+" |")
    lines.extend(["",f"{len(rows)} blind locations compared. {total} rows have a first-pass difference, a manually recorded issue, or a final-file difference.","","## Additional readings from the page audit","","Scan 31, definition of S′. The first-pass colon was changed to an equals sign after the two short horizontal strokes were inspected."])
    for key,why in decisions.items():
        if key not in base: lines.append(f"\nScan {key[0]}, {key[1]}. {why}")
    lines.append("")
    (BASE/(ID+"_blind_compare.md")).write_text("\n".join(lines),encoding="utf-8")
if __name__=="__main__": run()
