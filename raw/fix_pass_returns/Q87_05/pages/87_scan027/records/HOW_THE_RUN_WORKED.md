# How the run worked: Q87_05_87_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_05_87_027

Page: cote 87, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:41 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=34
2026-12-02 08:40:15 UTC  CROP  P01 P01_c01.jpg scan_box=251,66,424,147 size=700x328
2026-12-02 08:40:15 UTC  CROP  P02 P02_c01.jpg scan_box=959,211,1056,305 size=700x678
2026-12-02 08:40:16 UTC  CROP  P03 P03_c01.jpg scan_box=434,341,653,415 size=700x237
2026-12-02 08:40:16 UTC  CROP  P04 P04_c01.jpg scan_box=947,342,1158,444 size=700x338
2026-12-02 08:40:16 UTC  CROP  P04 P04_c02.jpg scan_box=1051,431,1261,527 size=700x320
2026-12-02 08:40:16 UTC  CROP  P05 P05_c01.jpg scan_box=375,505,453,594 size=613x700
2026-12-02 08:40:17 UTC  CROP  P06 P06_c01.jpg scan_box=583,491,803,612 size=700x385
2026-12-02 08:40:17 UTC  CROP  P07 P07_c01.jpg scan_box=796,499,938,606 size=700x527
2026-12-02 08:40:17 UTC  CROP  P08 P08_c01.jpg scan_box=897,586,1025,687 size=700x552
2026-12-02 08:40:17 UTC  CROP  P09 P09_c01.jpg scan_box=1018,625,1259,692 size=700x195
2026-12-02 08:40:17 UTC  CROP  P11 P11_c01.jpg scan_box=790,716,1070,804 size=700x220
2026-12-02 08:40:18 UTC  CROP  P12 P12_c01.jpg scan_box=1189,705,1537,807 size=700x205
2026-12-02 08:40:18 UTC  CROP  P13 P13_c01.jpg scan_box=299,838,423,894 size=700x316
2026-12-02 08:40:18 UTC  CROP  P14 P14_c01.jpg scan_box=606,914,711,998 size=700x560
2026-12-02 08:40:18 UTC  CROP  P16 P16_c01.jpg scan_box=1219,925,1466,1010 size=700x241
2026-12-02 08:40:18 UTC  CROP  P17 P17_c01.jpg scan_box=820,1097,999,1239 size=700x555
2026-12-02 08:40:19 UTC  CROP  P19 P19_c01.jpg scan_box=1322,1387,1668,1523 size=700x275
2026-12-02 08:40:19 UTC  CROP  P22 P22_c01.jpg scan_box=1423,1508,1619,1606 size=700x350
2026-12-02 08:40:19 UTC  CROP  P23 P23_c01.jpg scan_box=1430,1674,1540,1783 size=700x694
2026-12-02 08:40:19 UTC  CROP  P24 P24_c01.jpg scan_box=764,1743,948,1841 size=700x373
2026-12-02 08:40:19 UTC  CROP  P26 P26_c01.jpg scan_box=905,1871,1527,1962 size=700x102
2026-12-02 08:40:19 UTC  CROP  P28 P28_c01.jpg scan_box=1453,2069,1678,2186 size=700x364
2026-12-02 08:40:20 UTC  CROP  P29 P29_c01.jpg scan_box=323,2164,405,2262 size=586x700
2026-12-02 08:40:20 UTC  CROP  P30 P30_c01.jpg scan_box=715,2141,1031,2243 size=700x226
2026-12-02 08:40:20 UTC  CROP  P32 P32_c01.jpg scan_box=1279,2265,1377,2326 size=700x436
2026-12-02 08:40:20 UTC  CROP  P33 P33_c01.jpg scan_box=1542,2229,1667,2316 size=700x487
2026-12-02 08:40:20 UTC  CROP  P35 P35_c01.jpg scan_box=16,1215,245,1737 size=307x700 on=page.jpg
2026-12-02 08:40:21 UTC  CROP  P35 P35_c02.jpg scan_box=16,1701,249,2243 size=301x700 on=page.jpg
2026-12-02 08:40:21 UTC  CROP  P36 P36_c01.jpg scan_box=24,2202,249,2351 size=700x464 on=page.jpg
2026-12-02 08:42:46 UTC  READINGS  places=27 letters=52 seen_sha256=7ed42f2dabe0bb6d205e12335557a5fc443dffffe3712f1b35301116daa88c42
2026-12-02 08:44:20 UTC  CROP  P19 P19_c02.jpg scan_box=1070,1392,1190,1495 size=700x601
2026-12-02 08:44:20 UTC  CROP  P36 P36_c02.jpg scan_box=1410,1491,1621,1613 size=700x405 on=G03
2026-12-02 08:44:20 UTC  CROP  X02 X02_c01.jpg scan_box=581,827,709,909 size=700x448 on=G02
2026-12-02 08:44:20 UTC  CROP  X01 X01_c01.jpg scan_box=1070,1864,1293,1962 size=700x308 on=G04
2026-12-02 08:53:11 UTC  APPLY  places=27 changed=10 page_sha256=6f12da3fbd1bed7f25958414c2f155fb06b7af14655f43ea3460edcb3bfdbbbb answers_sha256=38d36657f9c352b32145a41b75587e0bda30f2ff319992d206bf6cb0dc248790 unknown_commands=0
2026-12-02 08:53:11 UTC  DONE  all conditions hold
2026-12-02 09:21:00 UTC  DONE  all conditions hold
2026-12-02 09:24:30 UTC  APPLY  places=27 changed=10 page_sha256=6f12da3fbd1bed7f25958414c2f155fb06b7af14655f43ea3460edcb3bfdbbbb answers_sha256=feab620bbc954ca6e3549e4723bf199dd706a525d4b42d183bcd429efbb27a09 unknown_commands=0
2026-12-02 09:24:30 UTC  DONE  all conditions hold
```
