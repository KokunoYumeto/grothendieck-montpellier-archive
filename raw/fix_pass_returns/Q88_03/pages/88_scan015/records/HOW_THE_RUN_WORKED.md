# How the run worked: Q88_03_88_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_03_88_015

Page: cote 88, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 23 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:24 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=38
2026-12-02 08:34:21 UTC  CROP  P01 P01_c01.jpg scan_box=479,146,678,222 size=700x267
2026-12-02 08:34:21 UTC  CROP  P02 P02_c01.jpg scan_box=1097,149,1398,228 size=700x184
2026-12-02 08:34:21 UTC  CROP  P03 P03_c01.jpg scan_box=893,253,1056,310 size=700x245
2026-12-02 08:34:21 UTC  CROP  P05 P05_c01.jpg scan_box=245,299,332,424 size=487x700
2026-12-02 08:34:22 UTC  CROP  P07 P07_c01.jpg scan_box=364,515,452,595 size=700x636
2026-12-02 08:34:22 UTC  CROP  P09 P09_c01.jpg scan_box=914,500,1039,565 size=700x364
2026-12-02 08:34:22 UTC  CROP  P10 P10_c01.jpg scan_box=592,592,766,668 size=700x306
2026-12-02 08:34:22 UTC  CROP  P11 P11_c01.jpg scan_box=876,555,1128,660 size=700x292
2026-12-02 08:34:22 UTC  CROP  P12 P12_c01.jpg scan_box=1269,555,1557,655 size=700x243
2026-12-02 08:34:23 UTC  CROP  P13 P13_c01.jpg scan_box=252,674,559,761 size=700x198
2026-12-02 08:34:23 UTC  CROP  P14 P14_c01.jpg scan_box=621,776,712,832 size=700x431
2026-12-02 08:34:23 UTC  CROP  P17 P17_c01.jpg scan_box=1383,766,1468,826 size=700x494
2026-12-02 08:34:23 UTC  CROP  P19 P19_c01.jpg scan_box=436,847,544,932 size=700x551
2026-12-02 08:34:23 UTC  CROP  P20 P20_c01.jpg scan_box=381,880,786,996 size=700x200
2026-12-02 08:34:24 UTC  CROP  P21 P21_c01.jpg scan_box=737,1001,1176,1091 size=700x144
2026-12-02 08:34:24 UTC  CROP  P22 P22_c01.jpg scan_box=1077,909,1232,985 size=700x343 on=G03
2026-12-02 08:34:24 UTC  CROP  P24 P24_c01.jpg scan_box=874,1090,1281,1161 size=700x122
2026-12-02 08:34:24 UTC  CROP  P25 P25_c01.jpg scan_box=433,1198,546,1304 size=700x657
2026-12-02 08:34:24 UTC  CROP  P26 P26_c01.jpg scan_box=470,1305,786,1383 size=700x173
2026-12-02 08:34:25 UTC  CROP  P26 P26_c02.jpg scan_box=788,1274,1432,1374 size=700x109
2026-12-02 08:34:25 UTC  CROP  P27 P27_c01.jpg scan_box=655,1454,913,1601 size=700x399
2026-12-02 08:34:25 UTC  CROP  P28 P28_c01.jpg scan_box=181,1594,503,1739 size=700x315
2026-12-02 08:34:25 UTC  CROP  P28 P28_c02.jpg scan_box=523,1593,975,1720 size=700x197
2026-12-02 08:34:25 UTC  CROP  P28 P28_c03.jpg scan_box=918,1585,1590,1714 size=700x134
2026-12-02 08:34:26 UTC  CROP  P29 P29_c01.jpg scan_box=157,1764,273,1847 size=700x501
2026-12-02 08:34:26 UTC  CROP  P32 P32_c01.jpg scan_box=632,1859,852,1952 size=700x296
2026-12-02 08:34:26 UTC  CROP  P33 P33_c01.jpg scan_box=1513,1815,1644,1895 size=700x427
2026-12-02 08:34:26 UTC  CROP  P34 P34_c01.jpg scan_box=560,1943,738,2074 size=700x515
2026-12-02 08:34:26 UTC  CROP  P35 P35_c01.jpg scan_box=791,1933,1123,2081 size=700x312
2026-12-02 08:34:26 UTC  CROP  P35 P35_c02.jpg scan_box=1111,1921,1390,2068 size=700x369
2026-12-02 08:34:27 UTC  CROP  P36 P36_c01.jpg scan_box=510,2225,604,2293 size=700x506
2026-12-02 08:34:27 UTC  CROP  P39 P39_c01.jpg scan_box=1457,1273,1665,1382 size=700x367 on=G04
2026-12-02 08:36:30 UTC  CROP  P27 P27_c02.jpg scan_box=643,1372,1323,1459 size=700x90
2026-12-02 08:37:33 UTC  READINGS  places=30 letters=59 seen_sha256=0b0a27d6d655e85cc17cad1619a8eac4191ffaee5b179b42601e598f20b8a0aa
2026-12-02 08:39:16 UTC  CROP  P01 P01_c02.jpg scan_box=1472,61,1681,142 size=700x271
2026-12-02 08:39:16 UTC  CROP  P39 P39_c02.jpg scan_box=1536,1304,1666,1365 size=700x328 on=G04
2026-12-02 08:39:17 UTC  CROP  X01 X01_c01.jpg scan_box=451,510,565,604 size=700x577 on=G02
2026-12-02 08:39:17 UTC  CROP  X02 X02_c01.jpg scan_box=789,762,902,847 size=700x527 on=G03
2026-12-02 08:39:17 UTC  CROP  X03 X03_c01.jpg scan_box=1493,754,1581,843 size=692x700 on=G03
2026-12-02 08:42:55 UTC  APPLY  places=30 changed=8 page_sha256=4c310e6a5a9aaeeab949b51c40b2005441899f5312ef343f14503331ea9e91a2 answers_sha256=516924b1a9244b2f635354435cdcb985d1ba0a313190173c1716d3526c8e79b3 unknown_commands=1
2026-12-02 08:42:55 UTC  DONE  all conditions hold
2026-12-02 09:00:28 UTC  APPLY  places=30 changed=8 page_sha256=4c310e6a5a9aaeeab949b51c40b2005441899f5312ef343f14503331ea9e91a2 answers_sha256=172513eaae68e0fc4125aec23eb5b8f1931665d42b12fb1af9199525cb2ec135 unknown_commands=1
2026-12-02 09:00:28 UTC  DONE  all conditions hold
2026-12-02 09:06:12 UTC  DONE  all conditions hold
```
