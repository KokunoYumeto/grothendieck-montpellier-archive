# How the run worked: FIXA84_77_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA84_77_112

Page: cote 77, scan 112. Written by tools/done.py from out/progress.log, 2026-12-01 15:32:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:24:16 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=16
2026-12-01 15:25:01 UTC  CROP  P01 P01_c01.jpg scan_box=558,133,842,258 size=700x308
2026-12-01 15:25:01 UTC  CROP  P01 P01_c02.jpg scan_box=910,126,1180,249 size=700x319
2026-12-01 15:25:01 UTC  CROP  P01 P01_c03.jpg scan_box=1422,171,1672,263 size=700x258
2026-12-01 15:25:02 UTC  CROP  P02 P02_c01.jpg scan_box=909,252,1233,371 size=700x257
2026-12-01 15:25:02 UTC  CROP  P04 P04_c01.jpg scan_box=1506,409,1652,505 size=700x460
2026-12-01 15:25:02 UTC  CROP  P05 P05_c01.jpg scan_box=263,512,730,643 size=700x196
2026-12-01 15:25:02 UTC  CROP  P05 P05_c02.jpg scan_box=1204,491,1619,631 size=700x236
2026-12-01 15:25:02 UTC  CROP  P05 P05_c03.jpg scan_box=969,642,1435,737 size=700x143
2026-12-01 15:25:15 UTC  CROP  P06 P06_c01.jpg scan_box=1229,735,1576,829 size=700x190
2026-12-01 15:25:15 UTC  CROP  P06 P06_c02.jpg scan_box=567,843,883,949 size=700x235
2026-12-01 15:25:15 UTC  CROP  P06 P06_c03.jpg scan_box=923,838,1174,936 size=700x273
2026-12-01 15:25:15 UTC  CROP  P06 P06_c04.jpg scan_box=264,979,655,1083 size=700x186
2026-12-01 15:25:16 UTC  CROP  P06 P06_c05.jpg scan_box=1014,953,1469,1027 size=700x114
2026-12-01 15:25:16 UTC  CROP  P06 P06_c06.jpg scan_box=578,1055,1012,1158 size=700x166
2026-12-01 15:25:16 UTC  CROP  P07 P07_c01.jpg scan_box=492,1310,803,1391 size=700x182
2026-12-01 15:25:16 UTC  CROP  P08 P08_c01.jpg scan_box=1088,1284,1325,1373 size=700x263
2026-12-01 15:25:16 UTC  CROP  P08 P08_c02.jpg scan_box=738,1380,938,1457 size=700x270
2026-12-01 15:25:35 UTC  CROP  P10 P10_c01.jpg scan_box=660,1545,951,1622 size=700x185
2026-12-01 15:25:35 UTC  CROP  P11 P11_c01.jpg scan_box=639,1602,827,1675 size=700x272
2026-12-01 15:25:35 UTC  CROP  P11 P11_c02.jpg scan_box=843,1585,1257,1667 size=700x139
2026-12-01 15:25:35 UTC  CROP  P13 P13_c01.jpg scan_box=452,1724,909,1831 size=700x164
2026-12-01 15:25:35 UTC  CROP  P13 P13_c02.jpg scan_box=917,1688,1396,1795 size=700x156
2026-12-01 15:25:35 UTC  CROP  P14 P14_c01.jpg scan_box=1143,1769,1308,1851 size=700x348
2026-12-01 15:25:35 UTC  CROP  P15 P15_c01.jpg scan_box=456,1870,972,2004 size=700x182
2026-12-01 15:25:35 UTC  CROP  P15 P15_c02.jpg scan_box=963,1865,1318,1988 size=700x243
2026-12-01 15:25:35 UTC  CROP  P15 P15_c03.jpg scan_box=1331,1834,1669,1936 size=700x211
2026-12-01 15:25:52 UTC  CROP  P16 P16_c01.jpg scan_box=249,1962,979,2058 size=700x92
2026-12-01 15:25:52 UTC  CROP  P17 P17_c01.jpg scan_box=563,2096,812,2193 size=700x273
2026-12-01 15:25:52 UTC  CROP  P17 P17_c02.jpg scan_box=827,2049,1243,2156 size=700x180
2026-12-01 15:25:52 UTC  CROP  P17 P17_c03.jpg scan_box=1213,2035,1435,2146 size=700x350
2026-12-01 15:25:52 UTC  CROP  P17 P17_c04.jpg scan_box=900,2146,1190,2224 size=700x188
2026-12-01 15:25:52 UTC  CROP  P18 P18_c01.jpg scan_box=471,2245,590,2350 size=700x618
2026-12-01 15:25:52 UTC  CROP  P19 P19_c01.jpg scan_box=602,2229,1141,2316 size=700x113
2026-12-01 15:25:52 UTC  CROP  P19 P19_c02.jpg scan_box=1137,2224,1582,2292 size=700x107
2026-12-01 15:25:52 UTC  CROP  P19 P19_c03.jpg scan_box=705,2290,1098,2343 size=700x94
2026-12-01 15:25:52 UTC  CROP  P19 P19_c04.jpg scan_box=1106,2288,1561,2338 size=700x77
2026-12-01 15:26:20 UTC  CROP  P11 P11_c03.jpg scan_box=943,1585,1030,1643 size=700x467
2026-12-01 15:26:20 UTC  CROP  P11 P11_c04.jpg scan_box=1162,1571,1264,1627 size=700x384
2026-12-01 15:26:20 UTC  CROP  P07 P07_c02.jpg scan_box=448,1142,985,1285 size=700x186
2026-12-01 15:26:20 UTC  CROP  P06 P06_c07.jpg scan_box=1333,831,1556,934 size=700x323
2026-12-01 15:26:20 UTC  CROP  P08 P08_c03.jpg scan_box=1145,1288,1314,1354 size=700x273
2026-12-01 15:26:20 UTC  CROP  P14 P14_c02.jpg scan_box=335,1774,1318,1899 size=700x89
2026-12-01 15:27:54 UTC  READINGS  places=16 letters=28 seen_sha256=320ba6d68c27f419e45aaf954c40510c12da72f742f82774c56df4fec961fa4b
2026-12-01 15:28:46 UTC  CROP  P05 P05_c04.jpg scan_box=254,639,620,763 size=700x237
2026-12-01 15:28:46 UTC  CROP  P05 P05_c05.jpg scan_box=271,542,374,631 size=700x605
2026-12-01 15:28:46 UTC  CROP  P06 P06_c08.jpg scan_box=1405,729,1487,803 size=700x632
2026-12-01 15:28:46 UTC  CROP  P07 P07_c03.jpg scan_box=450,1147,987,1207 size=700x78
2026-12-01 15:28:46 UTC  CROP  P16 P16_c02.jpg scan_box=249,1970,736,2056 size=700x124
2026-12-01 15:28:46 UTC  CROP  P11 P11_c05.jpg scan_box=823,1572,1276,1670 size=700x151
2026-12-01 15:30:34 UTC  APPLY  places=16 changed=3 page_sha256=cc53b85549294d594c32aed94d5f8878871461ef78faff7cda8f53565e6078d0 answers_sha256=158b696835365a0da261c040bfd3719dc2748698aff8b5758f43ab202a9cd76e unknown_commands=0
2026-12-01 15:31:00 UTC  APPLY  places=16 changed=4 page_sha256=377067f57fbaaa8dd38fe0a7023a6f730e985ca9e461a3b57698fb6cf4149510 answers_sha256=f30d8e6e0565d8fbf50a14b52ccfe016f818f55c903eb6adf855f8e6fb7ba8df unknown_commands=0
2026-12-01 15:31:17 UTC  DONE  all conditions hold
2026-12-01 15:32:32 UTC  DONE  all conditions hold
```
