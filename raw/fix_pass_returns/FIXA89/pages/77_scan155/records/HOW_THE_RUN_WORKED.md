# How the run worked: FIXA89_77_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA89_77_155

Page: cote 77, scan 155. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 53 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:52:57 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=0
2026-12-01 10:54:02 UTC  CROP  P01 P01_c01.jpg scan_box=614,154,774,242 size=700x385
2026-12-01 10:54:02 UTC  CROP  P01 P01_c02.jpg scan_box=903,153,1097,247 size=700x339
2026-12-01 10:54:02 UTC  CROP  P01 P01_c03.jpg scan_box=1104,146,1269,225 size=700x335
2026-12-01 10:54:02 UTC  CROP  P01 P01_c04.jpg scan_box=1285,165,1401,241 size=700x459
2026-12-01 10:54:02 UTC  CROP  P01 P01_c05.jpg scan_box=917,303,1142,420 size=700x364 on=page.jpg
2026-12-01 10:54:02 UTC  CROP  P02 P02_c01.jpg scan_box=589,435,846,548 size=700x308 on=page.jpg
2026-12-01 10:54:02 UTC  CROP  P02 P02_c02.jpg scan_box=845,439,1038,544 size=700x381 on=page.jpg
2026-12-01 10:54:02 UTC  CROP  P02 P02_c03.jpg scan_box=985,443,1214,560 size=700x358 on=page.jpg
2026-12-01 10:54:02 UTC  CROP  P03 P03_c01.jpg scan_box=673,650,972,763 size=700x265 on=G03
2026-12-01 10:54:02 UTC  CROP  P03 P03_c02.jpg scan_box=962,650,1378,742 size=700x155 on=G03
2026-12-01 10:54:02 UTC  CROP  P03 P03_c03.jpg scan_box=314,777,747,885 size=700x175 on=G03
2026-12-01 10:54:02 UTC  CROP  P03 P03_c04.jpg scan_box=721,769,1125,889 size=700x208 on=G03
2026-12-01 10:54:02 UTC  CROP  P03 P03_c05.jpg scan_box=1160,777,1398,885 size=700x318 on=G03
2026-12-01 10:54:02 UTC  CROP  P03 P03_c06.jpg scan_box=268,879,565,1004 size=700x295 on=page.jpg
2026-12-01 10:54:34 UTC  CROP  P04 P04_c01.jpg scan_box=456,967,821,1084 size=700x224 on=page.jpg
2026-12-01 10:54:34 UTC  CROP  P04 P04_c02.jpg scan_box=829,979,1154,1088 size=700x235 on=page.jpg
2026-12-01 10:54:34 UTC  CROP  P04 P04_c03.jpg scan_box=1146,951,1322,1096 size=700x577 on=page.jpg
2026-12-01 10:54:34 UTC  CROP  P04 P04_c04.jpg scan_box=1306,943,1527,1100 size=700x497 on=page.jpg
2026-12-01 10:54:34 UTC  CROP  P04 P04_c05.jpg scan_box=1490,943,1675,1092 size=700x564 on=page.jpg
2026-12-01 10:54:34 UTC  CROP  P04 P04_c06.jpg scan_box=635,1140,847,1247 size=700x353 on=G04
2026-12-01 10:54:34 UTC  CROP  P04 P04_c07.jpg scan_box=973,1148,1128,1253 size=700x474 on=G04
2026-12-01 10:54:34 UTC  CROP  P04 P04_c08.jpg scan_box=1188,1157,1421,1269 size=700x336 on=G04
2026-12-01 10:54:34 UTC  CROP  P04 P04_c09.jpg scan_box=1447,1152,1667,1256 size=700x331 on=G04
2026-12-01 10:54:34 UTC  CROP  P04 P04_c10.jpg scan_box=686,1066,750,1157 size=492x700 on=G04
2026-12-01 10:54:34 UTC  CROP  P05 P05_c01.jpg scan_box=481,1295,703,1376 size=700x255 on=G05
2026-12-01 10:54:34 UTC  CROP  P06 P06_c01.jpg scan_box=282,1389,531,1480 size=700x256
2026-12-01 10:54:34 UTC  CROP  P06 P06_c02.jpg scan_box=581,1387,756,1495 size=700x432
2026-12-01 10:54:34 UTC  CROP  P07 P07_c01.jpg scan_box=958,1402,1149,1501 size=700x363
2026-12-01 10:54:34 UTC  CROP  P07 P07_c02.jpg scan_box=1191,1411,1370,1503 size=700x360
2026-12-01 10:54:35 UTC  CROP  P08 P08_c01.jpg scan_box=1411,1402,1566,1494 size=700x415
2026-12-01 10:55:00 UTC  CROP  P09 P09_c01.jpg scan_box=284,1467,878,1631 size=700x193 on=page.jpg
2026-12-01 10:55:00 UTC  CROP  P09 P09_c02.jpg scan_box=865,1463,1495,1627 size=700x182 on=page.jpg
2026-12-01 10:55:00 UTC  CROP  P09 P09_c03.jpg scan_box=260,1603,850,1715 size=700x133 on=page.jpg
2026-12-01 10:55:00 UTC  CROP  P09 P09_c04.jpg scan_box=833,1587,1507,1711 size=700x129 on=page.jpg
2026-12-01 10:55:00 UTC  CROP  P10 P10_c01.jpg scan_box=264,1655,846,1803 size=700x178 on=page.jpg
2026-12-01 10:55:00 UTC  CROP  P10 P10_c02.jpg scan_box=833,1655,1451,1799 size=700x163 on=page.jpg
2026-12-01 10:55:00 UTC  CROP  P10 P10_c03.jpg scan_box=900,1745,1083,1807 size=700x237 on=G06
2026-12-01 10:55:00 UTC  CROP  P11 P11_c01.jpg scan_box=281,2031,474,2112 size=700x294
2026-12-01 10:55:00 UTC  CROP  P12 P12_c01.jpg scan_box=967,2017,1097,2101 size=700x452
2026-12-01 10:55:00 UTC  CROP  P12 P12_c02.jpg scan_box=1101,2023,1298,2110 size=700x309
2026-12-01 10:55:00 UTC  CROP  P13 P13_c01.jpg scan_box=518,2118,814,2189 size=700x168
2026-12-01 10:55:00 UTC  CROP  P14 P14_c01.jpg scan_box=1053,2130,1173,2181 size=700x298
2026-12-01 10:55:00 UTC  CROP  P15 P15_c01.jpg scan_box=1178,2121,1251,2194 size=700x700
2026-12-01 10:55:00 UTC  CROP  P16 P16_c01.jpg scan_box=314,2205,499,2292 size=700x329
2026-12-01 10:55:00 UTC  CROP  P17 P17_c01.jpg scan_box=1041,2188,1153,2283 size=700x594
2026-12-01 10:55:00 UTC  CROP  P17 P17_c02.jpg scan_box=1138,2201,1314,2281 size=700x318
2026-12-01 10:55:00 UTC  CROP  P18 P18_c01.jpg scan_box=1182,2277,1319,2351 size=700x378
2026-12-01 10:55:00 UTC  CROP  P19 P19_c01.jpg scan_box=1338,2283,1590,2358 size=700x208
2026-12-01 10:55:30 UTC  CROP  P03 P03_c07.jpg scan_box=548,631,1146,776 size=700x170 on=page.jpg
2026-12-01 10:55:30 UTC  CROP  P03 P03_c08.jpg scan_box=1069,615,1555,760 size=700x209 on=page.jpg
2026-12-01 10:55:30 UTC  CROP  P09 P09_c05.jpg scan_box=1406,1583,1623,1719 size=700x439 on=page.jpg
2026-12-01 10:55:30 UTC  CROP  P10 P10_c04.jpg scan_box=1150,1655,1334,1747 size=700x350 on=page.jpg
2026-12-01 10:55:30 UTC  CROP  P19 P19_c02.jpg scan_box=1494,2247,1671,2331 size=700x332 on=page.jpg
2026-12-01 10:56:28 UTC  READINGS  places=19 letters=32 seen_sha256=d1d8587c1e3b5d55fe06d32e67bbf0b7618004d5a91cd25757f71a3eca2985bb
2026-12-01 10:56:47 UTC  CROP  P03 P03_c09.jpg scan_box=833,623,1451,744 size=700x137 on=page.jpg
2026-12-01 10:56:47 UTC  CROP  P09 P09_c06.jpg scan_box=717,1487,1226,1567 size=700x110 on=page.jpg
2026-12-01 10:56:47 UTC  CROP  P10 P10_c05.jpg scan_box=1090,1670,1317,1744 size=700x228
2026-12-01 10:56:47 UTC  CROP  P18 P18_c02.jpg scan_box=1177,2269,1365,2355 size=700x320
2026-12-01 10:58:02 UTC  APPLY  places=19 changed=9 page_sha256=430eb76696dc9fece4cbd7ffecbd32e7f67a423baf71677406e32b80a1f63fdb answers_sha256=8204d9f8dc560e93ae4b3dc64ffabda9054536d3df826d39f7e60087f440926f unknown_commands=0
2026-12-01 10:58:58 UTC  DONE  all conditions hold
```
