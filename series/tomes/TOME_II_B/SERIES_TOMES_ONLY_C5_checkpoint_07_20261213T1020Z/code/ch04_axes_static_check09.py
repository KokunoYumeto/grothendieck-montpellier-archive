#!/usr/bin/env python3
"""Static S7 candidate check; no TeX build or mathematical verification."""
from pathlib import Path
import json,re,sys

def environments(text):
    stack=[]
    issues=[]
    for match in re.finditer(r"\\(begin|end)\{([^}]+)\}", text):
        if match[1]=="begin":
            stack.append(match[2])
        else:
            top=stack.pop() if stack else None
            if top!=match[2]:
                issues.append({"offset":match.start(),"expected":top,"actual":match[2]})
    if stack:
        issues.append({"unclosed":stack})
    return issues

def run(root):
    controls={
        "balanced":not environments(r"\begin{proof}x\end{proof}"),
        "adverse_mismatch_detected":bool(environments(r"\begin{proof}x\end{lemma}")),
        "adverse_unclosed_detected":bool(environments(r"\begin{proof}x")),
    }
    assert all(controls.values())
    names=["04_axes_geometry.tex","04_axes_monodromy.tex","04_axes_transfer.tex"]
    labels={}
    refs=set()
    cites=set()
    docs=[]
    for name in names:
        text=(root/"chapters"/name).read_text(encoding="utf-8")
        issues=environments(text)
        docs.append({"file":name,"characters":len(text),"environment_issues":issues})
        for label in re.findall(r"\\label\{([^}]+)\}",text):
            labels.setdefault(label,[]).append(name)
        refs.update(re.findall(r"\\(?:ref|eqref|autoref)\{([^}]+)\}",text))
        for keys in re.findall(r"\\cite[a-zA-Z]*\s*(?:\[[^\]]*\]\s*)*\{([^}]+)\}",text):
            cites.update(key.strip() for key in keys.split(","))
    result={
        "documents":docs,
        "duplicate_labels":{key:value for key,value in labels.items() if len(value)>1},
        "external_references":sorted(refs-set(labels)),
        "citation_keys":sorted(cites),
        "controls":controls,
    }
    assert not result["duplicate_labels"]
    assert all(not doc["environment_issues"] for doc in docs)
    assert result["external_references"]==["eq:ch04-incidence-correspondence-degree"]
    return result

if __name__=="__main__":
    root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
    print(json.dumps(run(root),indent=2,ensure_ascii=False))
