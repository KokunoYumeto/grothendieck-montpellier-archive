# How the run worked: Q46_02_46_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_02_46_059

Page: cote 46, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 11:58:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:54:27 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=25
2026-12-03 11:55:20 UTC  CROP  P01 P01_c01.jpg scan_box=223,93,395,158 size=700x265
2026-12-03 11:55:21 UTC  CROP  P03 P03_c01.jpg scan_box=1302,107,1501,171 size=700x225
2026-12-03 11:55:21 UTC  CROP  P05 P05_c01.jpg scan_box=780,152,937,238 size=700x383
2026-12-03 11:55:21 UTC  CROP  P06 P06_c01.jpg scan_box=1413,158,1556,239 size=700x397
2026-12-03 11:55:21 UTC  CROP  P07 P07_c01.jpg scan_box=331,298,550,356 size=700x185
2026-12-03 11:55:21 UTC  CROP  P08 P08_c01.jpg scan_box=1193,289,1546,368 size=700x157
2026-12-03 11:55:21 UTC  CROP  P09 P09_c01.jpg scan_box=655,477,754,538 size=700x431
2026-12-03 11:55:21 UTC  CROP  P10 P10_c01.jpg scan_box=561,570,1102,645 size=700x97
2026-12-03 11:55:22 UTC  CROP  P11 P11_c01.jpg scan_box=1452,569,1596,633 size=700x311
2026-12-03 11:55:22 UTC  CROP  P12 P12_c01.jpg scan_box=832,665,914,731 size=700x563
2026-12-03 11:55:22 UTC  CROP  P15 P15_c01.jpg scan_box=454,860,817,985 size=700x241
2026-12-03 11:55:22 UTC  CROP  P16 P16_c01.jpg scan_box=272,999,386,1064 size=700x399
2026-12-03 11:55:22 UTC  CROP  P17 P17_c01.jpg scan_box=1006,980,1084,1056 size=700x682
2026-12-03 11:55:22 UTC  CROP  P19 P19_c01.jpg scan_box=617,1100,895,1159 size=700x149
2026-12-03 11:55:22 UTC  CROP  P20 P20_c01.jpg scan_box=1410,1097,1575,1156 size=700x250
2026-12-03 11:55:23 UTC  CROP  P21 P21_c01.jpg scan_box=756,1300,862,1369 size=700x456
2026-12-03 11:55:23 UTC  CROP  P23 P23_c01.jpg scan_box=1178,1361,1404,1473 size=700x347
2026-12-03 11:55:23 UTC  CROP  P23 P23_c02.jpg scan_box=657,1545,977,1631 size=700x188
2026-12-03 11:55:23 UTC  CROP  P23 P23_c03.jpg scan_box=558,1633,704,1710 size=700x369
2026-12-03 11:55:23 UTC  CROP  P24 P24_c01.jpg scan_box=1227,1913,1321,1980 size=700x499
2026-12-03 11:55:23 UTC  CROP  X01 X01_c01.jpg scan_box=221,168,340,266 size=700x576 on=G01
2026-12-03 11:55:53 UTC  READINGS  places=18 letters=31 seen_sha256=41cd50b628e834414f9f421267a8139855ff366cb602fb0286aa3415659a64bc
2026-12-03 11:58:06 UTC  APPLY  places=18 changed=12 page_sha256=40dbb1abd343aeaa648a64f3a1ed965d38e9508c02a26fb44972a389f29820c4 answers_sha256=fe75f9e17a9d45a7fc5937a6372fea4b542c9dabfb1e9f7166bd03d42269bb8c unknown_commands=0
2026-12-03 11:58:06 UTC  DONE  all conditions hold
```
