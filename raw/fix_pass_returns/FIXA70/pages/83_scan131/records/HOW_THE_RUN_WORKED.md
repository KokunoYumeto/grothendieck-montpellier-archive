# How the run worked: FIXA70_83_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA70_83_131

Page: cote 83, scan 131. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:57:26 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=0
2026-12-01 10:58:52 UTC  CROP  P01 P01_c01.jpg scan_box=828,191,1191,283 size=700x177 on=page
2026-12-01 10:58:58 UTC  CROP  P01 P01_c02.jpg scan_box=920,298,1267,383 size=700x171 on=page
2026-12-01 10:59:00 UTC  CROP  P01 P01_c03.jpg scan_box=1051,358,1645,446 size=700x104 on=page
2026-12-01 10:59:01 UTC  CROP  P01 P01_c04.jpg scan_box=920,442,1625,582 size=700x139 on=page
2026-12-01 10:59:03 UTC  CROP  P02 P02_c01.jpg scan_box=402,629,705,761 size=700x305 on=page
2026-12-01 10:59:04 UTC  CROP  P02 P02_c02.jpg scan_box=705,629,1187,757 size=700x186 on=page
2026-12-01 10:59:05 UTC  CROP  P31 P31_c01.jpg scan_box=1179,573,1653,793 size=700x325 on=page
2026-12-01 10:59:08 UTC  CROP  P03 P03_c01.jpg scan_box=773,923,886,1004 size=700x502
2026-12-01 10:59:10 UTC  CROP  P03 P03_c02.jpg scan_box=1401,910,1642,1016 size=700x308
2026-12-01 10:59:14 UTC  CROP  P06 P06_c01.jpg scan_box=1141,1249,1387,1330 size=700x230
2026-12-01 10:59:19 UTC  CROP  P07 P07_c01.jpg scan_box=1410,1255,1499,1324 size=700x543
2026-12-01 10:59:22 UTC  CROP  P08 P08_c01.jpg scan_box=626,1340,718,1409 size=700x525
2026-12-01 10:59:25 UTC  CROP  P09 P09_c01.jpg scan_box=794,1331,936,1421 size=700x444
2026-12-01 10:59:28 UTC  CROP  P09 P09_c02.jpg scan_box=1191,1318,1459,1399 size=700x212
2026-12-01 10:59:30 UTC  CROP  P10 P10_c01.jpg scan_box=616,1423,724,1491 size=700x441
2026-12-01 10:59:31 UTC  CROP  P11 P11_c01.jpg scan_box=580,1639,693,1715 size=700x471 on=G05
2026-12-01 10:59:32 UTC  CROP  P11 P11_c02.jpg scan_box=955,1633,1358,1715 size=700x142 on=G05
2026-12-01 10:59:54 UTC  CROP  P01 P01_c05.jpg scan_box=1433,218,1567,295 size=700x402
2026-12-01 10:59:57 UTC  CROP  P12 P12_c01.jpg scan_box=968,1693,1125,1757 size=700x285
2026-12-01 10:59:58 UTC  CROP  P13 P13_c01.jpg scan_box=1166,1739,1341,1815 size=700x304
2026-12-01 11:00:00 UTC  CROP  P14 P14_c01.jpg scan_box=214,1935,297,2020 size=684x700
2026-12-01 11:00:02 UTC  CROP  P15 P15_c01.jpg scan_box=289,1929,387,2030 size=679x700
2026-12-01 11:00:03 UTC  CROP  P16 P16_c01.jpg scan_box=1100,1918,1196,2000 size=700x598
2026-12-01 11:00:07 UTC  CROP  P17 P17_c01.jpg scan_box=205,2069,279,2156 size=595x700
2026-12-01 11:00:10 UTC  CROP  P18 P18_c01.jpg scan_box=280,2056,397,2149 size=700x556
2026-12-01 11:00:12 UTC  CROP  P19 P19_c01.jpg scan_box=897,2032,1129,2118 size=700x259
2026-12-01 11:00:15 UTC  CROP  P20 P20_c01.jpg scan_box=1118,2026,1200,2102 size=700x649
2026-12-01 11:00:17 UTC  CROP  P22 P22_c01.jpg scan_box=825,2115,931,2190 size=700x495
2026-12-01 11:00:21 UTC  CROP  P23 P23_c01.jpg scan_box=1009,2106,1122,2180 size=700x458
2026-12-01 11:00:28 UTC  CROP  P24 P24_c01.jpg scan_box=198,2174,289,2252 size=700x600
2026-12-01 11:00:34 UTC  CROP  P25 P25_c01.jpg scan_box=296,2168,390,2245 size=700x573
2026-12-01 11:01:33 UTC  CROP  P26 P26_c01.jpg scan_box=1228,2129,1377,2247 size=700x554
2026-12-01 11:01:33 UTC  CROP  P27 P27_c01.jpg scan_box=870,2230,1116,2308 size=700x222
2026-12-01 11:01:34 UTC  CROP  P28 P28_c01.jpg scan_box=207,2250,286,2332 size=674x700
2026-12-01 11:01:34 UTC  CROP  P29 P29_c01.jpg scan_box=298,2269,395,2340 size=700x512
2026-12-01 11:01:34 UTC  CROP  P30 P30_c01.jpg scan_box=1410,2268,1503,2341 size=700x549
2026-12-01 11:01:34 UTC  CROP  P31 P31_c02.jpg scan_box=3,2211,203,2347 size=700x476 on=page
2026-12-01 11:01:35 UTC  CROP  P05 P05_c01.jpg scan_box=830,1233,1075,1331 size=700x280
2026-12-01 11:01:35 UTC  CROP  P01 P01_c06.jpg scan_box=354,362,1064,454 size=700x91 on=page
2026-12-01 11:01:35 UTC  CROP  P01 P01_c07.jpg scan_box=358,462,948,578 size=700x138 on=page
2026-12-01 11:01:36 UTC  CROP  P21 P21_c01.jpg scan_box=454,2092,750,2201 size=700x258
2026-12-01 11:01:36 UTC  CROP  P02 P02_c03.jpg scan_box=1214,629,1550,717 size=700x183 on=page
2026-12-01 11:04:47 UTC  READINGS  places=31 letters=53 seen_sha256=be9fbceb05faa87ffaff73c970f5c35cf3c7e8b97d59acb8e15f42a1be84b2f0
2026-12-01 11:06:05 UTC  CROP  P02 P02_c04.jpg scan_box=768,641,1099,745 size=700x220 on=page
2026-12-01 11:06:05 UTC  CROP  P23 P23_c02.jpg scan_box=952,2101,1145,2187 size=700x312 on=G05
2026-12-01 11:06:05 UTC  CROP  P27 P27_c02.jpg scan_box=1006,2231,1146,2303 size=700x360
2026-12-01 11:06:05 UTC  CROP  P13 P13_c02.jpg scan_box=1180,1774,1275,1811 size=700x273
2026-12-01 11:06:05 UTC  CROP  P31 P31_c03.jpg scan_box=1561,681,1665,785 size=700x700 on=page
2026-12-01 11:07:35 UTC  APPLY  places=31 changed=12 page_sha256=edcc7ee57456b3e1b28da3d0aa1357bd459a22b9a0584d2aefcf87c3c8a8dbba answers_sha256=a7cfa8b727770fbc2222b491f100068ecc19ef4819448a97731e19e677d640e8 unknown_commands=0
2026-12-01 11:07:36 UTC  DONE  all conditions hold
2026-12-01 11:08:10 UTC  APPLY  places=31 changed=12 page_sha256=7ce57b52c638a187e361f6b9276cd74794a4359cf91ca6f2eb71261a587e7e96 answers_sha256=4a7691a0ce2fc01732253de15a2fddb558012ef051091d30c908856e635c7cb4 unknown_commands=0
2026-12-01 11:08:10 UTC  DONE  all conditions hold
2026-12-01 15:43:49 UTC  DONE  all conditions hold
```
