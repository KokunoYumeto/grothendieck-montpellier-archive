# How the run worked: FIXA86_77_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA86_77_128

Page: cote 77, scan 128. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:55:30 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=0
2026-12-01 10:55:51 UTC  CROP  P01 P01_c01.jpg scan_box=1174,280,1438,385 size=700x278
2026-12-01 10:55:51 UTC  CROP  P02 P02_c01.jpg scan_box=528,385,606,458 size=700x655
2026-12-01 10:55:52 UTC  CROP  P02 P02_c02.jpg scan_box=807,383,929,447 size=700x367
2026-12-01 10:55:52 UTC  CROP  P02 P02_c03.jpg scan_box=1138,383,1255,448 size=700x389
2026-12-01 10:55:52 UTC  CROP  P03 P03_c01.jpg scan_box=362,549,463,607 size=700x402
2026-12-01 10:55:53 UTC  CROP  P04 P04_c01.jpg scan_box=503,600,572,673 size=662x700
2026-12-01 10:55:53 UTC  CROP  P05 P05_c01.jpg scan_box=1267,680,1392,736 size=700x314
2026-12-01 10:55:54 UTC  CROP  P06 P06_c01.jpg scan_box=595,763,727,853 size=700x477
2026-12-01 10:55:54 UTC  CROP  P07 P07_c01.jpg scan_box=1021,831,1154,915 size=700x442
2026-12-01 10:55:54 UTC  CROP  P08 P08_c01.jpg scan_box=1192,854,1342,915 size=700x285
2026-12-01 10:55:55 UTC  CROP  P09 P09_c01.jpg scan_box=869,1121,987,1183 size=700x368
2026-12-01 10:56:06 UTC  CROP  P10 P10_c01.jpg scan_box=362,1308,443,1386 size=700x674
2026-12-01 10:56:06 UTC  CROP  P11 P11_c01.jpg scan_box=440,1261,588,1342 size=700x383
2026-12-01 10:56:07 UTC  CROP  P12 P12_c01.jpg scan_box=649,1260,790,1372 size=700x556
2026-12-01 10:56:07 UTC  CROP  P14 P14_c01.jpg scan_box=1408,1308,1529,1374 size=700x382
2026-12-01 10:56:07 UTC  CROP  P15 P15_c01.jpg scan_box=1518,1296,1665,1377 size=700x386
2026-12-01 10:56:08 UTC  CROP  P16 P16_c01.jpg scan_box=1023,1482,1127,1546 size=700x431
2026-12-01 10:56:08 UTC  CROP  P17 P17_c01.jpg scan_box=1105,1587,1231,1639 size=700x289
2026-12-01 10:56:08 UTC  CROP  P18 P18_c01.jpg scan_box=618,1666,790,1749 size=700x338
2026-12-01 10:56:09 UTC  CROP  P19 P19_c01.jpg scan_box=1173,1650,1293,1745 size=700x554
2026-12-01 10:56:09 UTC  CROP  P20 P20_c01.jpg scan_box=471,1773,578,1848 size=700x491
2026-12-01 10:56:10 UTC  CROP  P20 P20_c02.jpg scan_box=811,1775,905,1847 size=700x536
2026-12-01 10:56:10 UTC  CROP  P21 P21_c01.jpg scan_box=267,1896,523,1974 size=700x213
2026-12-01 10:56:10 UTC  CROP  P22 P22_c01.jpg scan_box=563,1906,665,1982 size=700x522
2026-12-01 10:56:28 UTC  CROP  P23 P23_c01.jpg scan_box=296,2047,369,2107 size=700x575
2026-12-01 10:56:28 UTC  CROP  P24 P24_c01.jpg scan_box=262,2098,371,2160 size=700x398
2026-12-01 10:56:29 UTC  CROP  P25 P25_c01.jpg scan_box=1149,2078,1334,2145 size=700x254
2026-12-01 10:56:29 UTC  CROP  P26 P26_c01.jpg scan_box=291,2189,404,2246 size=700x353
2026-12-01 10:56:29 UTC  CROP  P27 P27_c01.jpg scan_box=526,2177,645,2225 size=700x282
2026-12-01 10:56:30 UTC  CROP  P27 P27_c02.jpg scan_box=735,2151,795,2214 size=667x700
2026-12-01 10:56:30 UTC  CROP  P27 P27_c03.jpg scan_box=1019,2146,1068,2202 size=612x700
2026-12-01 10:56:31 UTC  CROP  P27 P27_c04.jpg scan_box=1146,2149,1212,2197 size=700x509
2026-12-01 10:56:31 UTC  CROP  P28 P28_c01.jpg scan_box=684,2245,758,2308 size=700x596
2026-12-01 10:56:31 UTC  CROP  P28 P28_c02.jpg scan_box=1084,2229,1178,2281 size=700x387
2026-12-01 10:56:32 UTC  CROP  P28 P28_c03.jpg scan_box=1223,2235,1317,2289 size=700x402
2026-12-01 10:56:32 UTC  CROP  P28 P28_c04.jpg scan_box=1561,2226,1677,2281 size=700x332
2026-12-01 10:56:32 UTC  CROP  P29 P29_c01.jpg scan_box=1246,367,1662,507 size=700x236 on=page.jpg
2026-12-01 10:56:33 UTC  CROP  P30 P30_c01.jpg scan_box=1266,458,1646,591 size=700x245 on=page.jpg
2026-12-01 10:56:49 UTC  CROP  P30 P30_c02.jpg scan_box=1521,487,1571,553 size=530x700 on=G01
2026-12-01 10:56:50 UTC  CROP  P30 P30_c03.jpg scan_box=1372,479,1441,540 size=700x619 on=G01
2026-12-01 10:56:50 UTC  CROP  P30 P30_c04.jpg scan_box=1570,494,1620,549 size=636x700 on=G01
2026-12-01 10:56:50 UTC  CROP  P16 P16_c02.jpg scan_box=710,1586,830,1666 size=700x467
2026-12-01 10:56:51 UTC  CROP  P28 P28_c05.jpg scan_box=868,2236,1089,2315 size=700x250
2026-12-01 10:57:24 UTC  READINGS  places=30 letters=50 seen_sha256=a594206f9c0c2424b9d35cf829c26f5a217fe17b7b60d9e7d4013cc5f51b3f74
2026-12-01 10:57:45 UTC  CROP  P28 P28_c06.jpg scan_box=1303,2244,1473,2313 size=700x284
2026-12-01 10:57:45 UTC  CROP  P21 P21_c02.jpg scan_box=372,1912,514,1971 size=700x291
2026-12-01 10:57:46 UTC  CROP  P15 P15_c02.jpg scan_box=1566,1312,1671,1370 size=700x387
2026-12-01 10:57:46 UTC  CROP  P06 P06_c02.jpg scan_box=661,769,731,848 size=620x700
2026-12-01 10:57:46 UTC  CROP  P19 P19_c02.jpg scan_box=846,1623,1199,1756 size=700x264 on=page.jpg
2026-12-01 10:57:47 UTC  CROP  P10 P10_c02.jpg scan_box=323,1292,459,1392 size=700x515 on=page.jpg
2026-12-01 10:58:56 UTC  APPLY  places=30 changed=10 page_sha256=a70e7575ad935ad0e713a5d99a909f549d7e4df26464f22f1323de776fea2642 answers_sha256=bce812afe95226da15d82e4efedf7beee477a7835d83372f17eef5552470c8f8 unknown_commands=0
2026-12-01 10:58:57 UTC  DONE  all conditions hold
2026-12-01 11:25:16 UTC  DONE  all conditions hold
```
