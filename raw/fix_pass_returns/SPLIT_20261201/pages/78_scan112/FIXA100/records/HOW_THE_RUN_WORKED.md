# How the run worked: FIXA100_78_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA100_78_112

Page: cote 78, scan 112. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:24:44 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=20
2026-12-01 15:25:06 UTC  CROP  P01 P01_c01.jpg scan_box=350,125,680,196 size=700x151
2026-12-01 15:25:06 UTC  CROP  P01 P01_c02.jpg scan_box=349,203,805,278 size=700x115
2026-12-01 15:25:06 UTC  CROP  P02 P02_c01.jpg scan_box=360,421,533,496 size=700x303
2026-12-01 15:25:06 UTC  CROP  P04 P04_c01.jpg scan_box=216,497,704,585 size=700x126
2026-12-01 15:25:06 UTC  CROP  P05 P05_c01.jpg scan_box=875,488,1397,578 size=700x121
2026-12-01 15:25:06 UTC  CROP  P07 P07_c01.jpg scan_box=602,592,823,675 size=700x263
2026-12-01 15:25:06 UTC  CROP  P08 P08_c01.jpg scan_box=641,659,772,739 size=700x427
2026-12-01 15:25:06 UTC  CROP  P08 P08_c02.jpg scan_box=1350,675,1518,749 size=700x308
2026-12-01 15:25:06 UTC  CROP  P09 P09_c01.jpg scan_box=366,744,685,832 size=700x193
2026-12-01 15:25:06 UTC  CROP  P09 P09_c02.jpg scan_box=704,745,936,829 size=700x253
2026-12-01 15:25:06 UTC  CROP  P09 P09_c03.jpg scan_box=382,819,664,894 size=700x186
2026-12-01 15:25:06 UTC  CROP  P09 P09_c04.jpg scan_box=720,810,1018,896 size=700x202
2026-12-01 15:25:06 UTC  CROP  P11 P11_c01.jpg scan_box=1438,886,1644,997 size=700x377
2026-12-01 15:25:06 UTC  CROP  P12 P12_c01.jpg scan_box=784,1007,939,1129 size=700x551
2026-12-01 15:25:06 UTC  CROP  P13 P13_c01.jpg scan_box=1352,992,1475,1134 size=606x700
2026-12-01 15:25:06 UTC  CROP  P14 P14_c01.jpg scan_box=1525,996,1669,1113 size=700x569
2026-12-01 15:25:06 UTC  CROP  P15 P15_c01.jpg scan_box=239,1116,376,1231 size=700x588
2026-12-01 15:25:06 UTC  CROP  P18 P18_c01.jpg scan_box=333,1293,550,1390 size=700x313
2026-12-01 15:25:06 UTC  CROP  P20 P20_c01.jpg scan_box=697,1449,807,1527 size=700x496
2026-12-01 15:25:06 UTC  CROP  P21 P21_c01.jpg scan_box=1031,1427,1180,1521 size=700x442
2026-12-01 15:25:07 UTC  CROP  P22 P22_c01.jpg scan_box=223,1572,463,1664 size=700x268
2026-12-01 15:25:07 UTC  CROP  P23 P23_c01.jpg scan_box=643,1557,974,1647 size=700x190
2026-12-01 15:25:07 UTC  CROP  P24 P24_c01.jpg scan_box=223,1654,467,1748 size=700x270
2026-12-01 15:25:07 UTC  CROP  P24 P24_c02.jpg scan_box=504,1653,809,1721 size=700x156
2026-12-01 15:25:07 UTC  CROP  P24 P24_c03.jpg scan_box=500,1715,801,1773 size=700x135
2026-12-01 15:25:07 UTC  CROP  P24 P24_c04.jpg scan_box=846,1643,1191,1717 size=700x150
2026-12-01 15:25:07 UTC  CROP  P24 P24_c05.jpg scan_box=847,1712,1187,1771 size=700x121
2026-12-01 15:25:07 UTC  CROP  P24 P24_c06.jpg scan_box=1243,1638,1538,1726 size=700x209
2026-12-01 15:25:07 UTC  CROP  P24 P24_c07.jpg scan_box=1255,1711,1580,1772 size=700x131
2026-12-01 15:25:07 UTC  CROP  P25 P25_c01.jpg scan_box=515,1827,784,1910 size=700x216
2026-12-01 15:25:07 UTC  CROP  P25 P25_c02.jpg scan_box=507,1908,788,1982 size=700x184
2026-12-01 15:25:07 UTC  CROP  P25 P25_c03.jpg scan_box=1000,1827,1284,1901 size=700x182
2026-12-01 15:25:07 UTC  CROP  P25 P25_c04.jpg scan_box=1013,1901,1284,1977 size=700x196
2026-12-01 15:25:07 UTC  CROP  P26 P26_c01.jpg scan_box=366,2071,789,2139 size=700x113
2026-12-01 15:25:07 UTC  CROP  P26 P26_c02.jpg scan_box=363,2141,808,2214 size=700x115
2026-12-01 15:25:07 UTC  CROP  P26 P26_c03.jpg scan_box=880,2063,1261,2131 size=700x125
2026-12-01 15:25:07 UTC  CROP  P26 P26_c04.jpg scan_box=880,2133,1298,2215 size=700x137
2026-12-01 15:25:07 UTC  CROP  P26 P26_c05.jpg scan_box=1360,2053,1596,2138 size=700x252
2026-12-01 15:25:07 UTC  CROP  P26 P26_c06.jpg scan_box=1358,2149,1648,2218 size=700x167
2026-12-01 15:26:07 UTC  READINGS  places=20 letters=30 seen_sha256=e0e4e8cf4c9ac90adeb57c1d2a3843e328a613b7aa6818fb7a7e8d1ad1838d9b
2026-12-01 15:26:41 UTC  CROP  P04 P04_c02.jpg scan_box=210,505,311,583 size=700x541
2026-12-01 15:26:41 UTC  CROP  P13 P13_c02.jpg scan_box=1358,985,1499,1147 size=609x700
2026-12-01 15:26:41 UTC  CROP  P15 P15_c02.jpg scan_box=293,1127,382,1187 size=700x472
2026-12-01 15:26:41 UTC  CROP  P24 P24_c08.jpg scan_box=1255,1723,1362,1763 size=700x262
2026-12-01 15:26:41 UTC  CROP  P26 P26_c07.jpg scan_box=1360,2067,1450,2134 size=700x521
2026-12-01 15:26:41 UTC  CROP  P26 P26_c08.jpg scan_box=1501,2069,1557,2130 size=643x700
2026-12-01 15:26:41 UTC  CROP  P26 P26_c09.jpg scan_box=1493,2171,1602,2212 size=700x263
2026-12-01 15:26:41 UTC  CROP  P08 P08_c03.jpg scan_box=1256,584,1600,660 size=700x155
2026-12-01 15:30:49 UTC  APPLY  places=20 changed=8 page_sha256=93f19649d96725b1e50c729381b4d17eef63aec73e60bfff7cf7430997a27d63 answers_sha256=749b34b721d476502115a712e94d36424b569b2a17e6be00f2c11b1287f3d776 unknown_commands=0
2026-12-01 15:30:49 UTC  DONE  all conditions hold
2026-12-01 15:45:44 UTC  APPLY  places=20 changed=8 page_sha256=93f19649d96725b1e50c729381b4d17eef63aec73e60bfff7cf7430997a27d63 answers_sha256=f177f36cb8bf8260ac1c5a68ac3d753ff91ffc0927bd7b60b9f0802149536560 unknown_commands=0
2026-12-01 15:45:57 UTC  DONE  all conditions hold
2026-12-01 15:48:52 UTC  DONE  all conditions hold
```
