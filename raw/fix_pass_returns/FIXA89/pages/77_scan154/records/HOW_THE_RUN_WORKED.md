# How the run worked: FIXA89_77_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA89_77_154

Page: cote 77, scan 154. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:45:10 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=0
2026-12-01 10:46:39 UTC  CROP  P01 P01_c01.jpg scan_box=255,77,591,172 size=700x198
2026-12-01 10:46:41 UTC  CROP  P01 P01_c02.jpg scan_box=647,76,711,137 size=700x667
2026-12-01 10:46:42 UTC  CROP  P01 P01_c03.jpg scan_box=940,59,1239,175 size=700x272 on=page.jpg
2026-12-01 10:46:43 UTC  CROP  P02 P02_c01.jpg scan_box=384,325,648,427 size=700x270
2026-12-01 10:46:43 UTC  CROP  P02 P02_c02.jpg scan_box=936,330,1160,417 size=700x272
2026-12-01 10:46:45 UTC  CROP  P03 P03_c01.jpg scan_box=321,470,495,551 size=700x326 on=G03
2026-12-01 10:46:46 UTC  CROP  P04 P04_c01.jpg scan_box=583,463,662,577 size=485x700
2026-12-01 10:46:46 UTC  CROP  P05 P05_c01.jpg scan_box=1283,416,1613,553 size=700x291
2026-12-01 10:46:47 UTC  CROP  P06 P06_c01.jpg scan_box=330,565,643,666 size=700x226
2026-12-01 10:46:47 UTC  CROP  P07 P07_c01.jpg scan_box=694,751,931,799 size=700x142
2026-12-01 10:46:48 UTC  CROP  P08 P08_c01.jpg scan_box=762,841,910,944 size=700x487
2026-12-01 10:46:49 UTC  CROP  P09 P09_c01.jpg scan_box=344,937,866,1073 size=700x182
2026-12-01 10:46:49 UTC  CROP  P10 P10_c01.jpg scan_box=933,925,1462,1045 size=700x159
2026-12-01 10:46:50 UTC  CROP  P11 P11_c01.jpg scan_box=1092,887,1656,1008 size=700x150
2026-12-01 10:46:51 UTC  CROP  P11 P11_c02.jpg scan_box=1109,984,1628,1083 size=700x134
2026-12-01 10:46:52 UTC  CROP  P12 P12_c01.jpg scan_box=452,1022,714,1112 size=700x240
2026-12-01 10:46:53 UTC  CROP  P13 P13_c01.jpg scan_box=334,1075,839,1187 size=700x155
2026-12-01 10:46:53 UTC  CROP  P14 P14_c01.jpg scan_box=325,1177,552,1290 size=700x348
2026-12-01 10:46:54 UTC  CROP  P15 P15_c01.jpg scan_box=761,1177,849,1280 size=598x700
2026-12-01 10:46:55 UTC  CROP  P16 P16_c01.jpg scan_box=1147,1271,1360,1376 size=700x345 on=G03
2026-12-01 10:46:55 UTC  CROP  P17 P17_c01.jpg scan_box=524,1393,643,1471 size=700x459
2026-12-01 10:46:56 UTC  CROP  P18 P18_c01.jpg scan_box=947,1478,1103,1577 size=700x444
2026-12-01 10:46:57 UTC  CROP  P19 P19_c01.jpg scan_box=1180,1473,1527,1560 size=700x176
2026-12-01 10:46:58 UTC  CROP  P19 P19_c02.jpg scan_box=337,1606,613,1753 size=700x373
2026-12-01 10:46:59 UTC  CROP  P20 P20_c01.jpg scan_box=678,1595,1027,1697 size=700x205
2026-12-01 10:46:59 UTC  CROP  P21 P21_c01.jpg scan_box=1086,1544,1511,1677 size=700x219
2026-12-01 10:47:00 UTC  CROP  P22 P22_c01.jpg scan_box=842,1735,983,1801 size=700x328
2026-12-01 10:47:01 UTC  CROP  P23 P23_c01.jpg scan_box=550,1859,690,1971 size=700x560
2026-12-01 10:47:02 UTC  CROP  P23 P23_c02.jpg scan_box=841,1849,955,1961 size=700x688
2026-12-01 10:47:02 UTC  CROP  P23 P23_c03.jpg scan_box=1056,1860,1285,1967 size=700x327
2026-12-01 10:47:03 UTC  CROP  P24 P24_c01.jpg scan_box=561,2051,912,2219 size=700x335 on=page.jpg
2026-12-01 10:47:04 UTC  CROP  P24 P24_c02.jpg scan_box=880,2047,1267,2239 size=700x347 on=page.jpg
2026-12-01 10:47:04 UTC  CROP  P24 P24_c03.jpg scan_box=1270,2047,1565,2199 size=700x361 on=page.jpg
2026-12-01 10:47:05 UTC  CROP  P25 P25_c01.jpg scan_box=980,2193,1363,2288 size=700x174
2026-12-01 10:47:06 UTC  CROP  P26 P26_c01.jpg scan_box=441,2263,896,2349 size=700x132
2026-12-01 10:48:16 UTC  CROP  P03 P03_c02.jpg scan_box=313,467,520,578 size=700x375 on=G03
2026-12-01 10:48:16 UTC  CROP  P11 P11_c03.jpg scan_box=1120,895,1285,990 size=700x403
2026-12-01 10:48:17 UTC  CROP  P11 P11_c04.jpg scan_box=1283,892,1532,996 size=700x292
2026-12-01 10:48:17 UTC  CROP  P24 P24_c04.jpg scan_box=908,2146,1028,2207 size=700x356 on=page.jpg
2026-12-01 10:48:17 UTC  CROP  P25 P25_c02.jpg scan_box=1057,2195,1257,2287 size=700x322
2026-12-01 10:48:18 UTC  CROP  P26 P26_c02.jpg scan_box=494,2268,601,2336 size=700x445
2026-12-01 10:48:18 UTC  CROP  P26 P26_c03.jpg scan_box=739,2273,843,2331 size=700x390
2026-12-01 10:49:23 UTC  READINGS  places=26 letters=43 seen_sha256=eb7a0df159a167a1eb88144a77934b6ab6856a98dd660afd5247bb8fd51fa044
2026-12-01 10:50:19 UTC  CROP  P04 P04_c02.jpg scan_box=496,471,1015,578 size=700x144
2026-12-01 10:50:20 UTC  CROP  P05 P05_c02.jpg scan_box=1335,421,1474,491 size=700x353
2026-12-01 10:50:21 UTC  CROP  P08 P08_c02.jpg scan_box=683,842,901,944 size=700x328
2026-12-01 10:50:22 UTC  CROP  P12 P12_c02.jpg scan_box=329,1020,848,1184 size=700x221
2026-12-01 10:50:23 UTC  CROP  P13 P13_c02.jpg scan_box=865,1064,1004,1154 size=700x453
2026-12-01 10:50:25 UTC  CROP  P19 P19_c03.jpg scan_box=1342,1467,1532,1560 size=700x343
2026-12-01 10:50:26 UTC  CROP  P24 P24_c05.jpg scan_box=1083,2067,1267,2183 size=700x441 on=page.jpg
2026-12-01 10:50:28 UTC  CROP  P25 P25_c03.jpg scan_box=980,2205,1115,2297 size=700x477
2026-12-01 10:51:47 UTC  APPLY  places=26 changed=13 page_sha256=429f627db88257df8b2ab0d0109d5dd9e14adb4da8714968ecf18308561bb599 answers_sha256=a89910350785a67fbdc4de588c1b03e9fe9e76d33158189a97f4a46d8600924f unknown_commands=0
2026-12-01 10:52:34 UTC  APPLY  places=26 changed=13 page_sha256=429f627db88257df8b2ab0d0109d5dd9e14adb4da8714968ecf18308561bb599 answers_sha256=1f8201ced0e15ecd735dbd082cb18b4984ae518682c75df21b613a857df12264 unknown_commands=0
2026-12-01 10:52:39 UTC  DONE  all conditions hold
```
