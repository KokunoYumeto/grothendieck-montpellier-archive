#!/usr/bin/env python3
"""Write and verify the full Hilbert-scope candidate; never edit production."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import difflib
import json
import re
import os
import sys

def now():
    return datetime.now(timezone.utc).isoformat()

def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    assert path.read_bytes() == data

def unescaped_braces(text):
    depth=0
    for i,c in enumerate(text):
        if c not in "{}":
            continue
        j=i-1
        backslashes=0
        while j>=0 and text[j]=="\\":
            backslashes+=1
            j-=1
        if backslashes%2:
            continue
        depth += 1 if c=="{" else -1
        assert depth>=0, ("unbalanced closing brace",i)
    assert depth==0, ("unclosed braces",depth)

def main():
    payload=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]).resolve()
    source=root/payload["input_path"]
    source_bytes=source.read_bytes()
    assert sha256(source_bytes).hexdigest()==payload["input_sha256"],"production input changed"
    old=source_bytes.decode()
    new=payload["candidate_text"]
    old_labels=re.findall(r"\\label\{([^}]+)\}",old)
    new_labels=re.findall(r"\\label\{([^}]+)\}",new)
    assert len(set(new_labels))==len(new_labels)
    assert set(old_labels)<=set(new_labels)
    stack=[]
    for match in re.finditer(r"\\(begin|end)\{([^}]+)\}",new):
        action,env=match.groups()
        if action=="begin":
            stack.append(env)
        else:
            assert stack and stack[-1]==env,("environment mismatch",env,stack)
            stack.pop()
    assert not stack
    unescaped_braces(new)
    assert new.count(r"\[")==new.count(r"\]")
    assert new.count(r"\(")==new.count(r"\)")
    assert r"\chapter" not in new
    assert "postfreeze" not in new.lower()
    assert "worker" not in new.lower()
    assert "source-informed" not in new.lower()
    def segment(text,start,end):
        return text[text.index(start):text.index(end,text.index(start))]
    start=r"\begin{lemma}[A simply connected cover over \(k\)]"
    old_end=r"\begin{lemma}[The divisor pairing on the Hilbert square]"
    new_end=r"\begin{lemma}[The divisor pairing for a chosen very ample class]"
    assert segment(old,start,old_end)==segment(new,start,new_end)
    ending=r"\begin{corollary}[The second proof of the original-field criterion]"
    assert old[old.index(ending):]==new[new.index(ending):]
    prefix=r"\begin{lemma}[The degree-two Hilbert-square map and the boundary]"
    new_prefix=r"\begin{lemma}[The canonical Hilbert-square family, trace, and boundary]"
    assert old[:old.index(prefix)]==new[:new.index(new_prefix)]
    old_keys=set()
    new_keys=set()
    cite_pattern=r"\\cite[pt](?:\[[^\]]*\]){0,2}\{([^}]+)\}"
    for text,keys in ((old,old_keys),(new,new_keys)):
        for group in re.findall(cite_pattern,text):
            keys.update(key.strip() for key in group.split(","))
    assert new_keys-old_keys=={"BCE-FGA221","CH03-BlochFogarty1968"}
    assert old_keys<=new_keys

    candidate=root/payload["candidate_path"]
    stem=candidate.with_suffix("")
    started=now()
    new_bytes=new.encode()
    write_new(candidate,new_bytes)
    diff="".join(difflib.unified_diff(
        old.splitlines(keepends=True),new.splitlines(keepends=True),
        fromfile=payload["input_path"],
        tofile=payload["candidate_path"],
        n=3,
    ))
    diff_path=Path(str(stem)+".diff")
    map_path=Path(str(stem)+"_scope_map.json")
    citation_path=Path(str(stem)+"_citation_additions.json")
    data_files=[
        (diff_path,diff.encode()),
        (map_path,(json.dumps(payload["scope_map"],indent=2,ensure_ascii=False)+"\n").encode()),
        (citation_path,(json.dumps(payload["citation_additions"],indent=2,ensure_ascii=False)+"\n").encode()),
    ]
    for path,data in data_files:
        write_new(path,data)
    assert source.read_bytes()==source_bytes
    rows=[]
    for path in [candidate]+[p for p,d in data_files]:
        data=path.read_bytes()
        rows.append({"path":str(path),"bytes":len(data),"sha256":sha256(data).hexdigest()})
    candidate_lines=new.splitlines()
    label_lines={}
    for index,line in enumerate(candidate_lines,1):
        for label in re.findall(r"\\label\{([^}]+)\}",line):
            label_lines[label]=index
    receipt={
        "phase":"FULL_REPLACEMENT_CANDIDATE_ONLY; awaiting root diff review and integration",
        "write_started_utc":started,
        "readback_verified_utc":now(),
        "input_production_sha256":payload["input_sha256"],
        "production_input_unchanged_after_write":True,
        "candidate_sha256":sha256(new_bytes).hexdigest(),
        "candidate_bytes":len(new_bytes),
        "candidate_lines":len(candidate_lines),
        "old_labels_preserved":old_labels,
        "added_labels":[x for x in new_labels if x not in old_labels],
        "candidate_label_lines":label_lines,
        "all_environments_and_math_delimiters_balanced":True,
        "unescaped_braces_balanced":True,
        "unchanged_proof_block_verified":"Original-field cover, direct Hilbert-Chow descent, additive-torsor descent, and coherent-H1 cover proof are byte-identical.",
        "unchanged_prefix_and_closing_corollary_verified":True,
        "newly_cited_existing_keys":sorted(new_keys-old_keys),
        "no_old_citation_key_removed":True,
        "no_bibliography_or_wrapper_or_master_edit":True,
        "no_compilation":True,
        "exposure_and_primary_scope":payload["exposure"],
        "files":rows,
        "builder_program":{"path":str(Path(__file__).resolve()),"sha256":sha256(Path(__file__).read_bytes()).hexdigest()},
    }
    receipt_path=Path(str(stem)+"_readback_receipt.json")
    receipt_bytes=(json.dumps(receipt,indent=2,ensure_ascii=False)+"\n").encode()
    write_new(receipt_path,receipt_bytes)
    print(json.dumps({
        "candidate":rows[0],
        "candidate_lines":len(candidate_lines),
        "readback_verified_utc":receipt["readback_verified_utc"],
        "files":rows[1:],
        "receipt":{"path":str(receipt_path),"bytes":len(receipt_bytes),"sha256":sha256(receipt_bytes).hexdigest()},
        "added_labels":receipt["added_labels"],
        "newly_cited_existing_keys":receipt["newly_cited_existing_keys"],
        "production_unchanged":True,
    },ensure_ascii=False))

if __name__=="__main__":
    main()
