# How the run worked: Q156x1_02_156-1_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_02_156-1_011

Page: cote 156-1, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 19:42:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:35:07 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=7
2026-12-03 19:36:00 UTC  CROP  P02 P02_c01.jpg scan_box=1017,225,1647,364 size=700x154
2026-12-03 19:36:00 UTC  CROP  P03 P03_c01.jpg scan_box=425,437,691,535 size=700x258
2026-12-03 19:36:00 UTC  CROP  P05 P05_c01.jpg scan_box=231,545,377,643 size=700x470
2026-12-03 19:36:00 UTC  CROP  P06 P06_c01.jpg scan_box=158,633,448,742 size=700x263
2026-12-03 19:36:00 UTC  CROP  P07 P07_c01.jpg scan_box=169,728,801,928 size=700x222
2026-12-03 19:36:00 UTC  CROP  P07 P07_c02.jpg scan_box=966,733,1670,974 size=700x240
2026-12-03 19:36:00 UTC  CROP  P07 P07_c03.jpg scan_box=259,1451,901,1756 size=700x333
2026-12-03 19:36:01 UTC  CROP  P07 P07_c04.jpg scan_box=246,1983,905,2348 size=700x388
2026-12-03 19:36:01 UTC  CROP  P08 P08_c01.jpg scan_box=39,829,260,1121 size=530x700
2026-12-03 19:36:01 UTC  CROP  P09 P09_c01.jpg scan_box=913,2001,1654,2246 size=700x231 on=G01
2026-12-03 19:36:45 UTC  READINGS  places=7 letters=14 seen_sha256=1895cb50e3c8138adfe6ffc30811dde9a0949b3f1573bb0a440cc22ec708a612
2026-12-03 19:39:26 UTC  CROP  X01 X01_c01.jpg scan_box=1013,267,1641,402 size=700x150 on=G01
2026-12-03 19:39:26 UTC  CROP  X02 X02_c01.jpg scan_box=1148,70,1643,197 size=700x180 on=G01
2026-12-03 19:41:00 UTC  APPLY-STOPPED  rows P07 and P08 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:42:09 UTC  APPLY  places=7 changed=8 page_sha256=386715f44861de90770a534753228e7eb84f53274a1937415f336ee4efc1a97a answers_sha256=34bc2517f6ac25a9fabab287474347aa80b4e5628a20e3d6b152eb09f3c8b8b3 unknown_commands=0
2026-12-03 19:42:09 UTC  DONE  all conditions hold
2026-12-03 19:42:40 UTC  DONE  all conditions hold
```
