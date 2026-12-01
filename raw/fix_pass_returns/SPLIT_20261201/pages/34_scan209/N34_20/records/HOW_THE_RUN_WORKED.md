# How the run worked: N34_20_34_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_20_34_209

Page: cote 34, scan 209. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:01:25 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=11
2026-12-01 18:02:41 UTC  CROP  P02 P02_c01.jpg scan_box=231,63,418,184 size=700x453
2026-12-01 18:02:41 UTC  CROP  P05 P05_c01.jpg scan_box=1367,242,1480,316 size=700x458
2026-12-01 18:02:41 UTC  CROP  P08 P08_c01.jpg scan_box=873,410,1279,495 size=700x147
2026-12-01 18:02:42 UTC  CROP  P09 P09_c01.jpg scan_box=169,650,560,774 size=700x222
2026-12-01 18:02:42 UTC  CROP  P09 P09_c02.jpg scan_box=586,643,994,755 size=700x192
2026-12-01 18:02:42 UTC  CROP  P09 P09_c03.jpg scan_box=1013,632,1346,729 size=700x204
2026-12-01 18:02:43 UTC  CROP  P11 P11_c01.jpg scan_box=259,890,433,980 size=700x362
2026-12-01 18:02:43 UTC  CROP  P12 P12_c01.jpg scan_box=563,861,758,957 size=700x345
2026-12-01 18:02:43 UTC  CROP  P13 P13_c01.jpg scan_box=355,988,731,1065 size=700x143
2026-12-01 18:02:43 UTC  CROP  P15 P15_c01.jpg scan_box=1226,1150,1306,1249 size=566x700
2026-12-01 18:04:07 UTC  READINGS  places=8 letters=13 seen_sha256=443a0422d121bd3e6e8f058e6f0003e17ef8c59e8ee4fd3746d55982d95f0cfa
2026-12-01 18:05:05 UTC  CROP  P13 P13_c02.jpg scan_box=580,987,1097,1057 size=700x95 on=G03
2026-12-01 18:06:52 UTC  APPLY  places=8 changed=6 page_sha256=c67c753f19062934d93017156b9e219b4ac1557fff42c5a78702f741afaba447 answers_sha256=2bca17ef7b6abaffd38242ad0b7334baefad307c6c1b264cf6119a2a40910dd7 unknown_commands=0
2026-12-01 18:06:52 UTC  DONE  all conditions hold
2026-12-01 18:08:59 UTC  DONE  all conditions hold
```
