#!/usr/bin/env python3
"""Record the last image-reviewed local display repairs; page files stay untouched.
Already applied to typesetting_patches.json. Do not replay without removing them.
"""
import json,sys
from pathlib import Path
from build_readers import OUT,patched,group_end
p=OUT/'scripts/typesetting_patches.json'; patch=json.loads(p.read_text())
if any(x.get('review_batch')=='final_visual' for x in patch):raise SystemExit('Already applied.')
def add(page,old,new,reason,lang='both'):
 patch.append(dict(page=page,language=lang,old=old,new=new,count=1,reason=reason,review_batch='final_visual'))
add('12_scan109',r'\par\noindent\begin{minipage}{\linewidth}',r'\par\graphicdeleted{\noindent\begin{minipage}{\linewidth}','Full-only abandoned paragraph and cancelling frame; every word in this minipage is explicitly deleted.')
add('12_scan109',r'\end{minipage}',r'\end{minipage}}','Close the full-only cancelled paragraph wrapper.')
for lang,root in [('FR',OUT.parent/'archive_work/french'),('EN',OUT/'english_new')]:
 t=patched((root/'12/12_scan109.tex').read_text(),'12_scan109',lang,patch)
 end=t.index(r'\textendash{}');start=t.rfind(r'\mbox{',0,end);z=group_end(t,start+5);old=t[start:z+1]
 assert r'\deleted{' in old and r'\inserted{' not in old
 add('12_scan109',old,r'\graphicdeleted{'+old+'}','Omit the raw oval together with its wholly deleted phrase in the reading form; retain both in full.',lang)
t=(OUT.parent/'archive_work/french/12/12_scan111.tex').read_text().splitlines(keepends=True)
old=''.join(t[52:56]).rstrip('\n')
add('12_scan111',old,r'\graphicdeleted{'+old+'}','Raw enclosure and crossing loops belong to the deleted marginal text; retain its surviving (*) reference separately.')
t=(OUT.parent/'archive_work/french/12/12_scan120.tex').read_text();start=t.index(r'\begin{tikzpicture}[baseline=(t.base)]\node[inner sep=0pt]');end=t.index(r'\end{tikzpicture}',start)+len(r'\end{tikzpicture}');old=t[start:end]
add('12_scan120',old,r'\graphicdeleted{'+old+'}','The first oval and crossing stroke surround only the deleted paragraph number; full-only. Other enclosures on surviving prose remain.')
add('142_scan026',r'\node at (458,236) {$Q_0$};',r'\node at (483,207) {$Q_0$};','Separate the Q_0 label from c_0^- in the upper circle diagram; preserve text, arrows and topology.')
add('142_scan026',r'\node at (481,256) {$c_0^-$};',r'\node at (493,267) {$c_0^-$};','Give c_0^- separate label space beside Q_0 and R_1^+; no diagram scale change.')
p.write_text(json.dumps(patch,ensure_ascii=False,indent=2)+'\n')
print('Added',sum(x.get('review_batch')=='final_visual' for x in patch),'source-local display patches.')
