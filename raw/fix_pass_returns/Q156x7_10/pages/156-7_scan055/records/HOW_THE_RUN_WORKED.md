# How the run worked: Q156x7_10_156-7_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_10_156-7_055

Page: cote 156-7, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 08:49:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 41 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

41 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 12 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 7 |
| PAGE | 8 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 33 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 21 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:39:12 UTC  PLACES  places=41 pictures=6 his=3 placed_by_map=40
2026-12-03 08:41:49 UTC  CROP  P01 P01_c01.jpg scan_box=312,77,406,191 size=577x700
2026-12-03 08:41:49 UTC  CROP  P02 P02_c01.jpg scan_box=1134,167,1529,260 size=700x165
2026-12-03 08:41:49 UTC  CROP  P03 P03_c01.jpg scan_box=659,341,845,447 size=700x399
2026-12-03 08:41:49 UTC  CROP  P04 P04_c01.jpg scan_box=314,445,415,521 size=700x527
2026-12-03 08:41:50 UTC  CROP  P05 P05_c01.jpg scan_box=566,540,714,639 size=700x468
2026-12-03 08:41:50 UTC  CROP  P05 P05_c02.jpg scan_box=1380,545,1609,634 size=700x272
2026-12-03 08:41:50 UTC  CROP  P06 P06_c01.jpg scan_box=179,606,531,726 size=700x239
2026-12-03 08:41:50 UTC  CROP  P07 P07_c01.jpg scan_box=527,645,873,745 size=700x202
2026-12-03 08:41:50 UTC  CROP  P08 P08_c01.jpg scan_box=278,814,477,875 size=700x215 on=G03
2026-12-03 08:41:50 UTC  CROP  P10 P10_c01.jpg scan_box=861,840,1139,932 size=700x232
2026-12-03 08:41:50 UTC  CROP  P11 P11_c01.jpg scan_box=439,952,567,1020 size=700x372
2026-12-03 08:41:51 UTC  CROP  P12 P12_c01.jpg scan_box=1558,915,1662,1008 size=700x626
2026-12-03 08:41:51 UTC  CROP  P13 P13_c01.jpg scan_box=664,1084,833,1157 size=700x302
2026-12-03 08:41:51 UTC  CROP  P13 P13_c02.jpg scan_box=813,1081,970,1155 size=700x330
2026-12-03 08:41:51 UTC  CROP  P14 P14_c01.jpg scan_box=841,1319,967,1392 size=700x406
2026-12-03 08:41:51 UTC  CROP  P15 P15_c01.jpg scan_box=311,1460,389,1533 size=700x655
2026-12-03 08:41:51 UTC  CROP  P17 P17_c01.jpg scan_box=1422,1433,1572,1488 size=700x257
2026-12-03 08:41:52 UTC  CROP  P18 P18_c01.jpg scan_box=728,1511,1009,1592 size=700x202
2026-12-03 08:41:52 UTC  CROP  P19 P19_c01.jpg scan_box=1139,1510,1381,1577 size=700x194
2026-12-03 08:41:52 UTC  CROP  P20 P20_c01.jpg scan_box=1417,1474,1652,1538 size=700x191
2026-12-03 08:41:52 UTC  CROP  P21 P21_c01.jpg scan_box=1055,1580,1226,1652 size=700x295
2026-12-03 08:41:52 UTC  CROP  P22 P22_c01.jpg scan_box=784,1632,979,1711 size=700x284
2026-12-03 08:41:52 UTC  CROP  P23 P23_c01.jpg scan_box=1052,1638,1122,1717 size=620x700
2026-12-03 08:41:52 UTC  CROP  P24 P24_c01.jpg scan_box=435,1760,601,1815 size=700x232
2026-12-03 08:41:53 UTC  CROP  P26 P26_c01.jpg scan_box=982,1717,1180,1779 size=700x219
2026-12-03 08:41:53 UTC  CROP  P27 P27_c01.jpg scan_box=1488,1662,1657,1746 size=700x348
2026-12-03 08:41:53 UTC  CROP  P28 P28_c01.jpg scan_box=459,1814,703,1871 size=700x164
2026-12-03 08:41:53 UTC  CROP  P30 P30_c01.jpg scan_box=704,1867,846,1931 size=700x315
2026-12-03 08:41:53 UTC  CROP  P31 P31_c01.jpg scan_box=1277,1806,1512,1871 size=700x194
2026-12-03 08:41:53 UTC  CROP  P32 P32_c01.jpg scan_box=959,1928,1254,2019 size=700x216
2026-12-03 08:41:54 UTC  CROP  P33 P33_c01.jpg scan_box=286,2057,401,2108 size=700x310
2026-12-03 08:41:54 UTC  CROP  P34 P34_c01.jpg scan_box=1148,2000,1210,2063 size=689x700
2026-12-03 08:41:54 UTC  CROP  P37 P37_c01.jpg scan_box=546,2169,657,2227 size=700x366
2026-12-03 08:41:54 UTC  CROP  P38 P38_c01.jpg scan_box=252,2224,368,2298 size=700x447
2026-12-03 08:41:54 UTC  CROP  P39 P39_c01.jpg scan_box=787,2211,886,2271 size=700x424
2026-12-03 08:41:54 UTC  CROP  P40 P40_c01.jpg scan_box=1020,2205,1097,2269 size=700x582
2026-12-03 08:41:54 UTC  CROP  P43 P43_c01.jpg scan_box=135,1311,395,1526 size=700x579 on=page.jpg
2026-12-03 08:41:55 UTC  CROP  P44 P44_c01.jpg scan_box=171,1123,399,1307 size=700x565 on=page.jpg
2026-12-03 08:41:55 UTC  CROP  P45 P45_c01.jpg scan_box=35,83,219,275 size=671x700 on=page.jpg
2026-12-03 08:44:16 UTC  READINGS  places=41 letters=80 seen_sha256=e3b8500320933cec8de0f72c977022adee73c1178f15c636e3bd4b12a3ac5890
2026-12-03 08:45:55 UTC  CROP  P13 P13_c03.jpg scan_box=1375,1226,1657,1289 size=700x156
2026-12-03 08:45:55 UTC  CROP  P19 P19_c02.jpg scan_box=1355,1513,1459,1578 size=700x438
2026-12-03 08:45:55 UTC  CROP  P20 P20_c02.jpg scan_box=1496,1469,1628,1521 size=700x276
2026-12-03 08:45:55 UTC  CROP  P44 P44_c02.jpg scan_box=39,91,219,271 size=700x700 on=page.jpg
2026-12-03 08:45:55 UTC  CROP  P45 P45_c02.jpg scan_box=131,1311,395,1526 size=700x570 on=page.jpg
2026-12-03 08:45:55 UTC  CROP  X01 X01_c01.jpg scan_box=936,2071,1085,2156 size=700x399 on=G06
2026-12-03 08:49:55 UTC  APPLY  places=41 changed=17 page_sha256=7045fb10e2163f51c5270a15782a68947de2b450f9eb9274b606fa0c93d9420e answers_sha256=91755468284de0030b760ba3213ba83ba28a7ac6917a62b23c91b04d1e578dfe unknown_commands=0
2026-12-03 08:49:55 UTC  DONE  all conditions hold
```
