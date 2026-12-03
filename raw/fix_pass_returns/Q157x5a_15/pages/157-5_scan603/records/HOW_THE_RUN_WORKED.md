# How the run worked: Q157x5a_15_157-5_603

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_15_157-5_603

Page: cote 157-5, scan 603. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:40 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 15:34:13 UTC  CROP  P02 P02_c01.jpg scan_box=238,252,520,346 size=700x233
2026-12-03 15:34:14 UTC  CROP  P03 P03_c01.jpg scan_box=579,240,941,324 size=700x162
2026-12-03 15:34:14 UTC  CROP  P05 P05_c01.jpg scan_box=1344,312,1559,410 size=700x319
2026-12-03 15:34:14 UTC  CROP  P05 P05_c02.jpg scan_box=234,511,395,605 size=700x409
2026-12-03 15:34:14 UTC  CROP  P06 P06_c01.jpg scan_box=599,483,808,570 size=700x291
2026-12-03 15:34:15 UTC  CROP  P07 P07_c01.jpg scan_box=564,641,977,762 size=700x205
2026-12-03 15:34:15 UTC  CROP  P07 P07_c02.jpg scan_box=594,753,815,861 size=700x342
2026-12-03 15:34:15 UTC  CROP  P09 P09_c01.jpg scan_box=234,1501,368,1593 size=700x481
2026-12-03 15:34:16 UTC  CROP  P10 P10_c01.jpg scan_box=968,1363,1172,1454 size=700x312
2026-12-03 15:34:16 UTC  CROP  P11 P11_c01.jpg scan_box=1014,1575,1171,1677 size=700x455
2026-12-03 15:34:16 UTC  CROP  P12 P12_c01.jpg scan_box=666,1731,1302,1904 size=700x190
2026-12-03 15:34:17 UTC  CROP  P13 P13_c01.jpg scan_box=1348,1949,1532,2058 size=700x415
2026-12-03 15:34:17 UTC  CROP  P17 P17_c01.jpg scan_box=266,2284,598,2347 size=700x133
2026-12-03 15:34:17 UTC  CROP  P08 P08_c01.jpg scan_box=791,858,982,937 size=700x290
2026-12-03 15:36:38 UTC  READINGS  places=11 letters=11 seen_sha256=23b59df954392df84107da530402c230f4067d6827fedd11d8c64812209d403f
2026-12-03 15:39:12 UTC  CROP  X01 X01_c01.jpg scan_box=1118,907,1229,997 size=700x568 on=G03
2026-12-03 15:39:13 UTC  CROP  X02 X02_c01.jpg scan_box=452,1083,534,1184 size=568x700 on=G03
2026-12-03 15:39:13 UTC  CROP  X03 X03_c01.jpg scan_box=1492,1166,1593,1242 size=700x527 on=G04
2026-12-03 15:39:13 UTC  CROP  X04 X04_c01.jpg scan_box=1484,1253,1604,1344 size=700x531 on=G04
2026-12-03 15:39:14 UTC  CROP  X05 X05_c01.jpg scan_box=750,2067,834,2125 size=700x483 on=G04
2026-12-03 15:39:14 UTC  CROP  X06 X06_c01.jpg scan_box=978,1662,1103,1771 size=700x610 on=G04
2026-12-03 15:40:15 UTC  APPLY  places=11 changed=14 page_sha256=33c62a74765117dde138822aa33f17a879cdc674644b3febd1b03bb0c48407ef answers_sha256=7437880d3e63c3b6dd09872d2907d2e48308e276d18604c987d1f1a70a82d766 unknown_commands=0
2026-12-03 15:40:15 UTC  DONE  all conditions hold
2026-12-03 15:58:47 UTC  DONE  all conditions hold
```
