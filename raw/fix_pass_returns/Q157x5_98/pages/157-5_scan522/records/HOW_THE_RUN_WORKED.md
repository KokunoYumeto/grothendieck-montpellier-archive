# How the run worked: Q157x5_98_157-5_522

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_98_157-5_522

Page: cote 157-5, scan 522. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:29 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=21
2026-12-03 15:36:23 UTC  CROP  P01 P01_c01.jpg scan_box=481,78,573,148 size=700x533
2026-12-03 15:36:24 UTC  CROP  P04 P04_c01.jpg scan_box=413,277,509,339 size=700x452
2026-12-03 15:36:24 UTC  CROP  P05 P05_c01.jpg scan_box=697,244,907,340 size=700x320
2026-12-03 15:36:24 UTC  CROP  P06 P06_c01.jpg scan_box=249,562,579,692 size=700x276
2026-12-03 15:36:24 UTC  CROP  P07 P07_c01.jpg scan_box=1417,711,1627,804 size=700x310
2026-12-03 15:36:25 UTC  CROP  P08 P08_c01.jpg scan_box=426,875,610,978 size=700x392
2026-12-03 15:36:25 UTC  CROP  P12 P12_c01.jpg scan_box=565,1179,675,1249 size=700x445
2026-12-03 15:36:25 UTC  CROP  P13 P13_c01.jpg scan_box=1490,1309,1603,1371 size=700x384
2026-12-03 15:36:25 UTC  CROP  P14 P14_c01.jpg scan_box=1330,1391,1443,1497 size=700x657
2026-12-03 15:36:26 UTC  CROP  P15 P15_c01.jpg scan_box=659,1524,1049,1603 size=700x142
2026-12-03 15:36:26 UTC  CROP  P16 P16_c01.jpg scan_box=1096,1487,1328,1567 size=700x241
2026-12-03 15:36:26 UTC  CROP  P18 P18_c01.jpg scan_box=1128,1638,1214,1721 size=700x676
2026-12-03 15:36:26 UTC  CROP  P19 P19_c01.jpg scan_box=1137,1735,1323,1812 size=700x290
2026-12-03 15:36:27 UTC  CROP  P20 P20_c01.jpg scan_box=1160,1914,1270,1990 size=700x484
2026-12-03 15:37:35 UTC  CROP  X01 X01_c01.jpg scan_box=1018,1423,1101,1485 size=700x523 on=G03
2026-12-03 15:37:35 UTC  CROP  X02 X02_c01.jpg scan_box=466,1795,562,1861 size=700x481 on=G04
2026-12-03 15:37:54 UTC  READINGS  places=14 letters=14 seen_sha256=a0310206acba3fd43ca5738e25a9431969d1eb5d01b129b3110f65bfc23a0efa
2026-12-03 15:39:13 UTC  CROP  X03 X03_c01.jpg scan_box=280,959,775,1054 size=700x134 on=G02
2026-12-03 15:40:09 UTC  APPLY  places=14 changed=12 page_sha256=2c65846d45dd85f885b0f78a82d97454ade638509f217c1415c148c3e400d034 answers_sha256=c5cd36bf6f34e86589e06bc80ff63e9c476fe5b82f594047d3c58bddde36c45d unknown_commands=0
2026-12-03 15:40:09 UTC  DONE  all conditions hold
2026-12-03 16:07:10 UTC  DONE  all conditions hold
```
