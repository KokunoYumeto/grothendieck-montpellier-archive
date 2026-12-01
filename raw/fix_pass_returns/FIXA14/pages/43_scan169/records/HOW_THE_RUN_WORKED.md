# How the run worked: FIXA14_43_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_169

Page: cote 43, scan 169. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:55:59 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=19
2026-12-01 10:56:27 UTC  CROP  P01 P01_c01.jpg scan_box=1319,453,1620,524 size=700x165
2026-12-01 10:56:27 UTC  CROP  P02 P02_c01.jpg scan_box=826,538,1160,612 size=700x155
2026-12-01 10:56:27 UTC  CROP  P03 P03_c01.jpg scan_box=363,653,742,725 size=700x133
2026-12-01 10:56:28 UTC  CROP  P04 P04_c01.jpg scan_box=367,942,606,1051 size=700x319
2026-12-01 10:56:28 UTC  CROP  P04 P04_c02.jpg scan_box=612,951,886,1043 size=700x235
2026-12-01 10:56:28 UTC  CROP  P06 P06_c01.jpg scan_box=1021,1142,1107,1211 size=700x562
2026-12-01 10:56:29 UTC  CROP  P07 P07_c01.jpg scan_box=1426,1137,1590,1205 size=700x290
2026-12-01 10:56:29 UTC  CROP  P08 P08_c01.jpg scan_box=1329,1352,1529,1421 size=700x242
2026-12-01 10:56:42 UTC  CROP  P05 P05_c01.jpg scan_box=998,1063,1148,1123 size=700x280
2026-12-01 10:56:43 UTC  CROP  P09 P09_c01.jpg scan_box=1232,1431,1585,1506 size=700x149
2026-12-01 10:56:43 UTC  CROP  P11 P11_c01.jpg scan_box=1209,1694,1297,1762 size=700x541
2026-12-01 10:56:43 UTC  CROP  P12 P12_c01.jpg scan_box=1175,1602,1676,1744 size=700x198 on=page.jpg
2026-12-01 10:56:44 UTC  CROP  P13 P13_c01.jpg scan_box=628,1769,820,1880 size=700x405
2026-12-01 10:56:44 UTC  CROP  P13 P13_c02.jpg scan_box=973,1769,1266,1880 size=700x265
2026-12-01 10:56:44 UTC  CROP  P13 P13_c03.jpg scan_box=1261,1764,1462,1859 size=700x331
2026-12-01 10:56:45 UTC  CROP  P14 P14_c01.jpg scan_box=600,1888,811,1977 size=700x295
2026-12-01 10:56:56 UTC  CROP  P15 P15_c01.jpg scan_box=869,1876,1121,1965 size=700x247
2026-12-01 10:56:56 UTC  CROP  P16 P16_c01.jpg scan_box=1120,1877,1359,1959 size=700x240
2026-12-01 10:56:57 UTC  CROP  P17 P17_c01.jpg scan_box=1389,1864,1620,1938 size=700x224
2026-12-01 10:56:57 UTC  CROP  P18 P18_c01.jpg scan_box=940,1966,1138,2038 size=700x255
2026-12-01 10:56:57 UTC  CROP  P19 P19_c01.jpg scan_box=1035,2043,1323,2102 size=700x143
2026-12-01 10:56:58 UTC  CROP  P19 P19_c02.jpg scan_box=1323,2038,1627,2106 size=700x157
2026-12-01 10:56:58 UTC  CROP  P20 P20_c01.jpg scan_box=1171,1587,1676,1698 size=700x154 on=page.jpg
2026-12-01 10:56:59 UTC  CROP  P21 P21_c01.jpg scan_box=22,1633,447,2114 size=619x700 on=page.jpg
2026-12-01 10:57:17 UTC  CROP  P07 P07_c02.jpg scan_box=363,1223,589,1314 size=700x282
2026-12-01 10:57:17 UTC  CROP  P16 P16_c02.jpg scan_box=1210,1877,1342,1945 size=700x361
2026-12-01 10:57:17 UTC  CROP  P10 P10_c01.jpg scan_box=380,1556,560,1641 size=700x331
2026-12-01 10:57:44 UTC  READINGS  places=21 letters=39 seen_sha256=e1b03872ba4e280afdcc013314ff6356c58c74821152b4efe16db28b71e4be2f
2026-12-01 10:58:02 UTC  CROP  P09 P09_c02.jpg scan_box=1339,1450,1485,1517 size=700x321
2026-12-01 10:58:02 UTC  CROP  P05 P05_c02.jpg scan_box=1004,1068,1163,1132 size=700x282
2026-12-01 10:58:02 UTC  CROP  P16 P16_c03.jpg scan_box=1130,1879,1360,1957 size=700x237 on=G04
2026-12-01 10:58:58 UTC  APPLY  places=21 changed=12 page_sha256=e6d94a3bb8efde172680a667dcdb57164a64fa102310bd8128846c6245a4f019 answers_sha256=98ad873070db723becf85764c5bea4d83da2aafbe14cc31e50bf2c464d189257 unknown_commands=0
2026-12-01 10:58:58 UTC  DONE  all conditions hold
2026-12-01 11:19:21 UTC  DONE  all conditions hold
```
