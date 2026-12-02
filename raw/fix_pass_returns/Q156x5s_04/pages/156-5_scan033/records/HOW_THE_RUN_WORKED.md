# How the run worked: Q156x5s_04_156-5_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_04_156-5_033

Page: cote 156-5, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 16:37:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 11 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 24 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:29:40 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=46
2026-12-02 16:30:01 UTC  CROP  P01 P01_c01.jpg scan_box=251,73,359,160 size=700x564
2026-12-02 16:30:01 UTC  CROP  P07 P07_c01.jpg scan_box=474,327,857,411 size=700x154
2026-12-02 16:30:01 UTC  CROP  P08 P08_c01.jpg scan_box=1052,311,1355,402 size=700x210
2026-12-02 16:30:02 UTC  CROP  P09 P09_c01.jpg scan_box=257,404,526,493 size=700x232
2026-12-02 16:30:02 UTC  CROP  P10 P10_c01.jpg scan_box=939,392,1089,468 size=700x355
2026-12-02 16:30:02 UTC  CROP  P11 P11_c01.jpg scan_box=1092,385,1280,480 size=700x354
2026-12-02 16:30:02 UTC  CROP  P12 P12_c01.jpg scan_box=901,456,1048,552 size=700x457
2026-12-02 16:30:02 UTC  CROP  P13 P13_c01.jpg scan_box=1238,451,1431,563 size=700x406
2026-12-02 16:30:02 UTC  CROP  P13 P13_c02.jpg scan_box=1426,442,1663,564 size=700x360
2026-12-02 16:30:02 UTC  CROP  P14 P14_c01.jpg scan_box=696,536,908,629 size=700x307
2026-12-02 16:30:03 UTC  CROP  P15 P15_c01.jpg scan_box=1275,536,1471,618 size=700x293
2026-12-02 16:30:03 UTC  CROP  P16 P16_c01.jpg scan_box=527,718,961,818 size=700x161
2026-12-02 16:30:03 UTC  CROP  P17 P17_c01.jpg scan_box=1131,713,1368,804 size=700x269
2026-12-02 16:30:03 UTC  CROP  P18 P18_c01.jpg scan_box=256,830,448,927 size=700x354
2026-12-02 16:30:03 UTC  CROP  P19 P19_c01.jpg scan_box=561,815,805,910 size=700x273
2026-12-02 16:30:03 UTC  CROP  P20 P20_c01.jpg scan_box=1091,796,1262,881 size=700x348
2026-12-02 16:30:04 UTC  CROP  P21 P21_c01.jpg scan_box=440,916,657,991 size=700x242
2026-12-02 16:30:32 UTC  CROP  P22 P22_c01.jpg scan_box=694,905,798,986 size=700x545
2026-12-02 16:30:32 UTC  CROP  P23 P23_c01.jpg scan_box=1328,860,1643,972 size=700x249
2026-12-02 16:30:33 UTC  CROP  P24 P24_c01.jpg scan_box=418,947,1075,1094 size=700x157
2026-12-02 16:30:33 UTC  CROP  P25 P25_c01.jpg scan_box=1414,970,1598,1072 size=700x388
2026-12-02 16:30:33 UTC  CROP  P25 P25_c02.jpg scan_box=254,1099,342,1207 size=570x700
2026-12-02 16:30:33 UTC  CROP  P26 P26_c01.jpg scan_box=350,1095,678,1214 size=700x254
2026-12-02 16:30:33 UTC  CROP  P27 P27_c01.jpg scan_box=1020,1050,1440,1182 size=700x220
2026-12-02 16:30:34 UTC  CROP  P28 P28_c01.jpg scan_box=522,1173,733,1285 size=700x372
2026-12-02 16:30:34 UTC  CROP  P29 P29_c01.jpg scan_box=552,1270,725,1384 size=700x461
2026-12-02 16:30:34 UTC  CROP  P30 P30_c01.jpg scan_box=1083,1242,1432,1348 size=700x213
2026-12-02 16:30:34 UTC  CROP  P33 P33_c01.jpg scan_box=987,1403,1138,1494 size=700x422
2026-12-02 16:30:34 UTC  CROP  P39 P39_c01.jpg scan_box=599,1654,1270,1779 size=700x130 on=G05
2026-12-02 16:30:34 UTC  CROP  P40 P40_c01.jpg scan_box=590,1944,1030,2039 size=700x151 on=G06
2026-12-02 16:30:35 UTC  CROP  P41 P41_c01.jpg scan_box=531,2028,717,2120 size=700x346 on=G06
2026-12-02 16:30:35 UTC  CROP  P43 P43_c01.jpg scan_box=501,2111,1095,2195 size=700x99
2026-12-02 16:30:35 UTC  CROP  P44 P44_c01.jpg scan_box=1338,2153,1422,2236 size=700x692
2026-12-02 16:30:35 UTC  CROP  P45 P45_c01.jpg scan_box=1410,2151,1544,2241 size=700x470
2026-12-02 16:31:24 UTC  READINGS  places=32 letters=55 seen_sha256=dd9116d4704d76d5775b7e6ef977c2cec59f63fec06e05a33da61cdcc4abf02b
2026-12-02 16:31:44 UTC  CROP  X01 X01_c01.jpg scan_box=1059,528,1233,619 size=700x366 on=G02
2026-12-02 16:35:36 UTC  APPLY  places=32 changed=13 page_sha256=7d1235e497cb7af8dd5ece1382d82fbe177736e4b60248da898e12159f42d514 answers_sha256=b9a364de9dada5da69904d57d87a28f1cc8a8c38671b138a70bac88c01b93738 unknown_commands=0
2026-12-02 16:35:36 UTC  DONE  all conditions hold
2026-12-02 16:37:32 UTC  DONE  all conditions hold
```
