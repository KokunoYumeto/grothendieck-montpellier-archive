# How the run worked: FIXS16_34_133

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS16_34_133

Page: cote 34, scan 133. Written by tools/done.py from out/progress.log, 2026-12-01 15:26:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| PLAIN | 7 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:53:03 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=0
2026-12-01 10:54:24 UTC  CROP  P01 P01_c01.jpg scan_box=309,15,826,211 size=700x265 on=page.jpg
2026-12-01 10:54:24 UTC  CROP  P01 P01_c02.jpg scan_box=321,273,766,389 size=700x182
2026-12-01 10:54:25 UTC  CROP  P02 P02_c01.jpg scan_box=627,523,949,621 size=700x213
2026-12-01 10:54:25 UTC  CROP  P03 P03_c01.jpg scan_box=561,625,642,696 size=700x614
2026-12-01 10:54:26 UTC  CROP  P04 P04_c01.jpg scan_box=625,694,1082,808 size=700x175
2026-12-01 10:54:26 UTC  CROP  P04 P04_c02.jpg scan_box=1176,691,1655,794 size=700x151
2026-12-01 10:54:27 UTC  CROP  P05 P05_c01.jpg scan_box=511,893,909,980 size=700x153
2026-12-01 10:54:28 UTC  CROP  P05 P05_c02.jpg scan_box=996,893,1412,1011 size=700x199
2026-12-01 10:54:28 UTC  CROP  P06 P06_c01.jpg scan_box=538,988,797,1083 size=700x257
2026-12-01 10:54:28 UTC  CROP  P07 P07_c01.jpg scan_box=826,991,1070,1116 size=700x359
2026-12-01 10:54:29 UTC  CROP  P08 P08_c01.jpg scan_box=1392,988,1659,1070 size=700x215
2026-12-01 10:54:29 UTC  CROP  P09 P09_c01.jpg scan_box=730,1104,828,1180 size=700x543
2026-12-01 10:54:30 UTC  CROP  P10 P10_c01.jpg scan_box=1337,1052,1673,1130 size=700x162
2026-12-01 10:54:30 UTC  CROP  P11 P11_c01.jpg scan_box=910,1169,1269,1270 size=700x197
2026-12-01 10:54:30 UTC  CROP  P12 P12_c01.jpg scan_box=561,1272,758,1376 size=700x370
2026-12-01 10:54:31 UTC  CROP  P13 P13_c01.jpg scan_box=496,1447,583,1519 size=700x579
2026-12-01 10:54:31 UTC  CROP  P14 P14_c01.jpg scan_box=609,1408,1060,1510 size=700x158
2026-12-01 10:54:32 UTC  CROP  P14 P14_c02.jpg scan_box=1073,1402,1494,1495 size=700x155
2026-12-01 10:54:32 UTC  CROP  P15 P15_c01.jpg scan_box=647,1533,780,1627 size=700x495
2026-12-01 10:54:33 UTC  CROP  P16 P16_c01.jpg scan_box=1207,1477,1454,1577 size=700x283
2026-12-01 10:54:33 UTC  CROP  P17 P17_c01.jpg scan_box=1560,1482,1636,1562 size=665x700
2026-12-01 10:54:34 UTC  CROP  P18 P18_c01.jpg scan_box=1017,1609,1169,1696 size=700x401
2026-12-01 10:54:34 UTC  CROP  P19 P19_c01.jpg scan_box=1405,1582,1536,1643 size=700x326
2026-12-01 10:54:35 UTC  CROP  P20 P20_c01.jpg scan_box=1278,1669,1548,1772 size=700x267
2026-12-01 10:54:35 UTC  CROP  P21 P21_c01.jpg scan_box=1177,1764,1369,1839 size=700x273
2026-12-01 10:54:36 UTC  CROP  P22 P22_c01.jpg scan_box=490,1875,712,1986 size=700x350
2026-12-01 10:55:09 UTC  CROP  P04 P04_c03.jpg scan_box=862,718,968,790 size=700x475
2026-12-01 10:55:09 UTC  CROP  P05 P05_c03.jpg scan_box=413,898,646,988 size=700x270
2026-12-01 10:55:09 UTC  CROP  P14 P14_c03.jpg scan_box=836,1406,947,1508 size=700x643
2026-12-01 10:55:10 UTC  CROP  P16 P16_c02.jpg scan_box=1199,1478,1316,1562 size=700x503
2026-12-01 10:55:10 UTC  CROP  P13 P13_c02.jpg scan_box=498,1447,601,1513 size=700x449
2026-12-01 10:55:36 UTC  READINGS  places=22 letters=36 seen_sha256=54731a22237d2d16c0cb2fb31b9fa9573480b8594fd329ff3585072bcecbe892
2026-12-01 10:55:59 UTC  CROP  P01 P01_c03.jpg scan_box=309,137,830,341 size=700x274 on=page.jpg
2026-12-01 10:56:00 UTC  CROP  P13 P13_c03.jpg scan_box=282,1385,627,1455 size=700x142
2026-12-01 10:56:01 UTC  CROP  P16 P16_c03.jpg scan_box=275,1692,394,1781 size=700x524
2026-12-01 10:57:05 UTC  APPLY  places=22 changed=8 page_sha256=564a1cf4a8e29876d4d04243c784fe8724fafdf062e953654a2e99e356c6d0eb answers_sha256=65f4066f04a097f912116a6086694eb1eb04f44a903a64665a293acc3760878c unknown_commands=0
2026-12-01 10:57:24 UTC  DONE  all conditions hold
2026-12-01 15:23:49 UTC  DONE  all conditions hold
2026-12-01 15:26:08 UTC  DONE  all conditions hold
```
