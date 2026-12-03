# How the run worked: Q157x4_35_157-4_177

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_35_157-4_177

Page: cote 157-4, scan 177. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:49 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=24
2026-12-03 15:35:51 UTC  CROP  P01 P01_c01.jpg scan_box=647,88,722,161 size=700x681
2026-12-03 15:35:51 UTC  CROP  P03 P03_c01.jpg scan_box=704,173,843,236 size=700x317
2026-12-03 15:35:51 UTC  CROP  P09 P09_c01.jpg scan_box=413,737,548,840 size=700x534
2026-12-03 15:35:52 UTC  CROP  P13 P13_c01.jpg scan_box=537,1139,756,1264 size=700x400
2026-12-03 15:35:52 UTC  CROP  P17 P17_c01.jpg scan_box=621,1390,1149,1521 size=700x174 on=G03
2026-12-03 15:35:52 UTC  CROP  P18 P18_c01.jpg scan_box=1126,1418,1224,1508 size=700x643 on=G03
2026-12-03 15:35:52 UTC  CROP  P21 P21_c01.jpg scan_box=254,1816,634,1902 size=700x158 on=M01
2026-12-03 15:35:52 UTC  CROP  P22 P22_c01.jpg scan_box=857,1776,1032,1885 size=700x436
2026-12-03 15:35:53 UTC  CROP  P23 P23_c01.jpg scan_box=609,1980,712,2084 size=693x700
2026-12-03 15:35:53 UTC  CROP  X01 X01_c01.jpg scan_box=202,1289,272,1354 size=700x650 on=M01
2026-12-03 15:37:05 UTC  READINGS  places=9 letters=9 seen_sha256=d91c9a0b9e7900167c53acb1bb53e13002857a6b15e9ded9cdc8c4acda29630e
2026-12-03 15:38:28 UTC  CROP  X02 X02_c01.jpg scan_box=534,1672,623,1749 size=700x606 on=G03
2026-12-03 15:39:24 UTC  APPLY  places=9 changed=8 page_sha256=b7f7696d651601e94465c8a114c856436d5752c709f7002486c4fc32161332f0 answers_sha256=2a879e0760f39b28c590cb3f1e22c6eca89dfa22308c7f35bb64c630cba2ba32 unknown_commands=0
2026-12-03 15:39:24 UTC  DONE  all conditions hold
2026-12-03 15:51:01 UTC  DONE  all conditions hold
```
