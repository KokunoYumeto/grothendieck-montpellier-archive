# How the run worked: Q157x1_09_157-1_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_09_157-1_042

Page: cote 157-1, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 20:16:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:40 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=16
2026-12-03 20:14:12 UTC  CROP  P03 P03_c01.jpg scan_box=425,264,723,354 size=700x211
2026-12-03 20:14:12 UTC  CROP  P03 P03_c02.jpg scan_box=595,344,706,458 size=682x700
2026-12-03 20:14:13 UTC  CROP  P03 P03_c03.jpg scan_box=897,233,1327,349 size=700x189
2026-12-03 20:14:13 UTC  CROP  P03 P03_c04.jpg scan_box=876,341,961,447 size=561x700
2026-12-03 20:14:14 UTC  CROP  P08 P08_c01.jpg scan_box=1422,1359,1586,1457 size=700x418
2026-12-03 20:14:14 UTC  CROP  P11 P11_c01.jpg scan_box=808,1748,966,1829 size=700x359
2026-12-03 20:14:15 UTC  CROP  P13 P13_c01.jpg scan_box=1466,1733,1597,1796 size=700x337
2026-12-03 20:14:15 UTC  CROP  P17 P17_c01.jpg scan_box=128,407,393,584 size=700x468 on=G01
2026-12-03 20:15:01 UTC  READINGS  places=5 letters=5 seen_sha256=2006f71b1b0ff43aa07bbbad47e0910650f1df61fb5a2ee42f5d112c28963d30
2026-12-03 20:16:25 UTC  APPLY  places=5 changed=3 page_sha256=c3ae255d267a878cf599a4cb50cff21115a8b80f51e660d91e0bfa93c439a0a2 answers_sha256=34127d8ebaeee9b0708e578f49001be968c34ce69ec1b177c56aaf1fd30fd552 unknown_commands=0
2026-12-03 20:16:25 UTC  DONE  all conditions hold
```
