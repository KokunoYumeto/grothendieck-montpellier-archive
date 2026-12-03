# How the run worked: Q57_04_57_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_04_57_043

Page: cote 57, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 12:33:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 16 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:18:25 UTC  PLACES  places=32 pictures=5 his=0 placed_by_map=38
2026-12-03 12:20:37 UTC  CROP  P01 P01_c01.jpg scan_box=236,79,480,169 size=700x258
2026-12-03 12:20:37 UTC  CROP  P02 P02_c01.jpg scan_box=670,255,841,315 size=700x246
2026-12-03 12:20:37 UTC  CROP  P04 P04_c01.jpg scan_box=1205,340,1440,408 size=700x203
2026-12-03 12:20:37 UTC  CROP  P05 P05_c01.jpg scan_box=561,403,679,480 size=700x457
2026-12-03 12:20:37 UTC  CROP  P06 P06_c01.jpg scan_box=921,464,1336,561 size=700x164
2026-12-03 12:20:37 UTC  CROP  P09 P09_c01.jpg scan_box=286,670,993,749 size=700x78
2026-12-03 12:20:37 UTC  CROP  P09 P09_c02.jpg scan_box=1010,651,1620,744 size=700x107
2026-12-03 12:20:38 UTC  CROP  P09 P09_c03.jpg scan_box=299,726,513,867 size=700x461
2026-12-03 12:20:38 UTC  CROP  P12 P12_c01.jpg scan_box=648,846,745,911 size=700x469
2026-12-03 12:20:38 UTC  CROP  P13 P13_c01.jpg scan_box=1087,859,1221,900 size=700x214
2026-12-03 12:20:38 UTC  CROP  P14 P14_c01.jpg scan_box=1248,834,1401,918 size=700x384
2026-12-03 12:20:38 UTC  CROP  P15 P15_c01.jpg scan_box=604,892,870,934 size=700x111
2026-12-03 12:20:38 UTC  CROP  P16 P16_c01.jpg scan_box=1248,892,1442,940 size=700x173
2026-12-03 12:20:38 UTC  CROP  P17 P17_c01.jpg scan_box=417,918,530,971 size=700x328
2026-12-03 12:20:39 UTC  CROP  P18 P18_c01.jpg scan_box=1036,896,1195,964 size=700x299
2026-12-03 12:20:39 UTC  CROP  P20 P20_c01.jpg scan_box=1396,914,1533,972 size=700x296
2026-12-03 12:20:39 UTC  CROP  P21 P21_c01.jpg scan_box=1457,936,1649,1012 size=700x277
2026-12-03 12:20:39 UTC  CROP  P22 P22_c01.jpg scan_box=680,1006,825,1073 size=700x323
2026-12-03 12:20:39 UTC  CROP  P23 P23_c01.jpg scan_box=1033,1003,1517,1109 size=700x153
2026-12-03 12:20:39 UTC  CROP  P23 P23_c02.jpg scan_box=335,1110,512,1179 size=700x273
2026-12-03 12:21:07 UTC  CROP  P27 P27_c01.jpg scan_box=1428,1195,1591,1274 size=700x339
2026-12-03 12:21:08 UTC  CROP  P29 P29_c01.jpg scan_box=1051,1298,1119,1353 size=700x566
2026-12-03 12:21:08 UTC  CROP  P30 P30_c01.jpg scan_box=1312,1283,1511,1367 size=700x295
2026-12-03 12:21:08 UTC  CROP  P31 P31_c01.jpg scan_box=751,1388,1531,1456 size=700x61
2026-12-03 12:21:08 UTC  CROP  P32 P32_c01.jpg scan_box=1304,1439,1644,1551 size=700x231
2026-12-03 12:21:08 UTC  CROP  P33 P33_c01.jpg scan_box=775,1656,958,1751 size=700x363
2026-12-03 12:21:08 UTC  CROP  P35 P35_c01.jpg scan_box=975,1829,1150,1903 size=700x296
2026-12-03 12:21:09 UTC  CROP  P36 P36_c01.jpg scan_box=1466,1833,1629,1936 size=700x442
2026-12-03 12:21:09 UTC  CROP  P37 P37_c01.jpg scan_box=853,2012,1037,2137 size=700x476
2026-12-03 12:21:09 UTC  CROP  P38 P38_c01.jpg scan_box=1223,2014,1645,2133 size=700x197
2026-12-03 12:21:09 UTC  CROP  P40 P40_c01.jpg scan_box=34,711,297,1008 size=620x700 on=page.jpg
2026-12-03 12:21:09 UTC  CROP  P42 P42_c01.jpg scan_box=15,1308,453,1715 size=700x650 on=page.jpg
2026-12-03 12:21:09 UTC  CROP  P43 P43_c01.jpg scan_box=45,1688,373,1939 size=700x536 on=page.jpg
2026-12-03 12:22:48 UTC  CROP  P40 P40_c02.jpg scan_box=30,870,301,1034 size=700x424 on=page.jpg
2026-12-03 12:22:48 UTC  CROP  P06 P06_c02.jpg scan_box=523,480,603,547 size=700x586
2026-12-03 12:23:25 UTC  CROP  P42 P42_c02.jpg scan_box=19,1460,320,1696 size=700x549 on=page.jpg
2026-12-03 12:25:33 UTC  READINGS  places=32 letters=63 seen_sha256=44d1b9e4cdcd0e9199d8b38437f9c1b3495b926dff7fd4d59304259562e1cf40
2026-12-03 12:29:44 UTC  APPLY  places=32 changed=15 page_sha256=99a0047f4b65fe947c1001418740e88ec7b49cfa2753ff9801252a61c93417d9 answers_sha256=cfcde9acf868a589e731897e4ea3f36abb97878b43e54ceb30112ce684f79f28 unknown_commands=0
2026-12-03 12:31:24 UTC  APPLY  places=32 changed=15 page_sha256=da1ab818587cd602cd0bc7b412ba6be665d1ab586a52f513036b2c63acf05462 answers_sha256=55b3c4d9993ca5752d601033408996a33bdc42f812745c9e03385a4cb469a9b6 unknown_commands=0
2026-12-03 12:31:24 UTC  DONE  all conditions hold
2026-12-03 12:33:49 UTC  DONE  all conditions hold
```
