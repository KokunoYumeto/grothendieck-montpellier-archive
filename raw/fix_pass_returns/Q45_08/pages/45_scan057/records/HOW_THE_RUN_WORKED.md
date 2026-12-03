# How the run worked: Q45_08_45_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_08_45_057

Page: cote 45, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 20:51:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 3 |
| SKELETON | 14 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 12 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:47:33 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=41
2026-12-03 20:47:44 UTC  CROP  P01 P01_c01.jpg scan_box=218,65,393,155 size=700x360
2026-12-03 20:47:44 UTC  CROP  P02 P02_c01.jpg scan_box=1210,86,1421,169 size=700x275
2026-12-03 20:47:44 UTC  CROP  P04 P04_c01.jpg scan_box=1444,236,1585,313 size=700x382
2026-12-03 20:47:44 UTC  CROP  P05 P05_c01.jpg scan_box=1002,273,1329,367 size=700x201
2026-12-03 20:47:44 UTC  CROP  P06 P06_c01.jpg scan_box=1298,316,1541,388 size=700x207
2026-12-03 20:47:45 UTC  CROP  P07 P07_c01.jpg scan_box=462,372,623,448 size=700x330
2026-12-03 20:47:45 UTC  CROP  P09 P09_c01.jpg scan_box=1092,383,1213,457 size=700x428
2026-12-03 20:47:45 UTC  CROP  P10 P10_c01.jpg scan_box=1299,397,1409,475 size=700x496
2026-12-03 20:47:45 UTC  CROP  P11 P11_c01.jpg scan_box=706,447,866,537 size=700x394
2026-12-03 20:47:45 UTC  CROP  P12 P12_c01.jpg scan_box=1095,444,1607,530 size=700x118
2026-12-03 20:47:45 UTC  CROP  P12 P12_c02.jpg scan_box=468,528,1290,595 size=700x57 on=G03
2026-12-03 20:47:45 UTC  CROP  P13 P13_c01.jpg scan_box=1393,515,1586,595 size=700x290
2026-12-03 20:47:45 UTC  CROP  P14 P14_c01.jpg scan_box=588,591,790,681 size=700x312
2026-12-03 20:47:58 UTC  CROP  P16 P16_c01.jpg scan_box=1364,576,1584,681 size=700x334
2026-12-03 20:47:58 UTC  CROP  P17 P17_c01.jpg scan_box=496,669,793,765 size=700x226
2026-12-03 20:47:58 UTC  CROP  P20 P20_c01.jpg scan_box=475,824,708,903 size=700x237
2026-12-03 20:47:58 UTC  CROP  P21 P21_c01.jpg scan_box=1002,788,1584,882 size=700x113
2026-12-03 20:47:58 UTC  CROP  P22 P22_c01.jpg scan_box=690,884,852,969 size=700x367
2026-12-03 20:47:58 UTC  CROP  P24 P24_c01.jpg scan_box=522,1058,641,1122 size=700x376
2026-12-03 20:47:58 UTC  CROP  P25 P25_c01.jpg scan_box=1391,1041,1618,1136 size=700x293
2026-12-03 20:47:58 UTC  CROP  P26 P26_c01.jpg scan_box=1298,1126,1671,1221 size=700x178
2026-12-03 20:47:59 UTC  CROP  P27 P27_c01.jpg scan_box=1046,1196,1183,1271 size=700x383
2026-12-03 20:47:59 UTC  CROP  P28 P28_c01.jpg scan_box=531,1269,797,1349 size=700x211
2026-12-03 20:47:59 UTC  CROP  P29 P29_c01.jpg scan_box=1206,1257,1608,1350 size=700x162
2026-12-03 20:47:59 UTC  CROP  P30 P30_c01.jpg scan_box=1455,1338,1634,1423 size=700x332
2026-12-03 20:48:12 UTC  CROP  P34 P34_c01.jpg scan_box=1283,1536,1538,1623 size=700x239
2026-12-03 20:48:12 UTC  CROP  P35 P35_c01.jpg scan_box=1523,1534,1653,1619 size=700x458
2026-12-03 20:48:12 UTC  CROP  P35 P35_c02.jpg scan_box=543,1624,689,1705 size=700x388
2026-12-03 20:48:12 UTC  CROP  P36 P36_c01.jpg scan_box=723,1618,866,1694 size=700x372
2026-12-03 20:48:12 UTC  CROP  P38 P38_c01.jpg scan_box=553,1689,1177,1787 size=700x110
2026-12-03 20:48:12 UTC  CROP  P39 P39_c01.jpg scan_box=680,1755,853,1843 size=700x356
2026-12-03 20:48:12 UTC  CROP  P42 P42_c01.jpg scan_box=74,871,418,988 size=700x238 on=G03
2026-12-03 20:48:12 UTC  CROP  P12 P12_c03.jpg scan_box=474,527,943,602 size=700x112 on=G03
2026-12-03 20:48:34 UTC  READINGS  places=30 letters=57 seen_sha256=4dc8a489249e8dff74d37812fc9b4bdf27ae502e4b27b371bb86445a235e7019
2026-12-03 20:49:32 UTC  APPLY  places=30 changed=15 page_sha256=29abd00b83b4326c0a256648548d88c911b86943aeb999492eaa8fb32231c782 answers_sha256=b0c04ecab073548a88f6858bd3b00532d4d1694e3d1ed7d519de01528d0b33ec unknown_commands=0
2026-12-03 20:49:32 UTC  DONE  all conditions hold
2026-12-03 20:49:36 UTC  APPLY  places=30 changed=15 page_sha256=0ec91a9a0cd5d6b5eb76237b14da43bf8796f1c36d699821ac2e220e4f0c94a5 answers_sha256=71adeb4a53486aab5878caecb37e4d16871a491365ce1c0a6b33f619088dfd2f unknown_commands=0
2026-12-03 20:49:36 UTC  DONE  all conditions hold
2026-12-03 20:51:50 UTC  DONE  all conditions hold
```
