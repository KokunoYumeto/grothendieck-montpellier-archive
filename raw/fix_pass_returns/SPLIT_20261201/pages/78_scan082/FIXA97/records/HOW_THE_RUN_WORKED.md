# How the run worked: FIXA97_78_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA97_78_082

Page: cote 78, scan 82. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:30:46 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=11
2026-12-01 15:31:23 UTC  CROP  P02 P02_c01.jpg scan_box=243,182,479,261 size=700x234
2026-12-01 15:31:25 UTC  CROP  P03 P03_c01.jpg scan_box=1240,148,1352,236 size=700x550
2026-12-01 15:31:27 UTC  CROP  P04 P04_c01.jpg scan_box=694,288,772,360 size=700x646
2026-12-01 15:31:27 UTC  CROP  P06 P06_c01.jpg scan_box=528,473,778,550 size=700x216
2026-12-01 15:31:28 UTC  CROP  P06 P06_c02.jpg scan_box=532,546,798,617 size=700x187
2026-12-01 15:31:29 UTC  CROP  P08 P08_c01.jpg scan_box=980,779,1252,884 size=700x270
2026-12-01 15:31:30 UTC  CROP  P09 P09_c01.jpg scan_box=279,935,607,1029 size=700x201
2026-12-01 15:31:30 UTC  CROP  P10 P10_c01.jpg scan_box=593,1032,1164,1115 size=700x102
2026-12-01 15:31:31 UTC  CROP  P11 P11_c01.jpg scan_box=412,1415,959,1510 size=700x122
2026-12-01 15:31:32 UTC  CROP  P11 P11_c02.jpg scan_box=992,1391,1244,1474 size=700x231
2026-12-01 15:31:32 UTC  CROP  P11 P11_c03.jpg scan_box=399,1498,988,1586 size=700x105
2026-12-01 15:31:34 UTC  CROP  P12 P12_c01.jpg scan_box=834,1623,1035,1705 size=700x286
2026-12-01 15:31:35 UTC  CROP  P13 P13_c01.jpg scan_box=764,1731,1024,1808 size=700x207
2026-12-01 15:31:37 UTC  CROP  P14 P14_c01.jpg scan_box=372,1866,645,1985 size=700x305
2026-12-01 15:31:38 UTC  CROP  P14 P14_c02.jpg scan_box=433,1987,767,2072 size=700x178
2026-12-01 15:31:40 UTC  CROP  P14 P14_c03.jpg scan_box=766,1986,1163,2084 size=700x173
2026-12-01 15:31:40 UTC  CROP  P14 P14_c04.jpg scan_box=442,2090,717,2165 size=700x191
2026-12-01 15:31:41 UTC  CROP  P14 P14_c05.jpg scan_box=443,2157,994,2260 size=700x131
2026-12-01 15:31:42 UTC  CROP  P15 P15_c01.jpg scan_box=1208,1914,1368,2003 size=700x389
2026-12-01 15:31:43 UTC  CROP  P16 P16_c01.jpg scan_box=1152,1878,1252,1955 size=700x539
2026-12-01 15:31:44 UTC  CROP  P17 P17_c01.jpg scan_box=1174,1962,1255,2036 size=700x640
2026-12-01 15:31:46 UTC  CROP  P18 P18_c01.jpg scan_box=1317,1951,1408,2040 size=700x685
2026-12-01 15:31:47 UTC  CROP  P19 P19_c01.jpg scan_box=1065,1824,1203,1903 size=700x401
2026-12-01 15:31:48 UTC  CROP  P20 P20_c01.jpg scan_box=1397,1824,1502,1901 size=700x513
2026-12-01 15:31:50 UTC  CROP  P21 P21_c01.jpg scan_box=1184,2106,1647,2202 size=700x145 on=G04
2026-12-01 15:31:52 UTC  CROP  P21 P21_c02.jpg scan_box=1339,2191,1681,2265 size=700x151 on=G04
2026-12-01 15:31:52 UTC  CROP  P21 P21_c03.jpg scan_box=1351,2253,1681,2342 size=700x189 on=G04
2026-12-01 15:34:31 UTC  CROP  P10 P10_c02.jpg scan_box=615,1041,722,1102 size=700x399
2026-12-01 15:34:33 UTC  CROP  P11 P11_c04.jpg scan_box=997,1392,1102,1462 size=700x467
2026-12-01 15:34:35 UTC  CROP  P14 P14_c06.jpg scan_box=630,2149,799,2224 size=700x311
2026-12-01 15:34:37 UTC  CROP  P14 P14_c07.jpg scan_box=790,2147,980,2224 size=700x284
2026-12-01 15:34:39 UTC  CROP  P21 P21_c04.jpg scan_box=1520,2202,1682,2266 size=700x277 on=G04
2026-12-01 15:34:39 UTC  CROP  P21 P21_c05.jpg scan_box=1524,2251,1682,2341 size=700x399 on=G04
2026-12-01 15:35:27 UTC  READINGS  places=18 letters=27 seen_sha256=e3315eff09b874b58d05c21baf9e8aa37fcaab28d75d9c050050b8c13e5e4ec4
2026-12-01 15:37:01 UTC  APPLY  places=18 changed=3 page_sha256=5e47f4583033fec524e9a3c4477123a853e1744d8a53b2d7e72628b3288df75b answers_sha256=017731210e89f076d7aa9bff7eaed87d9adbb0ee471840b8a65bd57c999a9eaf unknown_commands=0
2026-12-01 15:37:15 UTC  DONE  all conditions hold
2026-12-01 15:43:51 UTC  DONE  all conditions hold
```
