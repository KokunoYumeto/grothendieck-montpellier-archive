# How the run worked: Q85_03_85_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_03_85_017

Page: cote 85, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 08:52:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |
| medium | 12 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:27:26 UTC  PLACES  places=32 pictures=8 his=0 placed_by_map=35
2026-12-02 08:28:46 UTC  CROP  P01 P01_c01.jpg scan_box=301,21,494,107 size=700x312
2026-12-02 08:28:46 UTC  CROP  P02 P02_c01.jpg scan_box=427,51,884,114 size=700x96
2026-12-02 08:28:46 UTC  CROP  P02 P02_c02.jpg scan_box=382,129,599,180 size=700x165
2026-12-02 08:28:46 UTC  CROP  P04 P04_c01.jpg scan_box=1260,194,1527,252 size=700x152
2026-12-02 08:28:46 UTC  CROP  P05 P05_c01.jpg scan_box=857,248,949,301 size=700x403
2026-12-02 08:28:46 UTC  CROP  P06 P06_c01.jpg scan_box=963,298,1637,385 size=700x90
2026-12-02 08:28:47 UTC  CROP  P07 P07_c01.jpg scan_box=286,534,388,594 size=700x412
2026-12-02 08:28:47 UTC  CROP  P08 P08_c01.jpg scan_box=1126,585,1288,645 size=700x259
2026-12-02 08:28:47 UTC  CROP  P10 P10_c01.jpg scan_box=953,601,1133,658 size=700x222
2026-12-02 08:28:47 UTC  CROP  P11 P11_c01.jpg scan_box=1292,601,1473,670 size=700x267
2026-12-02 08:28:47 UTC  CROP  P12 P12_c01.jpg scan_box=288,616,753,679 size=700x95
2026-12-02 08:28:47 UTC  CROP  P13 P13_c01.jpg scan_box=281,702,389,793 size=700x590
2026-12-02 08:28:48 UTC  CROP  P13 P13_c02.jpg scan_box=859,710,1467,811 size=700x116
2026-12-02 08:28:48 UTC  CROP  P14 P14_c01.jpg scan_box=625,797,925,881 size=700x196
2026-12-02 08:28:48 UTC  CROP  P15 P15_c01.jpg scan_box=651,873,1203,935 size=700x79
2026-12-02 08:28:48 UTC  CROP  P16 P16_c01.jpg scan_box=917,969,1023,1054 size=700x561
2026-12-02 08:28:48 UTC  CROP  P17 P17_c01.jpg scan_box=471,1123,1094,1191 size=700x76
2026-12-02 08:28:48 UTC  CROP  P18 P18_c01.jpg scan_box=986,1224,1077,1297 size=700x562
2026-12-02 08:28:48 UTC  CROP  P19 P19_c01.jpg scan_box=1071,1202,1502,1285 size=700x135
2026-12-02 08:28:49 UTC  CROP  P20 P20_c01.jpg scan_box=1339,1247,1554,1346 size=700x322
2026-12-02 08:28:49 UTC  CROP  P21 P21_c01.jpg scan_box=532,1293,786,1368 size=700x207
2026-12-02 08:28:49 UTC  CROP  P22 P22_c01.jpg scan_box=927,1393,981,1438 size=700x583
2026-12-02 08:28:49 UTC  CROP  P24 P24_c01.jpg scan_box=478,1409,1037,1515 size=700x133
2026-12-02 08:28:49 UTC  CROP  P25 P25_c01.jpg scan_box=291,1530,732,1608 size=700x124
2026-12-02 08:28:49 UTC  CROP  P26 P26_c01.jpg scan_box=495,1691,830,1769 size=700x163
2026-12-02 08:28:49 UTC  CROP  P27 P27_c01.jpg scan_box=663,1752,781,1825 size=700x433
2026-12-02 08:28:50 UTC  CROP  P27 P27_c02.jpg scan_box=1003,1762,1196,1868 size=700x384
2026-12-02 08:28:50 UTC  CROP  P28 P28_c01.jpg scan_box=314,1992,1030,2058 size=700x65
2026-12-02 08:28:50 UTC  CROP  P29 P29_c01.jpg scan_box=440,2036,618,2095 size=700x232
2026-12-02 08:28:50 UTC  CROP  P31 P31_c01.jpg scan_box=315,2078,1079,2153 size=700x69
2026-12-02 08:28:50 UTC  CROP  P32 P32_c01.jpg scan_box=1063,2154,1153,2215 size=700x474 on=G07
2026-12-02 08:28:50 UTC  CROP  P33 P33_c01.jpg scan_box=685,2207,1045,2293 size=700x167
2026-12-02 08:28:50 UTC  CROP  P34 P34_c01.jpg scan_box=832,2281,1200,2345 size=700x122
2026-12-02 08:28:51 UTC  CROP  P35 P35_c01.jpg scan_box=1319,2215,1473,2301 size=700x391
2026-12-02 08:28:51 UTC  CROP  P36 P36_c01.jpg scan_box=39,1416,271,1580 size=700x495
2026-12-02 08:30:11 UTC  CROP  P08 P08_c02.jpg scan_box=402,604,557,651 size=700x212
2026-12-02 08:30:11 UTC  CROP  P18 P18_c02.jpg scan_box=893,1209,1078,1302 size=700x352
2026-12-02 08:30:11 UTC  CROP  P36 P36_c02.jpg scan_box=47,1382,360,1557 size=700x391 on=G04
2026-12-02 08:31:40 UTC  READINGS  places=32 letters=64 seen_sha256=d52dd45246530b5994f7c4ed34e789ffe382db9574f587baa3312f46869dc215
2026-12-02 08:34:41 UTC  CROP  X01 X01_c01.jpg scan_box=351,120,598,180 size=700x170 on=G01
2026-12-02 08:34:41 UTC  CROP  P19 P19_c02.jpg scan_box=1149,1209,1475,1275 size=700x142
2026-12-02 08:34:41 UTC  CROP  P08 P08_c03.jpg scan_box=353,607,546,646 size=700x141
2026-12-02 08:36:57 UTC  APPLY  places=32 changed=15 page_sha256=101d85b9ed391ceed6f946adc48c998e610bab06e83cd8800b7bea2d8d49fe00 answers_sha256=5ab91e870f4eb3d57c713dd75bb38c483aea5ea1501632e7d8b17edefb05047d unknown_commands=0
2026-12-02 08:36:58 UTC  DONE  all conditions hold
2026-12-02 08:52:12 UTC  DONE  all conditions hold
```
