# How the run worked: FIXA68_83_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA68_83_115

Page: cote 83, scan 115. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:18:14 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=20
2026-12-01 15:18:41 UTC  CROP  P01 P01_c01.jpg scan_box=983,85,1077,172 size=700x648
2026-12-01 15:18:41 UTC  CROP  P02 P02_c01.jpg scan_box=540,241,887,312 size=700x143
2026-12-01 15:18:41 UTC  CROP  P02 P02_c02.jpg scan_box=906,211,1238,317 size=700x223
2026-12-01 15:18:41 UTC  CROP  P04 P04_c01.jpg scan_box=305,471,498,559 size=700x319
2026-12-01 15:18:41 UTC  CROP  P05 P05_c01.jpg scan_box=695,454,948,555 size=700x279
2026-12-01 15:18:42 UTC  CROP  P06 P06_c01.jpg scan_box=1342,597,1498,682 size=700x381
2026-12-01 15:18:42 UTC  CROP  P10 P10_c01.jpg scan_box=687,1002,1045,1117 size=700x225
2026-12-01 15:18:42 UTC  CROP  P10 P10_c02.jpg scan_box=1042,1042,1176,1117 size=700x392
2026-12-01 15:18:42 UTC  CROP  P12 P12_c01.jpg scan_box=1113,1142,1300,1278 size=700x509 on=G03
2026-12-01 15:18:42 UTC  CROP  P13 P13_c01.jpg scan_box=758,1392,968,1467 size=700x250
2026-12-01 15:18:42 UTC  CROP  P13 P13_c02.jpg scan_box=1095,1372,1334,1472 size=700x293
2026-12-01 15:18:42 UTC  CROP  P13 P13_c03.jpg scan_box=1407,1380,1598,1460 size=700x293
2026-12-01 15:18:42 UTC  CROP  P14 P14_c01.jpg scan_box=574,1461,837,1555 size=700x250
2026-12-01 15:18:42 UTC  CROP  P14 P14_c02.jpg scan_box=834,1457,1100,1548 size=700x239
2026-12-01 15:18:42 UTC  CROP  P16 P16_c01.jpg scan_box=602,1607,697,1666 size=700x435
2026-12-01 15:18:42 UTC  CROP  P17 P17_c01.jpg scan_box=730,1608,941,1706 size=700x325
2026-12-01 15:18:42 UTC  CROP  P17 P17_c02.jpg scan_box=956,1610,1200,1701 size=700x261
2026-12-01 15:18:42 UTC  CROP  P20 P20_c01.jpg scan_box=350,1857,613,1960 size=700x274
2026-12-01 15:18:42 UTC  CROP  P21 P21_c01.jpg scan_box=703,1800,899,1858 size=700x207
2026-12-01 15:18:42 UTC  CROP  P22 P22_c01.jpg scan_box=373,1973,562,2051 size=700x289
2026-12-01 15:18:42 UTC  CROP  P24 P24_c01.jpg scan_box=664,2053,764,2144 size=700x637
2026-12-01 15:18:42 UTC  CROP  P25 P25_c01.jpg scan_box=1002,2029,1200,2130 size=700x357
2026-12-01 15:18:42 UTC  CROP  P28 P28_c01.jpg scan_box=622,2207,1069,2326 size=700x186
2026-12-01 15:18:42 UTC  CROP  P28 P28_c02.jpg scan_box=1213,2193,1528,2316 size=700x273
2026-12-01 15:18:42 UTC  CROP  P29 P29_c01.jpg scan_box=15,1546,487,1894 size=700x516 on=page.jpg
2026-12-01 15:18:59 UTC  CROP  P03 P03_c01.jpg scan_box=478,351,661,447 size=700x367
2026-12-01 15:18:59 UTC  CROP  P07 P07_c01.jpg scan_box=299,687,583,808 size=700x298
2026-12-01 15:18:59 UTC  CROP  P10 P10_c03.jpg scan_box=313,1002,625,1121 size=700x267
2026-12-01 15:18:59 UTC  CROP  P12 P12_c02.jpg scan_box=1097,1135,1310,1233 size=700x322 on=G02
2026-12-01 15:18:59 UTC  CROP  P23 P23_c01.jpg scan_box=994,1956,1176,2050 size=700x362
2026-12-01 15:18:59 UTC  CROP  P28 P28_c03.jpg scan_box=1207,2196,1342,2274 size=700x404
2026-12-01 15:18:59 UTC  CROP  P28 P28_c04.jpg scan_box=1210,2256,1322,2328 size=700x450
2026-12-01 15:18:59 UTC  CROP  P29 P29_c02.jpg scan_box=15,1395,662,1914 size=700x562 on=page.jpg
2026-12-01 15:19:37 UTC  READINGS  places=21 letters=36 seen_sha256=2daefdad7b399205dde918e3790a833c8e380cf12c2a9f7190a0cc66ee6fce9d
2026-12-01 15:20:11 UTC  CROP  P20 P20_c02.jpg scan_box=900,1724,1484,1830 size=700x127
2026-12-01 15:20:11 UTC  CROP  P20 P20_c03.jpg scan_box=356,1854,465,1972 size=647x700
2026-12-01 15:20:11 UTC  CROP  P23 P23_c02.jpg scan_box=990,1960,1159,2035 size=700x311
2026-12-01 15:20:11 UTC  CROP  P02 P02_c03.jpg scan_box=1052,226,1239,308 size=700x307
2026-12-01 15:20:12 UTC  CROP  P13 P13_c04.jpg scan_box=1093,1376,1177,1457 size=700x675
2026-12-01 15:20:12 UTC  CROP  P28 P28_c05.jpg scan_box=632,2217,726,2311 size=700x700
2026-12-01 15:21:17 UTC  APPLY  places=21 changed=11 page_sha256=368360ab81c276631d809df54fa3858c1738333a04f2219f62f0b100568bc5ad answers_sha256=1f8da8f3268eb9f1321d6bfad52f49df4899678766b03cd2ee1cd3b79b859ea3 unknown_commands=0
2026-12-01 15:21:18 UTC  DONE  all conditions hold
2026-12-01 15:39:39 UTC  DONE  all conditions hold
```
