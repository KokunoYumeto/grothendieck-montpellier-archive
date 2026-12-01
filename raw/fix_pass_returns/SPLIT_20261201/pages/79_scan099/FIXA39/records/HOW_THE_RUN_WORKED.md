# How the run worked: FIXA39_79_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA39_79_099

Page: cote 79, scan 99. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:22:15 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-01 15:22:38 UTC  CROP  P01 P01_c01.jpg scan_box=977,141,1323,294 size=700x310
2026-12-01 15:22:38 UTC  CROP  P01 P01_c02.jpg scan_box=1247,190,1431,321 size=700x498
2026-12-01 15:22:38 UTC  CROP  P01 P01_c03.jpg scan_box=546,594,1147,717 size=700x143
2026-12-01 15:22:38 UTC  CROP  P02 P02_c01.jpg scan_box=341,851,428,937 size=700x692
2026-12-01 15:22:38 UTC  CROP  P03 P03_c01.jpg scan_box=649,823,726,913 size=599x700
2026-12-01 15:22:38 UTC  CROP  P04 P04_c01.jpg scan_box=1433,824,1560,907 size=700x457
2026-12-01 15:22:38 UTC  CROP  P05 P05_c01.jpg scan_box=334,953,477,1049 size=700x470
2026-12-01 15:22:38 UTC  CROP  P06 P06_c01.jpg scan_box=772,920,936,1015 size=700x405
2026-12-01 15:22:38 UTC  CROP  P07 P07_c01.jpg scan_box=671,1138,1044,1215 size=700x145
2026-12-01 15:22:38 UTC  CROP  P08 P08_c01.jpg scan_box=988,1184,1099,1285 size=700x637
2026-12-01 15:22:38 UTC  CROP  P09 P09_c01.jpg scan_box=1204,1197,1337,1284 size=700x458
2026-12-01 15:22:38 UTC  CROP  P13 P13_c01.jpg scan_box=426,1427,1082,1553 size=700x134
2026-12-01 15:22:38 UTC  CROP  P14 P14_c01.jpg scan_box=913,1411,1065,1501 size=700x414
2026-12-01 15:22:38 UTC  CROP  P15 P15_c01.jpg scan_box=1095,1414,1228,1507 size=700x489
2026-12-01 15:22:38 UTC  CROP  P17 P17_c01.jpg scan_box=785,1673,940,1758 size=700x384
2026-12-01 15:22:38 UTC  CROP  P18 P18_c01.jpg scan_box=691,1788,855,1892 size=700x444
2026-12-01 15:22:39 UTC  CROP  P18 P18_c02.jpg scan_box=907,1756,1248,1896 size=700x287
2026-12-01 15:22:39 UTC  CROP  P18 P18_c03.jpg scan_box=1221,1745,1540,1911 size=700x364
2026-12-01 15:22:39 UTC  CROP  P19 P19_c01.jpg scan_box=1206,1898,1442,1982 size=700x249
2026-12-01 15:22:39 UTC  CROP  P20 P20_c01.jpg scan_box=1133,1990,1602,2106 size=700x173
2026-12-01 15:22:39 UTC  CROP  P21 P21_c01.jpg scan_box=701,2175,926,2283 size=700x336
2026-12-01 15:22:39 UTC  CROP  P21 P21_c02.jpg scan_box=1094,2163,1462,2263 size=700x190
2026-12-01 15:22:39 UTC  CROP  P21 P21_c03.jpg scan_box=953,2266,1354,2353 size=700x152
2026-12-01 15:23:17 UTC  READINGS  places=17 letters=25 seen_sha256=c55410e939ed544813be39c0edbe51c3bb674c714f732a54f9727a00f8637223
2026-12-01 15:23:48 UTC  CROP  P19 P19_c02.jpg scan_box=1192,1885,1272,1989 size=538x700
2026-12-01 15:23:48 UTC  CROP  P21 P21_c04.jpg scan_box=1228,2255,1341,2336 size=700x502
2026-12-01 15:23:48 UTC  CROP  P21 P21_c05.jpg scan_box=957,2283,1045,2353 size=700x557
2026-12-01 15:23:48 UTC  CROP  P01 P01_c04.jpg scan_box=1073,288,1515,379 size=700x144
2026-12-01 15:23:48 UTC  CROP  P01 P01_c05.jpg scan_box=868,609,1081,729 size=700x394
2026-12-01 15:23:48 UTC  CROP  P13 P13_c02.jpg scan_box=714,1429,1062,1532 size=700x207
2026-12-01 15:24:19 UTC  CROP  P20 P20_c02.jpg scan_box=1152,1984,1329,2057 size=700x289
2026-12-01 15:24:19 UTC  CROP  P20 P20_c03.jpg scan_box=943,2033,1110,2095 size=700x260
2026-12-01 15:24:19 UTC  CROP  P19 P19_c03.jpg scan_box=1201,1894,1430,1980 size=700x263
2026-12-01 15:24:19 UTC  CROP  P01 P01_c06.jpg scan_box=549,601,688,695 size=700x473
2026-12-01 15:25:18 UTC  APPLY  places=17 changed=5 page_sha256=918e9e7e13a5a567e15cd3cab463a18f85c595684f057cb266fbf52370460ee3 answers_sha256=0f49ec568e541b2e78ebcc18f4656ef35e85840517b70a997c70a09af81fb74f unknown_commands=0
2026-12-01 15:25:18 UTC  DONE  all conditions hold
2026-12-01 15:43:51 UTC  DONE  all conditions hold
2026-12-01 15:45:50 UTC  DONE  all conditions hold
```
