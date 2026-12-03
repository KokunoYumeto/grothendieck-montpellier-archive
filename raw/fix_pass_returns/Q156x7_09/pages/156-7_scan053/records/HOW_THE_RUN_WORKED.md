# How the run worked: Q156x7_09_156-7_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_09_156-7_053

Page: cote 156-7, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 09:31:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:17:15 UTC  PLACES  places=31 pictures=7 his=4 placed_by_map=27
2026-12-03 09:18:58 UTC  CROP  P01 P01_c01.jpg scan_box=694,125,919,205 size=700x249
2026-12-03 09:18:58 UTC  CROP  P02 P02_c01.jpg scan_box=1322,111,1620,206 size=700x223
2026-12-03 09:18:59 UTC  CROP  P03 P03_c01.jpg scan_box=1041,187,1173,290 size=700x546
2026-12-03 09:18:59 UTC  CROP  P04 P04_c01.jpg scan_box=1353,194,1420,283 size=527x700
2026-12-03 09:18:59 UTC  CROP  P05 P05_c01.jpg scan_box=1428,196,1517,269 size=700x574
2026-12-03 09:18:59 UTC  CROP  P06 P06_c01.jpg scan_box=1524,259,1662,331 size=700x365
2026-12-03 09:18:59 UTC  CROP  P07 P07_c01.jpg scan_box=277,364,491,479 size=700x376
2026-12-03 09:18:59 UTC  CROP  P08 P08_c01.jpg scan_box=277,456,639,571 size=700x222
2026-12-03 09:18:59 UTC  CROP  P08 P08_c02.jpg scan_box=963,437,1220,516 size=700x215
2026-12-03 09:19:00 UTC  CROP  P09 P09_c01.jpg scan_box=285,538,552,629 size=700x239
2026-12-03 09:19:00 UTC  CROP  P09 P09_c02.jpg scan_box=1246,523,1477,591 size=700x206
2026-12-03 09:19:00 UTC  CROP  P10 P10_c01.jpg scan_box=294,626,529,725 size=700x295
2026-12-03 09:19:00 UTC  CROP  P11 P11_c01.jpg scan_box=893,616,970,679 size=700x573
2026-12-03 09:19:00 UTC  CROP  P12 P12_c01.jpg scan_box=976,620,1087,680 size=700x378
2026-12-03 09:19:00 UTC  CROP  P13 P13_c01.jpg scan_box=691,702,908,823 size=700x390
2026-12-03 09:19:00 UTC  CROP  P13 P13_c02.jpg scan_box=1216,778,1666,866 size=700x137
2026-12-03 09:19:01 UTC  CROP  P14 P14_c01.jpg scan_box=1011,900,1266,1090 size=700x522
2026-12-03 09:19:01 UTC  CROP  P14 P14_c02.jpg scan_box=1276,862,1656,955 size=700x171
2026-12-03 09:19:01 UTC  CROP  P15 P15_c01.jpg scan_box=732,1091,827,1161 size=700x516
2026-12-03 09:19:01 UTC  CROP  P16 P16_c01.jpg scan_box=845,1083,981,1161 size=700x401
2026-12-03 09:19:01 UTC  CROP  P17 P17_c01.jpg scan_box=625,1153,1197,1233 size=700x98
2026-12-03 09:19:01 UTC  CROP  P17 P17_c02.jpg scan_box=1345,1094,1545,1174 size=700x280
2026-12-03 09:19:01 UTC  CROP  P18 P18_c01.jpg scan_box=324,1239,580,1348 size=700x298
2026-12-03 09:19:01 UTC  CROP  P19 P19_c01.jpg scan_box=598,1265,663,1364 size=460x700
2026-12-03 09:19:02 UTC  CROP  P20 P20_c01.jpg scan_box=763,1229,1047,1334 size=700x259
2026-12-03 09:19:02 UTC  CROP  P21 P21_c01.jpg scan_box=511,1339,628,1420 size=700x485
2026-12-03 09:19:02 UTC  CROP  P22 P22_c01.jpg scan_box=504,1505,940,1606 size=700x162
2026-12-03 09:19:02 UTC  CROP  P22 P22_c02.jpg scan_box=1216,1413,1468,1487 size=700x206
2026-12-03 09:19:02 UTC  CROP  P23 P23_c01.jpg scan_box=735,1700,835,1774 size=700x518
2026-12-03 09:19:02 UTC  CROP  P24 P24_c01.jpg scan_box=885,1877,1301,1969 size=700x155
2026-12-03 09:19:02 UTC  CROP  P25 P25_c01.jpg scan_box=861,1970,1088,2047 size=700x237
2026-12-03 09:19:03 UTC  CROP  P26 P26_c01.jpg scan_box=1128,1942,1561,2020 size=700x126
2026-12-03 09:19:03 UTC  CROP  P27 P27_c01.jpg scan_box=771,2100,1134,2192 size=700x177
2026-12-03 09:19:03 UTC  CROP  P27 P27_c02.jpg scan_box=748,2184,1326,2279 size=700x115
2026-12-03 09:19:03 UTC  CROP  P28 P28_c01.jpg scan_box=1060,321,1661,436 size=700x134 on=G02
2026-12-03 09:19:03 UTC  CROP  P29 P29_c01.jpg scan_box=27,359,263,702 size=482x700 on=page.jpg
2026-12-03 09:19:03 UTC  CROP  P30 P30_c01.jpg scan_box=1071,1556,1661,1679 size=700x146 on=G04
2026-12-03 09:19:03 UTC  CROP  P31 P31_c01.jpg scan_box=7,2002,451,2346 size=700x542 on=page.jpg
2026-12-03 09:19:03 UTC  CROP  P31 P31_c02.jpg scan_box=307,1911,790,2258 size=700x503 on=page.jpg
2026-12-03 09:20:50 UTC  READINGS  places=31 letters=60 seen_sha256=04dd23dba883484def61485a01ac74d906dc12717451edffee8c7c4e7712ca90
2026-12-03 09:21:49 UTC  CROP  P25 P25_c02.jpg scan_box=666,1949,1112,2062 size=700x177
2026-12-03 09:23:29 UTC  APPLY  places=31 changed=14 page_sha256=2a5c2d4bc72ddd207c5f2875c13e7aab3805c45b8dca29ceadc18c673b8ad798 answers_sha256=1287fec437937e0cb19c7dd7bc8549c5a8780b1c505e7ffcb7809c6a33c52ddf unknown_commands=0
2026-12-03 09:23:29 UTC  DONE  all conditions hold
2026-12-03 09:31:39 UTC  DONE  all conditions hold
```
