"""Append exact opened-source entries, retaining old bibliography bytes."""
from pathlib import Path
import re,json,hashlib
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[1]
p=R/'TOME_references.bib';old=p.read_text();seen=set(re.findall(r'(?m)^@\w+\{([^,]+),',old))
added=[];parts=[]
for rel in ['records/CH03_REFERENCES_PROPOSED.bib','records/research/CH03_GEOMETRIC_BIVARIANT_BIB_FRAGMENT.bib','records/CH03_ROOT_ADDITIONAL_REFERENCES.bib']:
 s=(R/rel).read_text();starts=list(re.finditer(r'(?m)^@\w+\{([^,]+),',s))
 for i,m in enumerate(starts):
  key=m.group(1)
  if key in seen or key in {'BCE-Mukai1981','BCE-OSullivan2011Cycles'}:continue
  text=s[m.start():starts[i+1].start() if i+1<len(starts) else len(s)]
  text='\n'.join(x for x in text.splitlines() if not x.startswith('%')).strip()
  assert re.search(r'(Verified|Unverified)',text),key
  parts.append(text);added.append({'key':key,'source':rel});seen.add(key)
new=old.rstrip()+'\n\n'+'\n\n'.join(parts)+'\n'
p.write_text(new)
rec={'at_utc':datetime.now(timezone.utc).isoformat(),'added':added,'old_sha256':hashlib.sha256(old.encode()).hexdigest(),'new_sha256':hashlib.sha256(new.encode()).hexdigest(),'duplicate_aliases_not_added':{'BCE-Mukai1981':'CH03-Mukai1981','BCE-OSullivan2011Cycles':'CH03-OSullivan2011'},'scope':'Exact citation metadata only; no inventory status promotion.'}
(R/'records/CH03_BIBLIOGRAPHY_INTEGRATION.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(rec,indent=2))
