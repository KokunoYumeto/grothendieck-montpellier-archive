# How the run worked: Q156x7_06_156-7_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_06_156-7_035

Page: cote 156-7, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 19:25:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 6 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 8 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 18 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:19:53 UTC  PLACES  places=33 pictures=7 his=4 placed_by_map=28
2026-12-03 19:20:59 UTC  CROP  P01 P01_c01.jpg scan_box=772,20,861,81 size=700x480
2026-12-03 19:20:59 UTC  CROP  P02 P02_c01.jpg scan_box=247,84,403,159 size=700x337
2026-12-03 19:20:59 UTC  CROP  P03 P03_c01.jpg scan_box=249,171,399,253 size=700x383
2026-12-03 19:20:59 UTC  CROP  P04 P04_c01.jpg scan_box=483,185,657,265 size=700x322
2026-12-03 19:20:59 UTC  CROP  P05 P05_c01.jpg scan_box=736,191,854,274 size=700x492
2026-12-03 19:21:00 UTC  CROP  P06 P06_c01.jpg scan_box=1042,256,1174,392 size=679x700
2026-12-03 19:21:00 UTC  CROP  P11 P11_c01.jpg scan_box=599,719,1078,809 size=700x132
2026-12-03 19:21:00 UTC  CROP  P12 P12_c01.jpg scan_box=303,844,442,941 size=700x488
2026-12-03 19:21:00 UTC  CROP  P14 P14_c01.jpg scan_box=776,970,1083,1051 size=700x185 on=G02
2026-12-03 19:21:00 UTC  CROP  P14 P14_c02.jpg scan_box=528,1075,697,1153 size=700x323
2026-12-03 19:21:00 UTC  CROP  P15 P15_c01.jpg scan_box=525,1171,723,1283 size=700x396
2026-12-03 19:21:00 UTC  CROP  P16 P16_c01.jpg scan_box=665,1330,774,1387 size=700x366
2026-12-03 19:21:01 UTC  CROP  P17 P17_c01.jpg scan_box=669,1356,1119,1416 size=700x93
2026-12-03 19:21:01 UTC  CROP  P18 P18_c01.jpg scan_box=1216,1281,1620,1420 size=700x241
2026-12-03 19:21:01 UTC  CROP  P19 P19_c01.jpg scan_box=298,1405,485,1515 size=700x412
2026-12-03 19:21:01 UTC  CROP  P20 P20_c01.jpg scan_box=768,1401,954,1498 size=700x365
2026-12-03 19:21:01 UTC  CROP  P21 P21_c01.jpg scan_box=1284,1414,1447,1495 size=700x348
2026-12-03 19:21:01 UTC  CROP  P22 P22_c01.jpg scan_box=919,1502,1113,1564 size=700x224
2026-12-03 19:21:02 UTC  CROP  P23 P23_c01.jpg scan_box=1082,1495,1340,1568 size=700x198
2026-12-03 19:21:17 UTC  CROP  P24 P24_c01.jpg scan_box=307,1663,927,1858 size=700x220
2026-12-03 19:21:17 UTC  CROP  P25 P25_c01.jpg scan_box=669,1931,1064,2061 size=700x230
2026-12-03 19:21:17 UTC  CROP  P26 P26_c01.jpg scan_box=471,2042,867,2132 size=700x159
2026-12-03 19:21:17 UTC  CROP  P27 P27_c01.jpg scan_box=355,2145,484,2257 size=700x608
2026-12-03 19:21:17 UTC  CROP  P28 P28_c01.jpg scan_box=862,2219,951,2281 size=700x488
2026-12-03 19:21:18 UTC  CROP  P29 P29_c01.jpg scan_box=1166,2244,1278,2308 size=700x400
2026-12-03 19:21:18 UTC  CROP  P30 P30_c01.jpg scan_box=1021,2284,1376,2342 size=700x114
2026-12-03 19:21:18 UTC  CROP  P31 P31_c01.jpg scan_box=1210,1284,1621,1420 size=700x232 on=G04
2026-12-03 19:21:18 UTC  CROP  P33 P33_c01.jpg scan_box=20,229,271,492 size=668x700 on=G01
2026-12-03 19:21:18 UTC  CROP  P34 P34_c01.jpg scan_box=28,1032,291,1305 size=674x700 on=G03
2026-12-03 19:21:18 UTC  CROP  P35 P35_c01.jpg scan_box=27,1057,452,1519 size=644x700 on=G03
2026-12-03 19:21:18 UTC  CROP  P36 P36_c01.jpg scan_box=3,1384,217,1870 size=308x700
2026-12-03 19:21:19 UTC  CROP  P37 P37_c01.jpg scan_box=1219,1284,1618,1415 size=700x230 on=G04
2026-12-03 19:22:08 UTC  READINGS  places=33 letters=66 seen_sha256=20382c68a2c3f544ca34e65c8386ca71d0419af589029565555c79467adec1b0
2026-12-03 19:22:58 UTC  CROP  P14 P14_c03.jpg scan_box=1258,1066,1409,1143 size=700x357 on=G02
2026-12-03 19:22:58 UTC  CROP  P15 P15_c02.jpg scan_box=1002,1179,1127,1251 size=700x403
2026-12-03 19:22:58 UTC  CROP  P11 P11_c02.jpg scan_box=965,588,1039,644 size=700x530
2026-12-03 19:22:58 UTC  CROP  P11 P11_c03.jpg scan_box=1142,758,1215,815 size=700x547
2026-12-03 19:22:59 UTC  CROP  X01 X01_c01.jpg scan_box=412,407,561,487 size=700x376 on=G01
2026-12-03 19:22:59 UTC  CROP  P31 P31_c02.jpg scan_box=26,229,260,485 size=640x700 on=G01
2026-12-03 19:24:23 UTC  APPLY-STOPPED  rows P18 and P19 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:25:21 UTC  APPLY  places=33 changed=14 page_sha256=01e8c5e3ac4b866fbf354220f66cf930c6d072c0b8f95417bbc44bd4f9537b93 answers_sha256=d1b4fe8299e4cd5c7495dd3b34b9e902248df6068e2bb4a67b0bf0a8ec138b18 unknown_commands=0
2026-12-03 19:25:21 UTC  DONE  all conditions hold
```
