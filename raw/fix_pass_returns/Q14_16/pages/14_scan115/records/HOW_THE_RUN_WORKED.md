# How the run worked: Q14_16_14_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_16_14_115

Page: cote 14, scan 115. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 26 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:29:46 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=18
2026-12-03 08:30:56 UTC  CROP  P01 P01_c01.jpg scan_box=189,85,539,139 size=700x108
2026-12-03 08:30:57 UTC  CROP  P02 P02_c01.jpg scan_box=201,227,270,302 size=644x700
2026-12-03 08:30:57 UTC  CROP  P03 P03_c01.jpg scan_box=355,302,687,382 size=700x169
2026-12-03 08:30:57 UTC  CROP  P04 P04_c01.jpg scan_box=204,398,285,477 size=700x683
2026-12-03 08:30:57 UTC  CROP  P05 P05_c01.jpg scan_box=357,404,738,561 size=700x288
2026-12-03 08:30:57 UTC  CROP  P05 P05_c02.jpg scan_box=383,583,738,716 size=700x262 on=G02
2026-12-03 08:30:58 UTC  CROP  P06 P06_c01.jpg scan_box=453,737,696,860 size=700x354
2026-12-03 08:30:58 UTC  CROP  P06 P06_c02.jpg scan_box=482,860,720,938 size=700x229
2026-12-03 08:30:58 UTC  CROP  P07 P07_c01.jpg scan_box=939,830,1183,916 size=700x247
2026-12-03 08:30:58 UTC  CROP  P09 P09_c01.jpg scan_box=401,1002,791,1087 size=700x153
2026-12-03 08:30:58 UTC  CROP  P09 P09_c02.jpg scan_box=431,1130,840,1216 size=700x147
2026-12-03 08:30:58 UTC  CROP  P10 P10_c01.jpg scan_box=954,1081,1181,1148 size=700x207
2026-12-03 08:30:59 UTC  CROP  P11 P11_c01.jpg scan_box=408,1219,654,1303 size=700x239
2026-12-03 08:30:59 UTC  CROP  P12 P12_c01.jpg scan_box=221,1395,299,1473 size=700x700 on=G04
2026-12-03 08:30:59 UTC  CROP  P13 P13_c01.jpg scan_box=406,1388,777,1523 size=700x255
2026-12-03 08:30:59 UTC  CROP  P13 P13_c02.jpg scan_box=411,1529,798,1620 size=700x165
2026-12-03 08:30:59 UTC  CROP  P14 P14_c01.jpg scan_box=221,1675,304,1761 size=676x700 on=G05
2026-12-03 08:31:00 UTC  CROP  P15 P15_c01.jpg scan_box=431,1672,854,1740 size=700x113
2026-12-03 08:31:00 UTC  CROP  P15 P15_c02.jpg scan_box=441,1760,882,1844 size=700x133
2026-12-03 08:31:25 UTC  CROP  P16 P16_c01.jpg scan_box=226,1886,313,1968 size=700x660
2026-12-03 08:31:25 UTC  CROP  P17 P17_c01.jpg scan_box=460,1859,826,1957 size=700x187
2026-12-03 08:31:25 UTC  CROP  P18 P18_c01.jpg scan_box=473,1956,548,2021 size=700x607
2026-12-03 08:31:25 UTC  CROP  P19 P19_c01.jpg scan_box=526,1955,603,2022 size=700x609
2026-12-03 08:31:25 UTC  CROP  P20 P20_c01.jpg scan_box=535,1943,668,2005 size=700x326
2026-12-03 08:31:26 UTC  CROP  P21 P21_c01.jpg scan_box=591,1933,691,2014 size=700x567
2026-12-03 08:31:26 UTC  CROP  P22 P22_c01.jpg scan_box=667,1942,743,2015 size=700x672
2026-12-03 08:31:26 UTC  CROP  P23 P23_c01.jpg scan_box=739,1943,817,2014 size=700x637
2026-12-03 08:31:26 UTC  CROP  P24 P24_c01.jpg scan_box=860,1901,1068,2005 size=700x350
2026-12-03 08:31:26 UTC  CROP  P25 P25_c01.jpg scan_box=1274,1929,1499,2003 size=700x230
2026-12-03 08:31:26 UTC  CROP  P26 P26_c01.jpg scan_box=1481,1820,1631,1946 size=700x588
2026-12-03 08:31:27 UTC  CROP  P27 P27_c01.jpg scan_box=1300,381,1649,580 size=700x399 on=G01
2026-12-03 08:31:27 UTC  CROP  P28 P28_c01.jpg scan_box=1297,1160,1663,1307 size=700x281 on=G03
2026-12-03 08:31:27 UTC  CROP  P29 P29_c01.jpg scan_box=1300,1619,1627,1751 size=700x283 on=G05
2026-12-03 08:31:27 UTC  CROP  P31 P31_c01.jpg scan_box=905,2003,1326,2109 size=700x176 on=G05
2026-12-03 08:32:28 UTC  READINGS  places=30 letters=60 seen_sha256=f5eb58b2f5b0fb8a524b26a7d804bb60f17e2d87677f496160892e21f66fe136
2026-12-03 08:33:27 UTC  CROP  P31 P31_c02.jpg scan_box=1497,1820,1628,1879 size=700x315 on=G05
2026-12-03 08:33:27 UTC  CROP  P26 P26_c02.jpg scan_box=1503,1795,1668,1951 size=700x662 on=page.jpg
2026-12-03 08:33:27 UTC  CROP  P03 P03_c02.jpg scan_box=464,233,549,285 size=700x428
2026-12-03 08:33:27 UTC  CROP  P13 P13_c03.jpg scan_box=728,1528,795,1590 size=700x648
2026-12-03 08:33:28 UTC  CROP  X01 X01_c01.jpg scan_box=1098,1850,1289,1924 size=700x271 on=G05
2026-12-03 08:35:50 UTC  APPLY  places=30 changed=15 page_sha256=492592fe998d93dcf5b329452d075df397f99bcba68a4f19ff33e3da8096b99e answers_sha256=6152bf20a21b9e6d0caff3274411f8c2f1552b47a5f948debc5cc542ddfaf2c2 unknown_commands=0
2026-12-03 08:35:50 UTC  DONE  all conditions hold
2026-12-03 08:47:09 UTC  DONE  all conditions hold
```
