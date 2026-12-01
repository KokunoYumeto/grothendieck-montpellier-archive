# How the run worked: P78_12_78_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_12_78_059

Page: cote 78, scan 59. Written by tools/done.py from out/progress.log, 2026-12-01 18:39:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:33:04 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=22
2026-12-01 18:34:17 UTC  CROP  P01 P01_c01.jpg scan_box=244,150,631,278 size=700x232
2026-12-01 18:34:18 UTC  CROP  P02 P02_c01.jpg scan_box=773,287,949,381 size=700x374
2026-12-01 18:34:18 UTC  CROP  P03 P03_c01.jpg scan_box=1367,276,1636,381 size=700x273
2026-12-01 18:34:18 UTC  CROP  P04 P04_c01.jpg scan_box=656,371,1231,475 size=700x127
2026-12-01 18:34:19 UTC  CROP  P05 P05_c01.jpg scan_box=846,382,1065,450 size=700x217
2026-12-01 18:34:19 UTC  CROP  P07 P07_c01.jpg scan_box=732,650,909,729 size=700x312
2026-12-01 18:34:20 UTC  CROP  P07 P07_c02.jpg scan_box=981,638,1089,725 size=700x564
2026-12-01 18:34:20 UTC  CROP  P07 P07_c03.jpg scan_box=1188,634,1388,718 size=700x294
2026-12-01 18:34:21 UTC  CROP  P07 P07_c04.jpg scan_box=979,712,1084,777 size=700x433
2026-12-01 18:34:22 UTC  CROP  P07 P07_c05.jpg scan_box=1223,712,1348,774 size=700x347
2026-12-01 18:34:23 UTC  CROP  P10 P10_c01.jpg scan_box=233,968,555,1080 size=700x243
2026-12-01 18:34:24 UTC  CROP  P12 P12_c01.jpg scan_box=576,1059,907,1147 size=700x186
2026-12-01 18:34:25 UTC  CROP  P13 P13_c01.jpg scan_box=455,1186,763,1284 size=700x223
2026-12-01 18:34:26 UTC  CROP  P14 P14_c01.jpg scan_box=816,1191,1086,1317 size=700x327
2026-12-01 18:34:26 UTC  CROP  P15 P15_c01.jpg scan_box=369,1325,511,1411 size=700x424
2026-12-01 18:34:27 UTC  CROP  P16 P16_c01.jpg scan_box=465,1543,795,1686 size=700x303
2026-12-01 18:34:27 UTC  CROP  P18 P18_c01.jpg scan_box=263,1739,592,1880 size=700x300
2026-12-01 18:34:27 UTC  CROP  P21 P21_c01.jpg scan_box=255,2105,376,2181 size=700x440
2026-12-01 18:34:28 UTC  CROP  P22 P22_c01.jpg scan_box=1461,2072,1606,2142 size=700x338
2026-12-01 18:36:20 UTC  READINGS  places=18 letters=35 seen_sha256=25335e8454ac6c6dcd5378cfe5da0ad2210fc759cb0ebd28e3a8f061e2f90b73
2026-12-01 18:37:37 UTC  CROP  P16 P16_c02.jpg scan_box=1132,1404,1320,1498 size=700x350
2026-12-01 18:37:37 UTC  CROP  P01 P01_c02.jpg scan_box=898,47,1494,152 size=700x123 on=page.jpg
2026-12-01 18:39:25 UTC  APPLY  places=18 changed=8 page_sha256=f33947309ff90d7df61986a68d2345559bfc298bfd29eb9e4181f053095ccb56 answers_sha256=d03c17909ea4db45fcf1b6f6b340fc7fbc7c8ed65426657fe8a5903357e7728b unknown_commands=0
2026-12-01 18:39:26 UTC  DONE  all conditions hold
```
