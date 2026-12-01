# How the run worked: FIXA88_77_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA88_77_153

Page: cote 77, scan 153. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:15:00 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=0
2026-12-01 11:15:31 UTC  CROP  P02 P02_c01.jpg scan_box=977,64,1194,156 size=700x297
2026-12-01 11:15:31 UTC  CROP  P03 P03_c01.jpg scan_box=1229,146,1600,242 size=700x181
2026-12-01 11:15:31 UTC  CROP  P05 P05_c01.jpg scan_box=1007,231,1296,304 size=700x177
2026-12-01 11:15:31 UTC  CROP  P07 P07_c01.jpg scan_box=276,481,349,584 size=496x700
2026-12-01 11:15:31 UTC  CROP  P07 P07_c02.jpg scan_box=396,508,488,605 size=664x700
2026-12-01 11:15:31 UTC  CROP  P07 P07_c03.jpg scan_box=671,498,896,591 size=700x289
2026-12-01 11:15:45 UTC  CROP  P07 P07_c04.jpg scan_box=966,508,1079,615 size=700x663
2026-12-01 11:15:45 UTC  CROP  P07 P07_c05.jpg scan_box=1258,503,1485,617 size=700x352
2026-12-01 11:15:46 UTC  CROP  P08 P08_c01.jpg scan_box=636,629,806,721 size=700x379
2026-12-01 11:15:46 UTC  CROP  P09 P09_c01.jpg scan_box=594,722,1465,866 size=700x116 on=page.jpg
2026-12-01 11:15:46 UTC  CROP  P09 P09_c02.jpg scan_box=946,842,1278,962 size=700x253 on=page.jpg
2026-12-01 11:15:46 UTC  CROP  P09 P09_c03.jpg scan_box=1257,838,1633,966 size=700x238 on=page.jpg
2026-12-01 11:15:58 UTC  CROP  P09 P09_c04.jpg scan_box=598,726,1054,854 size=700x196 on=page.jpg
2026-12-01 11:15:58 UTC  CROP  P09 P09_c05.jpg scan_box=1050,722,1457,858 size=700x234 on=page.jpg
2026-12-01 11:15:58 UTC  CROP  P09 P09_c06.jpg scan_box=706,934,1082,1050 size=700x216 on=page.jpg
2026-12-01 11:15:58 UTC  CROP  P09 P09_c07.jpg scan_box=1034,934,1433,1054 size=700x211 on=page.jpg
2026-12-01 11:15:58 UTC  CROP  P11 P11_c01.jpg scan_box=568,1176,815,1259 size=700x235 on=G04
2026-12-01 11:15:58 UTC  CROP  P11 P11_c02.jpg scan_box=871,1163,1166,1285 size=700x289 on=G04
2026-12-01 11:16:20 UTC  CROP  P11 P11_c03.jpg scan_box=1386,1147,1653,1255 size=700x283 on=G04
2026-12-01 11:16:20 UTC  CROP  P11 P11_c04.jpg scan_box=948,1238,1249,1337 size=700x230 on=G04
2026-12-01 11:16:20 UTC  CROP  P11 P11_c05.jpg scan_box=1261,1244,1529,1371 size=700x332 on=G04
2026-12-01 11:16:20 UTC  CROP  P12 P12_c01.jpg scan_box=334,1293,677,1380 size=700x178
2026-12-01 11:16:20 UTC  CROP  P12 P12_c02.jpg scan_box=676,1286,853,1381 size=700x376
2026-12-01 11:16:20 UTC  CROP  P12 P12_c03.jpg scan_box=794,1387,1078,1468 size=700x200
2026-12-01 11:16:40 UTC  CROP  P12 P12_c04.jpg scan_box=1306,1387,1524,1472 size=700x273
2026-12-01 11:16:40 UTC  CROP  P12 P12_c05.jpg scan_box=697,1481,841,1562 size=700x394
2026-12-01 11:16:40 UTC  CROP  P13 P13_c01.jpg scan_box=484,1622,679,1717 size=700x341 on=G05
2026-12-01 11:16:40 UTC  CROP  P13 P13_c02.jpg scan_box=758,1623,1042,1840 size=700x535 on=G05
2026-12-01 11:16:40 UTC  CROP  P13 P13_c03.jpg scan_box=782,1847,1165,1941 size=700x172 on=G06
2026-12-01 11:16:41 UTC  CROP  P13 P13_c04.jpg scan_box=1104,1845,1328,1960 size=700x359 on=G06
2026-12-01 11:16:52 UTC  CROP  P14 P14_c01.jpg scan_box=343,1931,775,2088 size=700x254 on=page.jpg
2026-12-01 11:16:52 UTC  CROP  P14 P14_c02.jpg scan_box=706,1931,1002,2080 size=700x352 on=page.jpg
2026-12-01 11:16:52 UTC  CROP  P14 P14_c03.jpg scan_box=1002,1931,1441,2080 size=700x238 on=page.jpg
2026-12-01 11:16:52 UTC  CROP  P15 P15_c01.jpg scan_box=376,2087,836,2178 size=700x138 on=G07
2026-12-01 11:16:52 UTC  CROP  P15 P15_c02.jpg scan_box=1160,2082,1490,2198 size=700x246 on=G07
2026-12-01 11:16:52 UTC  CROP  P16 P16_c01.jpg scan_box=391,2159,775,2295 size=700x248 on=page.jpg
2026-12-01 11:17:04 UTC  CROP  P16 P16_c02.jpg scan_box=730,2163,1122,2347 size=700x329 on=page.jpg
2026-12-01 11:17:05 UTC  CROP  P16 P16_c03.jpg scan_box=1074,2155,1537,2299 size=700x218 on=page.jpg
2026-12-01 11:17:05 UTC  CROP  P16 P16_c04.jpg scan_box=1010,2267,1465,2347 size=700x123 on=page.jpg
2026-12-01 11:17:05 UTC  CROP  P09 P09_c08.jpg scan_box=702,842,1086,962 size=700x219 on=page.jpg
2026-12-01 11:17:05 UTC  CROP  P12 P12_c06.jpg scan_box=649,1381,952,1463 size=700x189
2026-12-01 11:17:05 UTC  CROP  P11 P11_c06.jpg scan_box=1409,1145,1586,1245 size=700x395 on=G04
2026-12-01 11:17:41 UTC  CROP  P16 P16_c05.jpg scan_box=882,2279,1142,2351 size=700x194 on=page.jpg
2026-12-01 11:17:41 UTC  CROP  P16 P16_c06.jpg scan_box=778,2283,994,2351 size=700x220 on=page.jpg
2026-12-01 11:17:41 UTC  CROP  P13 P13_c05.jpg scan_box=754,1764,1074,1847 size=700x182 on=G05
2026-12-01 11:18:12 UTC  READINGS  places=16 letters=27 seen_sha256=ed55287f1438c6cf03e53d99f8cb94def3620dca1d9c0622bf8d37ec88eb69d1
2026-12-01 11:19:00 UTC  CROP  P03 P03_c02.jpg scan_box=1247,158,1390,235 size=700x377
2026-12-01 11:19:00 UTC  CROP  P07 P07_c06.jpg scan_box=1281,508,1351,607 size=495x700
2026-12-01 11:19:00 UTC  CROP  P13 P13_c06.jpg scan_box=1112,1861,1227,1933 size=700x438 on=G06
2026-12-01 11:20:02 UTC  APPLY  places=16 changed=9 page_sha256=3b593ccb3e2f6864f0c7dd10510bf884cb4241b0e075cab0a69cd4075949b1f0 answers_sha256=5ed0ca5679b370d79e69967dd9ba9443787226bd7e25ce4012620eb77633a0a8 unknown_commands=0
2026-12-01 11:20:29 UTC  DONE  all conditions hold
2026-12-01 11:20:38 UTC  DONE  all conditions hold
```
