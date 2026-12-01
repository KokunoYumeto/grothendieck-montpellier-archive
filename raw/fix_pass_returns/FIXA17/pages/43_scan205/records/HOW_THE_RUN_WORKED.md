# How the run worked: FIXA17_43_205

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA17_43_205

Page: cote 43, scan 205. Written by tools/done.py from out/progress.log, 2026-12-01 10:53:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:19:30 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=0
2026-12-01 10:20:18 UTC  CROP  P01 P01_c01.jpg scan_box=1168,53,1561,160 size=700x191 on=page.jpg
2026-12-01 10:20:19 UTC  CROP  P02 P02_c01.jpg scan_box=281,251,392,354 size=700x650 on=page.jpg
2026-12-01 10:20:19 UTC  CROP  P02 P02_c02.jpg scan_box=414,262,590,358 size=700x382 on=page.jpg
2026-12-01 10:20:20 UTC  CROP  P03 P03_c01.jpg scan_box=769,239,1039,358 size=700x309 on=page.jpg
2026-12-01 10:20:20 UTC  CROP  P04 P04_c01.jpg scan_box=1229,239,1542,346 size=700x239 on=page.jpg
2026-12-01 10:20:21 UTC  CROP  P04 P04_c02.jpg scan_box=326,376,572,491 size=700x327
2026-12-01 10:20:21 UTC  CROP  P04 P04_c03.jpg scan_box=637,367,949,466 size=700x222
2026-12-01 10:20:22 UTC  CROP  P04 P04_c04.jpg scan_box=341,527,623,614 size=700x216
2026-12-01 10:20:22 UTC  CROP  P04 P04_c05.jpg scan_box=704,519,966,614 size=700x254
2026-12-01 10:20:23 UTC  CROP  P04 P04_c06.jpg scan_box=961,505,1181,597 size=700x293
2026-12-01 10:20:23 UTC  CROP  P05 P05_c01.jpg scan_box=1024,643,1216,767 size=700x452 on=G01
2026-12-01 10:20:24 UTC  CROP  P06 P06_c01.jpg scan_box=545,916,849,1016 size=700x230
2026-12-01 10:20:24 UTC  CROP  P06 P06_c02.jpg scan_box=868,913,1154,1020 size=700x262
2026-12-01 10:20:25 UTC  CROP  P06 P06_c03.jpg scan_box=1154,914,1616,1027 size=700x171
2026-12-01 10:20:25 UTC  CROP  P07 P07_c01.jpg scan_box=318,1094,484,1196 size=700x430
2026-12-01 10:20:26 UTC  CROP  P08 P08_c01.jpg scan_box=977,1089,1207,1192 size=700x313
2026-12-01 10:20:26 UTC  CROP  P09 P09_c01.jpg scan_box=1242,1082,1597,1196 size=700x225
2026-12-01 10:20:27 UTC  CROP  P10 P10_c01.jpg scan_box=557,1190,778,1282 size=700x291
2026-12-01 10:20:27 UTC  CROP  P11 P11_c01.jpg scan_box=1274,1193,1544,1281 size=700x228
2026-12-01 10:20:28 UTC  CROP  P12 P12_c01.jpg scan_box=547,1383,709,1477 size=700x406
2026-12-01 10:20:28 UTC  CROP  P12 P12_c02.jpg scan_box=900,1369,1142,1475 size=700x307
2026-12-01 10:20:29 UTC  CROP  P12 P12_c03.jpg scan_box=1265,1356,1433,1468 size=700x467
2026-12-01 10:20:29 UTC  CROP  P12 P12_c04.jpg scan_box=1463,1370,1630,1471 size=700x423
2026-12-01 10:20:30 UTC  CROP  P13 P13_c01.jpg scan_box=1053,1529,1126,1595 size=700x633
2026-12-01 10:20:30 UTC  CROP  P14 P14_c01.jpg scan_box=374,1636,676,1730 size=700x218
2026-12-01 10:20:31 UTC  CROP  P15 P15_c01.jpg scan_box=1074,1595,1284,1702 size=700x357
2026-12-01 10:20:31 UTC  CROP  P16 P16_c01.jpg scan_box=1442,1724,1668,1812 size=700x273 on=page.jpg
2026-12-01 10:20:32 UTC  CROP  P17 P17_c01.jpg scan_box=613,1916,808,2024 size=700x388
2026-12-01 10:20:32 UTC  CROP  P17 P17_c02.jpg scan_box=990,1904,1214,2018 size=700x356
2026-12-01 10:20:33 UTC  CROP  P17 P17_c03.jpg scan_box=1431,1911,1602,2022 size=700x454
2026-12-01 10:20:33 UTC  CROP  P17 P17_c04.jpg scan_box=1545,1903,1668,2037 size=643x700 on=page.jpg
2026-12-01 10:21:40 UTC  CROP  P04 P04_c07.jpg scan_box=571,369,647,451 size=649x700
2026-12-01 10:21:40 UTC  CROP  P04 P04_c08.jpg scan_box=1044,375,1178,451 size=700x397
2026-12-01 10:21:41 UTC  CROP  P04 P04_c09.jpg scan_box=467,384,573,449 size=700x429
2026-12-01 10:21:41 UTC  CROP  P05 P05_c02.jpg scan_box=889,640,1223,755 size=700x241 on=G01
2026-12-01 10:21:42 UTC  CROP  P09 P09_c02.jpg scan_box=818,1146,1668,1279 size=700x110 on=page.jpg
2026-12-01 10:21:42 UTC  CROP  P01 P01_c02.jpg scan_box=791,68,1321,160 size=700x122 on=page.jpg
2026-12-01 10:21:43 UTC  CROP  P04 P04_c10.jpg scan_box=696,258,1013,346 size=700x194 on=page.jpg
2026-12-01 10:21:43 UTC  CROP  P17 P17_c05.jpg scan_box=1283,1923,1430,2011 size=700x419
2026-12-01 10:22:30 UTC  READINGS  places=17 letters=25 seen_sha256=da69ec8323efff005db719a0dc865ff04bf12d43bb5a03af8cbf36380db4580e
2026-12-01 10:22:42 UTC  CROP  P01 P01_c03.jpg scan_box=1283,49,1409,110 size=700x339 on=page.jpg
2026-12-01 10:22:43 UTC  CROP  P01 P01_c04.jpg scan_box=1264,87,1481,145 size=700x187 on=page.jpg
2026-12-01 10:22:43 UTC  CROP  P11 P11_c02.jpg scan_box=1408,1180,1614,1287 size=700x364 on=page.jpg
2026-12-01 10:22:44 UTC  CROP  P12 P12_c05.jpg scan_box=1600,1364,1645,1468 size=303x700
2026-12-01 10:22:44 UTC  CROP  P04 P04_c11.jpg scan_box=615,523,706,580 size=700x438
2026-12-01 10:22:45 UTC  CROP  P04 P04_c12.jpg scan_box=701,410,783,462 size=700x444
2026-12-01 10:22:45 UTC  CROP  P04 P04_c13.jpg scan_box=892,561,963,612 size=700x503
2026-12-01 10:23:52 UTC  CROP  P11 P11_c03.jpg scan_box=361,1823,494,1908 size=700x447 on=G04
2026-12-01 10:23:52 UTC  CROP  P12 P12_c06.jpg scan_box=1519,1382,1668,1489 size=700x503 on=page.jpg
2026-12-01 10:23:53 UTC  CROP  P08 P08_c02.jpg scan_box=983,1097,1203,1183 size=700x274
2026-12-01 10:23:54 UTC  CROP  P04 P04_c14.jpg scan_box=647,387,717,437 size=700x500
2026-12-01 10:24:56 UTC  APPLY  places=17 changed=11 page_sha256=a2393206b70483554bebfffef4cbc8927292d5ef0d9295b9bd45675774e59a7c answers_sha256=87e0bd448d62041a21b5b05b2247237cd444c06286cad8e2ab092bcbbf0b6981 unknown_commands=0
2026-12-01 10:25:21 UTC  DONE  all conditions hold
2026-12-01 10:53:34 UTC  DONE  all conditions hold
```
