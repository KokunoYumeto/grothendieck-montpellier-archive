# How the run worked: Q93_20_93_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_20_93_031

Page: cote 93, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 08:40:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:26:30 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=30
2026-12-03 08:28:48 UTC  CROP  P03 P03_c01.jpg scan_box=120,96,215,168 size=700x531
2026-12-03 08:28:48 UTC  CROP  P04 P04_c01.jpg scan_box=212,111,414,192 size=700x281
2026-12-03 08:28:48 UTC  CROP  P05 P05_c01.jpg scan_box=127,191,402,272 size=700x206
2026-12-03 08:28:49 UTC  CROP  P05 P05_c02.jpg scan_box=1106,131,1612,306 size=700x242
2026-12-03 08:28:49 UTC  CROP  P06 P06_c01.jpg scan_box=137,272,617,353 size=700x118
2026-12-03 08:28:49 UTC  CROP  P07 P07_c01.jpg scan_box=1459,308,1626,369 size=700x256
2026-12-03 08:28:49 UTC  CROP  P08 P08_c01.jpg scan_box=673,517,815,593 size=700x375
2026-12-03 08:28:49 UTC  CROP  P09 P09_c01.jpg scan_box=228,607,605,693 size=700x160
2026-12-03 08:28:49 UTC  CROP  P10 P10_c01.jpg scan_box=817,602,909,672 size=700x533
2026-12-03 08:28:50 UTC  CROP  P12 P12_c01.jpg scan_box=251,731,511,819 size=700x237
2026-12-03 08:28:50 UTC  CROP  P13 P13_c01.jpg scan_box=1284,726,1433,814 size=700x413
2026-12-03 08:28:50 UTC  CROP  P14 P14_c01.jpg scan_box=996,1042,1300,1135 size=700x214
2026-12-03 08:28:50 UTC  CROP  P15 P15_c01.jpg scan_box=1515,1001,1713,1142 size=700x498
2026-12-03 08:28:50 UTC  CROP  P16 P16_c01.jpg scan_box=1111,1194,1717,1325 size=700x151
2026-12-03 08:29:42 UTC  CROP  P20 P20_c01.jpg scan_box=217,1499,558,1584 size=700x174
2026-12-03 08:29:43 UTC  CROP  P21 P21_c01.jpg scan_box=604,1501,768,1568 size=700x286
2026-12-03 08:29:43 UTC  CROP  P22 P22_c01.jpg scan_box=542,1545,713,1624 size=700x323
2026-12-03 08:29:43 UTC  CROP  P23 P23_c01.jpg scan_box=177,1601,271,1702 size=651x700
2026-12-03 08:29:43 UTC  CROP  P24 P24_c01.jpg scan_box=597,1581,842,1679 size=700x280
2026-12-03 08:29:43 UTC  CROP  P25 P25_c01.jpg scan_box=539,1662,718,1769 size=700x418
2026-12-03 08:29:43 UTC  CROP  P27 P27_c01.jpg scan_box=388,1892,777,1966 size=700x133
2026-12-03 08:29:44 UTC  CROP  P28 P28_c01.jpg scan_box=785,1890,937,1963 size=700x336
2026-12-03 08:29:44 UTC  CROP  P28 P28_c02.jpg scan_box=1186,1893,1429,1973 size=700x230
2026-12-03 08:29:44 UTC  CROP  P29 P29_c01.jpg scan_box=1079,1985,1466,2081 size=700x174
2026-12-03 08:29:44 UTC  CROP  P30 P30_c01.jpg scan_box=732,2084,1224,2186 size=700x145
2026-12-03 08:29:44 UTC  CROP  P31 P31_c01.jpg scan_box=1119,132,1680,322 size=700x237 on=G01
2026-12-03 08:29:45 UTC  CROP  P33 P33_c01.jpg scan_box=16,1137,160,1273 size=700x661 on=G03
2026-12-03 08:29:45 UTC  CROP  P34 P34_c01.jpg scan_box=23,1236,255,1578 size=475x700 on=page.jpg
2026-12-03 08:32:06 UTC  READINGS  places=26 letters=49 seen_sha256=93d4f920520a8a83117e32a577f95ad15d735c1854929e1c708f5bd0d6c2e6b9
2026-12-03 08:33:42 UTC  CROP  P15 P15_c02.jpg scan_box=1280,1049,1718,1147 size=700x157
2026-12-03 08:33:43 UTC  CROP  P25 P25_c02.jpg scan_box=521,1535,728,1770 size=617x700
2026-12-03 08:33:43 UTC  CROP  P31 P31_c02.jpg scan_box=1116,188,1198,270 size=700x700 on=G01
2026-12-03 08:33:43 UTC  CROP  P26 P26_c01.jpg scan_box=687,1765,866,1834 size=700x270 on=G05
2026-12-03 08:40:18 UTC  APPLY-STOPPED  rows P16 and P33 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:40:57 UTC  APPLY  places=26 changed=12 page_sha256=be453ecc7d8aea99e9f84368ac34200246f1d43bbea2decee7236b08e5bbef07 answers_sha256=529501797df6c28dee8f4f45983b0363587666e8da99644573ed255e0699e53d unknown_commands=1
2026-12-03 08:40:57 UTC  DONE  all conditions hold
```
