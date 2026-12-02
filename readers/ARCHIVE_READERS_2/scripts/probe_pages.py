#!/usr/bin/env python3
"""Make a disposable layout probe from selected sources in a generated edition.

Probe products are excluded from checkpoint/final ZIPs; the script is retained
to reproduce a particular local typesetting diagnosis rapidly.
"""
import argparse,re
from build_readers import OUT, compile_one

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('edition');ap.add_argument('pages',nargs='+');ap.add_argument('--name',default='probe_local');ap.add_argument('--passes',type=int,default=2);a=ap.parse_args()
    source=(OUT/(a.edition+'.tex')).read_text();prefix=source.split('\\begin{document}',1)[0]
    blocks=[]
    for page in a.pages:
        m=re.search(r'^% BEGIN SOURCE '+re.escape(page)+r'\b.*?^% END SOURCE '+re.escape(page)+r'\b',source,re.M|re.S)
        if not m:raise ValueError('Source block missing: '+page)
        blocks.append(m[0])
    name=a.name if a.name.startswith('probe') else 'probe_'+a.name
    (OUT/(name+'.tex')).write_text(prefix+'\\begin{document}\n'+'\n'.join(blocks)+'\n\\end{document}\n')
    raise SystemExit(compile_one(name,a.passes))

if __name__=='__main__':main()
