# How the run worked: Q156x7_03_156-7_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_03_156-7_022

Page: cote 156-7, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 12:01:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 12 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 6 |
| SKELETON | 5 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 28 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 21 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:53:23 UTC  PLACES  places=40 pictures=4 his=0 placed_by_map=45
2026-12-03 11:54:45 UTC  CROP  P01 P01_c01.jpg scan_box=229,91,565,175 size=700x175
2026-12-03 11:54:45 UTC  CROP  P02 P02_c01.jpg scan_box=867,92,977,158 size=700x420
2026-12-03 11:54:45 UTC  CROP  P02 P02_c02.jpg scan_box=986,88,1253,158 size=700x184
2026-12-03 11:54:46 UTC  CROP  P03 P03_c01.jpg scan_box=1469,63,1545,153 size=591x700
2026-12-03 11:54:46 UTC  CROP  P07 P07_c01.jpg scan_box=244,289,442,379 size=700x318
2026-12-03 11:54:46 UTC  CROP  P08 P08_c01.jpg scan_box=614,264,847,356 size=700x276
2026-12-03 11:54:46 UTC  CROP  P09 P09_c01.jpg scan_box=965,260,1079,336 size=700x467
2026-12-03 11:54:46 UTC  CROP  P10 P10_c01.jpg scan_box=1321,267,1406,384 size=509x700
2026-12-03 11:54:46 UTC  CROP  P11 P11_c01.jpg scan_box=260,374,429,462 size=700x364
2026-12-03 11:54:46 UTC  CROP  P12 P12_c01.jpg scan_box=1115,340,1243,425 size=700x465
2026-12-03 11:54:47 UTC  CROP  P13 P13_c01.jpg scan_box=842,520,995,593 size=700x334
2026-12-03 11:54:47 UTC  CROP  P15 P15_c01.jpg scan_box=258,628,372,693 size=700x399
2026-12-03 11:54:47 UTC  CROP  P16 P16_c01.jpg scan_box=347,694,446,779 size=700x601
2026-12-03 11:54:47 UTC  CROP  P17 P17_c01.jpg scan_box=623,699,688,750 size=700x549
2026-12-03 11:54:47 UTC  CROP  P18 P18_c01.jpg scan_box=780,682,836,739 size=688x700
2026-12-03 11:54:47 UTC  CROP  P19 P19_c01.jpg scan_box=1088,674,1136,727 size=634x700
2026-12-03 11:54:47 UTC  CROP  P20 P20_c01.jpg scan_box=1312,655,1446,736 size=700x423
2026-12-03 11:54:48 UTC  CROP  P22 P22_c01.jpg scan_box=236,692,347,783 size=700x574
2026-12-03 11:54:48 UTC  CROP  P25 P25_c01.jpg scan_box=425,823,688,903 size=700x213
2026-12-03 11:54:48 UTC  CROP  P25 P25_c02.jpg scan_box=963,784,1210,882 size=700x278
2026-12-03 11:54:48 UTC  CROP  P25 P25_c03.jpg scan_box=1446,751,1599,846 size=700x435
2026-12-03 11:55:33 UTC  CROP  P26 P26_c01.jpg scan_box=579,1078,734,1161 size=700x375
2026-12-03 11:55:33 UTC  CROP  P27 P27_c01.jpg scan_box=812,1060,1027,1155 size=700x309
2026-12-03 11:55:34 UTC  CROP  P28 P28_c01.jpg scan_box=283,1184,347,1284 size=448x700
2026-12-03 11:55:34 UTC  CROP  P29 P29_c01.jpg scan_box=887,1134,1134,1224 size=700x255
2026-12-03 11:55:34 UTC  CROP  P30 P30_c01.jpg scan_box=1318,1122,1571,1201 size=700x219
2026-12-03 11:55:34 UTC  CROP  P31 P31_c01.jpg scan_box=420,1262,601,1359 size=700x375
2026-12-03 11:55:34 UTC  CROP  P31 P31_c02.jpg scan_box=1216,1191,1568,1304 size=700x225
2026-12-03 11:55:34 UTC  CROP  P32 P32_c01.jpg scan_box=581,1341,1077,1439 size=700x138
2026-12-03 11:55:34 UTC  CROP  P34 P34_c01.jpg scan_box=1376,1328,1600,1420 size=700x288
2026-12-03 11:55:35 UTC  CROP  P35 P35_c01.jpg scan_box=904,1450,1091,1546 size=700x359
2026-12-03 11:55:35 UTC  CROP  P40 P40_c01.jpg scan_box=274,1664,993,1789 size=700x122
2026-12-03 11:55:35 UTC  CROP  P41 P41_c01.jpg scan_box=630,1740,1128,1877 size=700x193
2026-12-03 11:55:35 UTC  CROP  P42 P42_c01.jpg scan_box=551,1961,725,2069 size=700x434
2026-12-03 11:55:35 UTC  CROP  P44 P44_c01.jpg scan_box=291,2127,659,2198 size=700x135 on=G04
2026-12-03 11:55:35 UTC  CROP  P45 P45_c01.jpg scan_box=1015,2079,1128,2148 size=700x427 on=G04
2026-12-03 11:55:35 UTC  CROP  P46 P46_c01.jpg scan_box=435,2184,633,2265 size=700x286
2026-12-03 11:55:36 UTC  CROP  P25 P25_c04.jpg scan_box=422,819,521,894 size=700x530
2026-12-03 11:56:14 UTC  CROP  P31 P31_c03.jpg scan_box=718,1221,1209,1328 size=700x153
2026-12-03 11:56:15 UTC  CROP  P44 P44_c02.jpg scan_box=577,2123,662,2174 size=700x420 on=G04
2026-12-03 11:56:15 UTC  CROP  P25 P25_c05.jpg scan_box=614,830,686,895 size=700x632
2026-12-03 11:56:15 UTC  CROP  P35 P35_c02.jpg scan_box=569,1487,759,1557 size=700x258
2026-12-03 11:56:15 UTC  CROP  P24 P24_c01.jpg scan_box=283,798,537,871 size=700x201
2026-12-03 11:57:07 UTC  READINGS  places=40 letters=75 seen_sha256=67ddadba7412fd6df4cd3813c7407ccc2a9027b92db601a1bb5e31844b81dcd0
2026-12-03 11:58:34 UTC  CROP  P03 P03_c02.jpg scan_box=1368,78,1487,165 size=700x512
2026-12-03 11:58:34 UTC  CROP  P23 P23_c01.jpg scan_box=240,695,335,772 size=700x567
2026-12-03 11:58:35 UTC  CROP  P40 P40_c02.jpg scan_box=1390,1648,1565,1732 size=700x336
2026-12-03 12:01:00 UTC  APPLY  places=40 changed=14 page_sha256=5d3524554de926e8a77bc5aef29d337eab06138dcf47beb23934f6c78c16f3fb answers_sha256=453187258124f54c16537447e9303bc45e8e82bf9a8218c4bafc7d137051e01d unknown_commands=0
2026-12-03 12:01:00 UTC  DONE  all conditions hold
```
