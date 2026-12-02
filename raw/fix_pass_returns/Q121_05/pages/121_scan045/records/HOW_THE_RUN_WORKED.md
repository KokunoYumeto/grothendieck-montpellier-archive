# How the run worked: Q121_05_121_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_05_121_045

Page: cote 121, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 44 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

44 places listed.

| by choice | places |
|---|---|
| a letter | 34 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| STROKE | 35 |

| confidence | places |
|---|---|
| high | 35 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 37 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:10 UTC  PLACES  places=44 pictures=3 his=0 placed_by_map=2
2026-12-02 09:03:32 UTC  CROP  P01 P01_c01.jpg scan_box=342,488,645,663 size=700x404
2026-12-02 09:03:33 UTC  CROP  P01 P01_c02.jpg scan_box=201,410,327,505 size=700x528
2026-12-02 09:03:33 UTC  CROP  P02 P02_c01.jpg scan_box=1021,480,1152,625 size=632x700 on=G01
2026-12-02 09:03:33 UTC  CROP  P03 P03_c01.jpg scan_box=1328,1367,1406,1444 size=700x691 on=G02
2026-12-02 09:03:33 UTC  CROP  P04 P04_c01.jpg scan_box=204,1571,271,1652 size=579x700
2026-12-02 09:03:33 UTC  CROP  P05 P05_c01.jpg scan_box=557,1564,636,1641 size=700x682
2026-12-02 09:03:34 UTC  CROP  P06 P06_c01.jpg scan_box=363,1613,442,1675 size=700x549
2026-12-02 09:03:34 UTC  CROP  P07 P07_c01.jpg scan_box=362,1688,431,1757 size=700x700
2026-12-02 09:03:34 UTC  CROP  P08 P08_c01.jpg scan_box=360,1745,434,1806 size=700x577
2026-12-02 09:03:34 UTC  CROP  P09 P09_c01.jpg scan_box=234,1698,337,1761 size=700x428
2026-12-02 09:03:34 UTC  CROP  P10 P10_c01.jpg scan_box=448,1687,536,1760 size=700x581
2026-12-02 09:03:34 UTC  CROP  P11 P11_c01.jpg scan_box=1045,1556,1112,1618 size=700x648
2026-12-02 09:03:35 UTC  CROP  P12 P12_c01.jpg scan_box=1127,1556,1189,1615 size=700x666
2026-12-02 09:03:35 UTC  CROP  P13 P13_c01.jpg scan_box=1041,1624,1113,1706 size=615x700
2026-12-02 09:03:35 UTC  CROP  P14 P14_c01.jpg scan_box=1130,1627,1189,1692 size=635x700
2026-12-02 09:03:35 UTC  CROP  P15 P15_c01.jpg scan_box=1210,1590,1294,1641 size=700x425
2026-12-02 09:03:35 UTC  CROP  P16 P16_c01.jpg scan_box=1210,1639,1287,1696 size=700x518
2026-12-02 09:03:35 UTC  CROP  P17 P17_c01.jpg scan_box=1047,1714,1118,1786 size=690x700
2026-12-02 09:03:36 UTC  CROP  P18 P18_c01.jpg scan_box=1134,1702,1200,1777 size=616x700
2026-12-02 09:03:36 UTC  CROP  P19 P19_c01.jpg scan_box=1282,1667,1355,1735 size=700x652
2026-12-02 09:03:36 UTC  CROP  P20 P20_c01.jpg scan_box=1264,1754,1346,1813 size=700x504
2026-12-02 09:03:36 UTC  CROP  P21 P21_c01.jpg scan_box=1031,1787,1368,2016 size=700x476 on=page.jpg
2026-12-02 09:03:36 UTC  CROP  P29 P29_c01.jpg scan_box=958,1948,1292,2193 size=700x513 on=page.jpg
2026-12-02 09:03:36 UTC  CROP  P38 P38_c01.jpg scan_box=926,2140,1272,2337 size=700x399 on=page.jpg
2026-12-02 09:04:48 UTC  CROP  P22 P22_c01.jpg scan_box=1109,1867,1178,1921 size=700x548 on=page.jpg
2026-12-02 09:04:48 UTC  CROP  P23 P23_c01.jpg scan_box=1294,1828,1347,1867 size=700x515 on=page.jpg
2026-12-02 09:04:49 UTC  CROP  P24 P24_c01.jpg scan_box=1262,1866,1310,1897 size=700x452 on=page.jpg
2026-12-02 09:04:49 UTC  CROP  P25 P25_c01.jpg scan_box=1305,1902,1352,1947 size=700x670 on=page.jpg
2026-12-02 09:04:49 UTC  CROP  P26 P26_c01.jpg scan_box=1267,1922,1312,1959 size=700x576 on=page.jpg
2026-12-02 09:04:49 UTC  CROP  P27 P27_c01.jpg scan_box=1288,1953,1333,1998 size=700x700 on=page.jpg
2026-12-02 09:04:49 UTC  CROP  P28 P28_c01.jpg scan_box=1206,1972,1263,2016 size=700x540 on=page.jpg
2026-12-02 09:04:50 UTC  CROP  P30 P30_c01.jpg scan_box=1071,1951,1124,1983 size=700x423 on=page.jpg
2026-12-02 09:04:50 UTC  CROP  P31 P31_c01.jpg scan_box=1176,2009,1217,2045 size=700x615 on=page.jpg
2026-12-02 09:04:50 UTC  CROP  P32 P32_c01.jpg scan_box=1210,2042,1250,2078 size=700x630 on=page.jpg
2026-12-02 09:04:50 UTC  CROP  P33 P33_c01.jpg scan_box=1133,2066,1173,2100 size=700x595 on=page.jpg
2026-12-02 09:04:50 UTC  CROP  P34 P34_c01.jpg scan_box=1183,2077,1231,2112 size=700x510 on=page.jpg
2026-12-02 09:04:51 UTC  CROP  P35 P35_c01.jpg scan_box=1179,2112,1217,2149 size=700x682 on=page.jpg
2026-12-02 09:04:51 UTC  CROP  P36 P36_c01.jpg scan_box=1161,2132,1191,2165 size=636x700 on=page.jpg
2026-12-02 09:04:51 UTC  CROP  P37 P37_c01.jpg scan_box=1130,2145,1162,2180 size=640x700 on=page.jpg
2026-12-02 09:04:51 UTC  CROP  P39 P39_c01.jpg scan_box=1022,2215,1068,2258 size=700x654 on=page.jpg
2026-12-02 09:04:51 UTC  CROP  P40 P40_c01.jpg scan_box=1160,2176,1212,2218 size=700x565 on=page.jpg
2026-12-02 09:04:51 UTC  CROP  P41 P41_c01.jpg scan_box=1189,2201,1244,2235 size=700x433 on=page.jpg
2026-12-02 09:04:52 UTC  CROP  P42 P42_c01.jpg scan_box=1212,2228,1260,2268 size=700x583 on=page.jpg
2026-12-02 09:04:52 UTC  CROP  P43 P43_c01.jpg scan_box=1198,2259,1237,2296 size=700x664 on=page.jpg
2026-12-02 09:04:52 UTC  CROP  P44 P44_c01.jpg scan_box=1175,2292,1231,2331 size=700x488 on=page.jpg
2026-12-02 09:06:02 UTC  CROP  P01 P01_c03.jpg scan_box=347,499,418,563 size=700x631
2026-12-02 09:07:02 UTC  READINGS  places=44 letters=88 seen_sha256=3574d8517a510de5b358b0d8a1d60d50bdf61e11d9fbb03f4786ff09bb0c94f7
2026-12-02 09:07:38 UTC  CROP  P02 P02_c02.jpg scan_box=1250,481,1388,617 size=700x690 on=G01
2026-12-02 09:07:38 UTC  CROP  P44 P44_c02.jpg scan_box=1068,2221,1106,2256 size=700x645 on=page.jpg
2026-12-02 09:10:18 UTC  APPLY  places=44 changed=7 page_sha256=c43ed76f4d9a452deda02fd9a429f0fcb8deea93152983a44608c827372ae3ae answers_sha256=56fb9a12cda2728c3cfed46ddbc1d6e6a4878b80fe89a854d081a2024bf09e0a unknown_commands=0
2026-12-02 09:10:18 UTC  DONE  all conditions hold
2026-12-02 09:15:20 UTC  DONE  all conditions hold
```
