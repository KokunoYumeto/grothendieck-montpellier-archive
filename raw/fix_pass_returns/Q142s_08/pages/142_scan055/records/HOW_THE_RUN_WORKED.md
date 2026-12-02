# How the run worked: Q142s_08_142_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_08_142_055

Page: cote 142, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:35:10 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-02 15:41:22 UTC  CROP  P01 P01_c01.jpg scan_box=1335,59,1660,154 size=700x205
2026-12-02 15:41:22 UTC  CROP  P02 P02_c01.jpg scan_box=453,182,896,410 size=700x360
2026-12-02 15:41:22 UTC  CROP  P02 P02_c02.jpg scan_box=957,171,1143,372 size=648x700
2026-12-02 15:41:22 UTC  CROP  P04 P04_c01.jpg scan_box=433,505,850,678 size=700x290
2026-12-02 15:41:23 UTC  CROP  P05 P05_c01.jpg scan_box=870,590,1343,766 size=700x260 on=G02
2026-12-02 15:41:23 UTC  CROP  P05 P05_c02.jpg scan_box=1295,560,1553,701 size=700x383 on=G02
2026-12-02 15:41:23 UTC  CROP  P06 P06_c01.jpg scan_box=1133,782,1654,961 size=700x240
2026-12-02 15:41:23 UTC  CROP  P07 P07_c01.jpg scan_box=686,1177,1266,1297 size=700x145
2026-12-02 15:41:23 UTC  CROP  P09 P09_c01.jpg scan_box=304,1450,426,1518 size=700x390
2026-12-02 15:41:23 UTC  CROP  P11 P11_c01.jpg scan_box=591,1529,899,1624 size=700x216
2026-12-02 15:41:24 UTC  CROP  P12 P12_c01.jpg scan_box=427,1663,574,1745 size=700x390
2026-12-02 15:41:24 UTC  CROP  P13 P13_c01.jpg scan_box=414,1695,880,1839 size=700x216
2026-12-02 15:41:24 UTC  CROP  P13 P13_c02.jpg scan_box=607,1824,1083,1966 size=700x209
2026-12-02 15:41:24 UTC  CROP  P14 P14_c01.jpg scan_box=702,2087,1120,2348 size=700x437
2026-12-02 15:41:24 UTC  CROP  P15 P15_c01.jpg scan_box=1261,150,1651,337 size=700x336 on=G01
2026-12-02 15:41:24 UTC  CROP  P16 P16_c01.jpg scan_box=1285,352,1661,514 size=700x302 on=G01
2026-12-02 15:41:24 UTC  CROP  P18 P18_c01.jpg scan_box=20,1803,306,2015 size=700x519 on=G04
2026-12-02 15:42:11 UTC  CROP  P02 P02_c03.jpg scan_box=464,189,653,291 size=700x378
2026-12-02 15:42:11 UTC  CROP  P05 P05_c03.jpg scan_box=1054,682,1374,754 size=700x158 on=G02
2026-12-02 15:42:11 UTC  CROP  P06 P06_c02.jpg scan_box=1430,875,1662,943 size=700x205
2026-12-02 15:44:07 UTC  READINGS  places=14 letters=16 seen_sha256=0c5513529569d45355d74fd698639070c4f264fdba602b5fc1c2b7f9667d2057
2026-12-02 15:46:02 UTC  APPLY  places=14 changed=6 page_sha256=38a587c3b437e5ae9d126418fdc5edf5050d58c8778eeb9be9ecd3305797071e answers_sha256=97b3cb2cef6a48080c4623f3e56fe2a8ed5d5925cd3803e5d975cc6803bb4e7f unknown_commands=0
2026-12-02 15:46:02 UTC  DONE  all conditions hold
```
