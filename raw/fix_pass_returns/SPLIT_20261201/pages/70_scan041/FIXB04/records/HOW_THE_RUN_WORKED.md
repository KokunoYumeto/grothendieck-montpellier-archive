# How the run worked: FIXB04_70_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB04_70_041

Page: cote 70, scan 41. Written by tools/done.py from out/progress.log, 2026-12-01 15:49:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:16:41 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=22
2026-12-01 15:16:59 UTC  CROP  P01 P01_c01.jpg scan_box=836,45,1053,178 size=700x429
2026-12-01 15:17:02 UTC  CROP  P01 P01_c02.jpg scan_box=1074,49,1526,167 size=700x183
2026-12-01 15:17:03 UTC  CROP  P02 P02_c01.jpg scan_box=813,167,1355,295 size=700x165
2026-12-01 15:17:05 UTC  CROP  P02 P02_c02.jpg scan_box=1364,173,1687,311 size=700x299
2026-12-01 15:17:07 UTC  CROP  P04 P04_c01.jpg scan_box=1098,274,1267,386 size=700x464
2026-12-01 15:17:10 UTC  CROP  P06 P06_c01.jpg scan_box=967,468,1075,577 size=694x700
2026-12-01 15:17:13 UTC  CROP  P08 P08_c01.jpg scan_box=983,580,1268,711 size=700x322
2026-12-01 15:17:15 UTC  CROP  P10 P10_c01.jpg scan_box=1339,587,1675,703 size=700x242
2026-12-01 15:17:18 UTC  CROP  P11 P11_c01.jpg scan_box=1258,709,1621,822 size=700x218
2026-12-01 15:17:19 UTC  CROP  P13 P13_c01.jpg scan_box=378,956,521,1046 size=700x441
2026-12-01 15:17:20 UTC  CROP  P15 P15_c01.jpg scan_box=626,1055,736,1175 size=642x700
2026-12-01 15:17:20 UTC  CROP  P17 P17_c01.jpg scan_box=1022,1040,1173,1167 size=700x589
2026-12-01 15:17:21 UTC  CROP  P19 P19_c01.jpg scan_box=650,1279,864,1374 size=700x311
2026-12-01 15:17:22 UTC  CROP  P19 P19_c02.jpg scan_box=972,1267,1150,1387 size=700x472
2026-12-01 15:17:22 UTC  CROP  P19 P19_c03.jpg scan_box=1139,1193,1471,1366 size=700x365
2026-12-01 15:17:23 UTC  CROP  P20 P20_c01.jpg scan_box=685,1400,1124,1504 size=700x166
2026-12-01 15:17:24 UTC  CROP  P20 P20_c02.jpg scan_box=1163,1397,1392,1504 size=700x327
2026-12-01 15:17:25 UTC  CROP  P21 P21_c01.jpg scan_box=431,1520,661,1660 size=700x426
2026-12-01 15:17:26 UTC  CROP  P22 P22_c01.jpg scan_box=913,1520,1044,1613 size=700x497
2026-12-01 15:17:27 UTC  CROP  P23 P23_c01.jpg scan_box=504,1608,929,1731 size=700x203
2026-12-01 15:17:51 UTC  CROP  P24 P24_c01.jpg scan_box=786,1764,1268,1880 size=700x168
2026-12-01 15:17:52 UTC  CROP  P24 P24_c02.jpg scan_box=1293,1763,1478,1847 size=700x318
2026-12-01 15:17:53 UTC  CROP  P25 P25_c01.jpg scan_box=971,1831,1519,1984 size=700x195
2026-12-01 15:17:54 UTC  CROP  P26 P26_c01.jpg scan_box=886,2004,1156,2081 size=700x200
2026-12-01 15:17:55 UTC  CROP  P27 P27_c01.jpg scan_box=1166,1987,1306,2087 size=700x500
2026-12-01 15:17:55 UTC  CROP  P28 P28_c01.jpg scan_box=914,2038,1285,2175 size=700x258
2026-12-01 15:17:56 UTC  CROP  P28 P28_c02.jpg scan_box=1270,2025,1658,2165 size=700x253
2026-12-01 15:17:58 UTC  CROP  P29 P29_c01.jpg scan_box=591,2181,844,2287 size=700x293
2026-12-01 15:17:59 UTC  CROP  P29 P29_c02.jpg scan_box=984,2140,1341,2285 size=700x284
2026-12-01 15:18:01 UTC  CROP  P30 P30_c01.jpg scan_box=839,2248,1330,2354 size=700x151
2026-12-01 15:18:02 UTC  CROP  P30 P30_c02.jpg scan_box=1291,2261,1649,2349 size=700x172
2026-12-01 15:18:13 UTC  CROP  P10 P10_c02.jpg scan_box=1519,581,1680,698 size=700x509 on=page.jpg
2026-12-01 15:18:16 UTC  CROP  P01 P01_c03.jpg scan_box=877,68,960,181 size=514x700
2026-12-01 15:18:17 UTC  CROP  P13 P13_c02.jpg scan_box=389,959,521,1083 size=700x658
2026-12-01 15:18:18 UTC  CROP  P20 P20_c03.jpg scan_box=986,1412,1123,1492 size=700x409
2026-12-01 15:18:18 UTC  CROP  P25 P25_c02.jpg scan_box=1285,1891,1451,1975 size=700x354
2026-12-01 15:18:19 UTC  CROP  P28 P28_c03.jpg scan_box=1164,2006,1274,2124 size=653x700
2026-12-01 15:18:19 UTC  CROP  P29 P29_c03.jpg scan_box=777,2178,823,2257 size=408x700
2026-12-01 15:18:20 UTC  CROP  P29 P29_c04.jpg scan_box=1095,2146,1296,2210 size=700x223
2026-12-01 15:18:20 UTC  CROP  P30 P30_c03.jpg scan_box=1439,2282,1616,2341 size=700x233
2026-12-01 15:18:53 UTC  READINGS  places=22 letters=35 seen_sha256=57cc3c0dcef002767b1b2e52e77e9d2c6068e086a48f242612f3e86a5c599793
2026-12-01 15:19:17 UTC  CROP  P25 P25_c03.jpg scan_box=1265,1832,1503,1963 size=700x385
2026-12-01 15:19:17 UTC  CROP  P28 P28_c04.jpg scan_box=1463,2030,1677,2179 size=700x487
2026-12-01 15:19:18 UTC  CROP  P28 P28_c05.jpg scan_box=929,2103,1396,2185 size=700x123
2026-12-01 15:19:18 UTC  CROP  P20 P20_c04.jpg scan_box=713,1408,857,1483 size=700x365
2026-12-01 15:19:19 UTC  CROP  P04 P04_c02.jpg scan_box=1096,282,1253,392 size=700x490
2026-12-01 15:19:19 UTC  CROP  P23 P23_c02.jpg scan_box=696,1602,881,1667 size=700x246
2026-12-01 15:20:28 UTC  APPLY  places=22 changed=8 page_sha256=ff0a30f5ac040d2c063b5d2ec3b209197245bbad15ba0f305a1c5d1d939c6b9c answers_sha256=298adb2e7518ab6f9c68faa21607db5594610b7116f1ed9078787c22eeb74483 unknown_commands=0
2026-12-01 15:20:48 UTC  DONE  all conditions hold
2026-12-01 15:49:20 UTC  DONE  all conditions hold
```
