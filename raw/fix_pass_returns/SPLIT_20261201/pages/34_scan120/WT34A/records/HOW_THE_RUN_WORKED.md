# How the run worked: WT34A_34_120

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_120

Page: cote 34, scan 120. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:31:04 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=7
2026-12-01 14:31:39 UTC  CROP  P03 P03_c01.jpg scan_box=1430,259,1510,322 size=700x551
2026-12-01 14:31:40 UTC  CROP  P08 P08_c01.jpg scan_box=279,796,511,912 size=700x350
2026-12-01 14:31:40 UTC  CROP  P09 P09_c01.jpg scan_box=1535,1098,1623,1151 size=700x422
2026-12-01 14:31:40 UTC  CROP  P09 P09_c02.jpg scan_box=292,1231,725,1307 size=700x123
2026-12-01 14:31:40 UTC  CROP  P09 P09_c03.jpg scan_box=729,1197,1162,1266 size=700x112
2026-12-01 14:31:41 UTC  CROP  P09 P09_c04.jpg scan_box=1244,1182,1637,1253 size=700x126
2026-12-01 14:31:41 UTC  CROP  P10 P10_c01.jpg scan_box=279,1332,573,1442 size=700x262
2026-12-01 14:31:41 UTC  CROP  P13 P13_c01.jpg scan_box=859,1475,1048,1557 size=700x304
2026-12-01 14:31:42 UTC  CROP  P13 P13_c02.jpg scan_box=1035,1475,1145,1558 size=700x528
2026-12-01 14:31:42 UTC  CROP  P18 P18_c01.jpg scan_box=291,1696,917,1789 size=700x104
2026-12-01 14:31:43 UTC  CROP  P18 P18_c02.jpg scan_box=898,1694,1334,1776 size=700x132
2026-12-01 14:31:43 UTC  CROP  P18 P18_c03.jpg scan_box=317,1789,576,1874 size=700x230
2026-12-01 14:31:44 UTC  CROP  P19 P19_c01.jpg scan_box=1033,1936,1173,1998 size=700x310
2026-12-01 14:31:45 UTC  CROP  P19 P19_c02.jpg scan_box=1170,1942,1255,2006 size=700x527
2026-12-01 14:32:42 UTC  CROP  P20 P20_c01.jpg scan_box=141,760,401,1436 size=269x700 on=page.jpg
2026-12-01 14:32:42 UTC  CROP  P20 P20_c02.jpg scan_box=156,1321,523,1554 size=700x444 on=page.jpg
2026-12-01 14:32:42 UTC  CROP  P20 P20_c03.jpg scan_box=1507,11,1687,191 size=700x700 on=page.jpg
2026-12-01 14:32:42 UTC  CROP  P09 P09_c05.jpg scan_box=639,1219,724,1279 size=700x494 on=G03
2026-12-01 14:32:43 UTC  CROP  P13 P13_c03.jpg scan_box=1149,1602,1288,1674 size=700x363 on=G04
2026-12-01 14:32:56 UTC  READINGS  places=8 letters=12 seen_sha256=bcce37a539ad18f8d3c69e4f4aaa31aa8d73317e57078b6cef51ca5a64e22156
2026-12-01 14:33:20 UTC  CROP  P18 P18_c04.jpg scan_box=678,1713,906,1788 size=700x230 on=G04
2026-12-01 14:33:20 UTC  CROP  P18 P18_c05.jpg scan_box=1380,1666,1598,1735 size=700x222 on=G04
2026-12-01 14:33:20 UTC  CROP  P18 P18_c06.jpg scan_box=1060,1703,1321,1765 size=700x166 on=G04
2026-12-01 14:33:20 UTC  CROP  P09 P09_c06.jpg scan_box=556,1219,639,1279 size=700x506 on=G03
2026-12-01 14:33:50 UTC  APPLY  places=8 changed=2 page_sha256=ee5f46cc1e179ce4bf0b84470bf07ab635a6e6d9c283c3a8024127e60fbb3b55 answers_sha256=37d6ffd02a9f0ddb5cbf37470dbf1bce6fbebb9c684d2085354029ed3d87c256 unknown_commands=0
2026-12-01 14:33:50 UTC  DONE  all conditions hold
2026-12-01 14:36:29 UTC  DONE  all conditions hold
2026-12-01 14:38:43 UTC  DONE  all conditions hold
```
