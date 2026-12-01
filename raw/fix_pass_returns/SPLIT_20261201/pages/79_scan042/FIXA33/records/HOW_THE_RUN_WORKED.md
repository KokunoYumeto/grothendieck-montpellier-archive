# How the run worked: FIXA33_79_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA33_79_042

Page: cote 79, scan 42. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:30:44 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=19
2026-12-01 15:31:13 UTC  CROP  P01 P01_c01.jpg scan_box=593,271,816,357 size=700x270
2026-12-01 15:31:13 UTC  CROP  P01 P01_c02.jpg scan_box=820,282,962,351 size=700x340
2026-12-01 15:31:13 UTC  CROP  P01 P01_c03.jpg scan_box=977,272,1140,361 size=700x382
2026-12-01 15:31:13 UTC  CROP  P01 P01_c04.jpg scan_box=1133,272,1302,361 size=700x369
2026-12-01 15:31:13 UTC  CROP  P02 P02_c01.jpg scan_box=634,377,1056,469 size=700x153
2026-12-01 15:31:13 UTC  CROP  P03 P03_c01.jpg scan_box=291,534,362,599 size=700x641
2026-12-01 15:31:13 UTC  CROP  P04 P04_c01.jpg scan_box=375,512,642,593 size=700x212
2026-12-01 15:31:14 UTC  CROP  P04 P04_c02.jpg scan_box=643,497,1012,585 size=700x167
2026-12-01 15:31:14 UTC  CROP  P05 P05_c01.jpg scan_box=1112,475,1370,570 size=700x258
2026-12-01 15:31:28 UTC  CROP  P06 P06_c01.jpg scan_box=1084,599,1225,692 size=700x462
2026-12-01 15:31:28 UTC  CROP  P09 P09_c01.jpg scan_box=1116,708,1342,812 size=700x322
2026-12-01 15:31:28 UTC  CROP  P09 P09_c02.jpg scan_box=1315,708,1554,807 size=700x290
2026-12-01 15:31:28 UTC  CROP  P10 P10_c01.jpg scan_box=614,838,877,964 size=700x335
2026-12-01 15:31:28 UTC  CROP  P10 P10_c02.jpg scan_box=888,830,1144,938 size=700x295
2026-12-01 15:31:28 UTC  CROP  P11 P11_c01.jpg scan_box=1104,971,1187,1049 size=700x658
2026-12-01 15:31:28 UTC  CROP  P12 P12_c01.jpg scan_box=1219,948,1407,1039 size=700x339
2026-12-01 15:31:28 UTC  CROP  P12 P12_c02.jpg scan_box=1417,940,1650,1033 size=700x279
2026-12-01 15:31:29 UTC  CROP  P13 P13_c01.jpg scan_box=1118,1063,1356,1174 size=700x326
2026-12-01 15:31:29 UTC  CROP  P14 P14_c01.jpg scan_box=763,1212,873,1276 size=700x407
2026-12-01 15:31:29 UTC  CROP  P15 P15_c01.jpg scan_box=429,1330,546,1408 size=700x467
2026-12-01 15:31:51 UTC  CROP  P16 P16_c01.jpg scan_box=1149,1298,1279,1405 size=700x576
2026-12-01 15:31:51 UTC  CROP  P17 P17_c01.jpg scan_box=1410,1297,1510,1377 size=700x560
2026-12-01 15:31:51 UTC  CROP  P18 P18_c01.jpg scan_box=750,1529,920,1659 size=700x535
2026-12-01 15:31:51 UTC  CROP  P18 P18_c02.jpg scan_box=905,1520,1108,1630 size=700x379
2026-12-01 15:31:51 UTC  CROP  P20 P20_c01.jpg scan_box=1273,1876,1579,1977 size=700x231
2026-12-01 15:31:51 UTC  CROP  P21 P21_c01.jpg scan_box=398,2031,882,2131 size=700x145
2026-12-01 15:31:51 UTC  CROP  P22 P22_c01.jpg scan_box=251,2145,369,2243 size=700x581
2026-12-01 15:31:51 UTC  CROP  P23 P23_c01.jpg scan_box=30,2134,274,2348 size=700x614 on=G04
2026-12-01 15:31:51 UTC  CROP  P23 P23_c02.jpg scan_box=153,2065,348,2302 size=576x700 on=G04
2026-12-01 15:32:12 UTC  CROP  P23 P23_c03.jpg scan_box=24,2049,356,2348 size=700x630 on=G04
2026-12-01 15:32:12 UTC  CROP  P23 P23_c04.jpg scan_box=65,2147,321,2346 size=700x544 on=G04
2026-12-01 15:32:13 UTC  CROP  P23 P23_c05.jpg scan_box=98,2203,301,2348 size=700x500 on=G04
2026-12-01 15:32:13 UTC  CROP  P22 P22_c02.jpg scan_box=1212,1980,1620,2082 size=700x175
2026-12-01 15:32:13 UTC  CROP  P22 P22_c03.jpg scan_box=167,2135,459,2256 size=700x290
2026-12-01 15:32:13 UTC  CROP  P01 P01_c05.jpg scan_box=1087,314,1135,360 size=700x671
2026-12-01 15:32:13 UTC  CROP  P02 P02_c02.jpg scan_box=857,377,920,434 size=700x633
2026-12-01 15:32:13 UTC  CROP  P18 P18_c03.jpg scan_box=879,1565,931,1622 size=639x700
2026-12-01 15:32:13 UTC  CROP  P15 P15_c02.jpg scan_box=429,1336,537,1402 size=700x428
2026-12-01 15:32:13 UTC  CROP  P14 P14_c02.jpg scan_box=759,1216,864,1266 size=700x333
2026-12-01 15:33:26 UTC  READINGS  places=20 letters=33 seen_sha256=5ec9b1ebfc064bb910eb8aba4e6369b1ba0c591236537914005c852865f35012
2026-12-01 15:34:33 UTC  CROP  P09 P09_c03.jpg scan_box=1233,715,1349,813 size=700x591
2026-12-01 15:34:33 UTC  CROP  P15 P15_c03.jpg scan_box=429,1316,550,1424 size=700x625
2026-12-01 15:34:33 UTC  CROP  P03 P03_c02.jpg scan_box=291,534,365,614 size=648x700
2026-12-01 15:34:33 UTC  CROP  P21 P21_c02.jpg scan_box=389,2062,514,2129 size=700x375
2026-12-01 15:34:33 UTC  CROP  P21 P21_c03.jpg scan_box=1224,1992,1274,2064 size=486x700
2026-12-01 15:34:33 UTC  CROP  P23 P23_c06.jpg scan_box=122,2276,263,2350 size=700x367 on=G04
2026-12-01 15:34:33 UTC  CROP  P23 P23_c07.jpg scan_box=243,2188,309,2270 size=563x700 on=G04
2026-12-01 15:37:52 UTC  APPLY  places=20 changed=8 page_sha256=0cc579e10d19b1f5fc0660591520b18c61d25b3253d7c5812d889403ad58864f answers_sha256=63b19e128c42454c985370e71fbaa173ebf50b92e267396ad40a92a0ee34878a unknown_commands=0
2026-12-01 15:37:54 UTC  DONE  all conditions hold
2026-12-01 15:38:19 UTC  DONE  all conditions hold
```
