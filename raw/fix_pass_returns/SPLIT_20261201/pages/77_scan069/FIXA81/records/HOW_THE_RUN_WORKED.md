# How the run worked: FIXA81_77_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA81_77_069

Page: cote 77, scan 69. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:12:33 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=18
2026-12-01 15:12:52 UTC  CROP  P01 P01_c01.jpg scan_box=664,82,833,226 size=700x596
2026-12-01 15:12:52 UTC  CROP  P01 P01_c02.jpg scan_box=861,68,1300,217 size=700x238
2026-12-01 15:12:52 UTC  CROP  P02 P02_c01.jpg scan_box=1299,430,1610,509 size=700x178
2026-12-01 15:12:52 UTC  CROP  P03 P03_c01.jpg scan_box=1346,532,1491,598 size=700x319
2026-12-01 15:12:52 UTC  CROP  P04 P04_c01.jpg scan_box=188,591,774,671 size=700x96
2026-12-01 15:12:52 UTC  CROP  P05 P05_c01.jpg scan_box=811,721,1069,781 size=700x163
2026-12-01 15:12:52 UTC  CROP  P07 P07_c01.jpg scan_box=567,854,817,975 size=700x339
2026-12-01 15:12:52 UTC  CROP  P07 P07_c02.jpg scan_box=833,802,1100,995 size=700x506
2026-12-01 15:12:52 UTC  CROP  P07 P07_c03.jpg scan_box=1096,848,1377,1001 size=700x381
2026-12-01 15:12:52 UTC  CROP  P08 P08_c01.jpg scan_box=597,1023,964,1101 size=700x149
2026-12-01 15:12:52 UTC  CROP  P09 P09_c01.jpg scan_box=1002,1030,1221,1117 size=700x278
2026-12-01 15:12:53 UTC  CROP  P10 P10_c01.jpg scan_box=1229,1000,1432,1095 size=700x328
2026-12-01 15:12:53 UTC  CROP  P11 P11_c01.jpg scan_box=420,1121,570,1202 size=700x378
2026-12-01 15:12:53 UTC  CROP  P12 P12_c01.jpg scan_box=1365,1087,1544,1185 size=700x383
2026-12-01 15:12:53 UTC  CROP  P14 P14_c01.jpg scan_box=1023,1314,1206,1413 size=700x379
2026-12-01 15:12:53 UTC  CROP  P15 P15_c01.jpg scan_box=510,1410,1097,1520 size=700x131
2026-12-01 15:12:53 UTC  CROP  P16 P16_c01.jpg scan_box=1266,1499,1509,1598 size=700x285
2026-12-01 15:12:53 UTC  CROP  P17 P17_c01.jpg scan_box=570,1604,1005,1701 size=700x156
2026-12-01 15:12:53 UTC  CROP  P19 P19_c01.jpg scan_box=730,1752,1044,1835 size=700x185
2026-12-01 15:12:53 UTC  CROP  P20 P20_c01.jpg scan_box=243,1871,503,2003 size=700x355
2026-12-01 15:12:53 UTC  CROP  P20 P20_c02.jpg scan_box=496,1854,759,1998 size=700x383
2026-12-01 15:12:53 UTC  CROP  P20 P20_c03.jpg scan_box=807,1860,1148,2085 size=700x462
2026-12-01 15:12:53 UTC  CROP  P20 P20_c04.jpg scan_box=1070,1842,1367,2025 size=700x431
2026-12-01 15:12:53 UTC  CROP  P20 P20_c05.jpg scan_box=1373,1860,1613,2041 size=700x528
2026-12-01 15:12:54 UTC  CROP  P21 P21_c01.jpg scan_box=311,2148,407,2241 size=700x678
2026-12-01 15:13:24 UTC  CROP  P01 P01_c03.jpg scan_box=935,145,1124,217 size=700x267
2026-12-01 15:13:24 UTC  CROP  P07 P07_c04.jpg scan_box=1115,931,1328,1003 size=700x237
2026-12-01 15:13:24 UTC  CROP  P11 P11_c02.jpg scan_box=482,1134,579,1196 size=700x447
2026-12-01 15:13:24 UTC  CROP  P08 P08_c02.jpg scan_box=826,1037,955,1089 size=700x282
2026-12-01 15:13:24 UTC  CROP  P14 P14_c02.jpg scan_box=746,1306,1208,1413 size=700x162
2026-12-01 15:13:24 UTC  CROP  P20 P20_c06.jpg scan_box=1403,1959,1575,2032 size=700x297
2026-12-01 15:13:26 UTC  READINGS  places=18 letters=32 seen_sha256=0f3890c03c306ff01c2021786c23b3f01cdab45e8ebfa253ccfa9ca58e7e3770
2026-12-01 15:13:43 UTC  CROP  P12 P12_c02.jpg scan_box=1362,1068,1550,1199 size=700x488
2026-12-01 15:13:43 UTC  CROP  P01 P01_c04.jpg scan_box=856,86,911,155 size=558x700
2026-12-01 15:13:43 UTC  CROP  P04 P04_c02.jpg scan_box=600,584,774,671 size=700x350
2026-12-01 15:13:43 UTC  CROP  P20 P20_c07.jpg scan_box=1494,1881,1598,1966 size=700x572
2026-12-01 15:13:43 UTC  CROP  P16 P16_c02.jpg scan_box=1366,1488,1489,1598 size=700x626
2026-12-01 15:14:41 UTC  APPLY  places=18 changed=8 page_sha256=8ff349e685cf9d8206177ee5f63158ccf30aa8b771c1ad3f41ae91e5827a98ee answers_sha256=be516274e5b1c1d37dfa841235336819740a7b9eadd3067f02e49ccaf5b1d3c7 unknown_commands=0
2026-12-01 15:15:18 UTC  DONE  all conditions hold
2026-12-01 15:44:43 UTC  DONE  all conditions hold
```
