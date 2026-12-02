# How the run worked: Q93_13_93_215

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_13_93_215

Page: cote 93, scan 215. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 8 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 12 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:58 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=33
2026-12-02 09:25:34 UTC  CROP  P01 P01_c01.jpg scan_box=757,49,1177,141 size=700x153
2026-12-02 09:25:34 UTC  CROP  P03 P03_c01.jpg scan_box=1676,43,2129,199 size=700x241
2026-12-02 09:25:34 UTC  CROP  P05 P05_c01.jpg scan_box=985,217,1225,285 size=700x198
2026-12-02 09:25:34 UTC  CROP  P06 P06_c01.jpg scan_box=62,293,320,539 size=700x667
2026-12-02 09:25:34 UTC  CROP  P07 P07_c01.jpg scan_box=107,520,453,659 size=700x281
2026-12-02 09:25:34 UTC  CROP  P09 P09_c01.jpg scan_box=453,438,969,808 size=700x502
2026-12-02 09:25:34 UTC  CROP  P09 P09_c02.jpg scan_box=955,598,1312,791 size=700x378
2026-12-02 09:25:35 UTC  CROP  P09 P09_c03.jpg scan_box=1196,356,1725,577 size=700x292
2026-12-02 09:25:35 UTC  CROP  P09 P09_c04.jpg scan_box=1681,280,2101,534 size=700x423
2026-12-02 09:25:35 UTC  CROP  P09 P09_c05.jpg scan_box=1277,617,1567,816 size=700x480
2026-12-02 09:25:35 UTC  CROP  P09 P09_c06.jpg scan_box=1564,560,2114,815 size=700x325
2026-12-02 09:25:35 UTC  CROP  P11 P11_c01.jpg scan_box=1605,804,1725,887 size=700x484
2026-12-02 09:25:35 UTC  CROP  P13 P13_c01.jpg scan_box=370,889,455,986 size=613x700
2026-12-02 09:25:36 UTC  CROP  P15 P15_c01.jpg scan_box=710,884,820,962 size=700x496
2026-12-02 09:25:36 UTC  CROP  P16 P16_c01.jpg scan_box=906,889,1494,1032 size=700x170
2026-12-02 09:25:36 UTC  CROP  P17 P17_c01.jpg scan_box=1011,1032,1093,1106 size=700x632
2026-12-02 09:25:36 UTC  CROP  P19 P19_c01.jpg scan_box=1755,981,2071,1080 size=700x219
2026-12-02 09:25:36 UTC  CROP  P21 P21_c01.jpg scan_box=1546,1050,1680,1148 size=700x512
2026-12-02 09:25:36 UTC  CROP  P23 P23_c01.jpg scan_box=735,1135,933,1224 size=700x315
2026-12-02 09:25:37 UTC  CROP  P24 P24_c01.jpg scan_box=978,1207,1293,1310 size=700x229
2026-12-02 09:25:37 UTC  CROP  P26 P26_c01.jpg scan_box=1382,1287,1690,1374 size=700x198
2026-12-02 09:25:37 UTC  CROP  P28 P28_c01.jpg scan_box=1912,1269,2104,1350 size=700x295
2026-12-02 09:25:37 UTC  CROP  P28 P28_c02.jpg scan_box=134,1393,351,1461 size=700x219
2026-12-02 09:25:37 UTC  CROP  P29 P29_c01.jpg scan_box=1361,1351,1583,1420 size=700x218 on=G04
2026-12-02 09:25:37 UTC  CROP  P30 P30_c01.jpg scan_box=1738,1347,2076,1412 size=700x135
2026-12-02 09:25:38 UTC  CROP  P31 P31_c01.jpg scan_box=730,1415,1105,1498 size=700x155
2026-12-02 09:25:38 UTC  CROP  P32 P32_c01.jpg scan_box=1366,1399,1790,1489 size=700x149
2026-12-02 09:25:38 UTC  CROP  P33 P33_c01.jpg scan_box=419,1469,586,1558 size=700x373
2026-12-02 09:25:38 UTC  CROP  P34 P34_c01.jpg scan_box=1523,1448,1578,1521 size=527x700
2026-12-02 09:25:38 UTC  CROP  P35 P35_c01.jpg scan_box=1621,1446,1735,1521 size=700x461
2026-12-02 09:25:38 UTC  CROP  P36 P36_c01.jpg scan_box=310,1539,641,1621 size=700x173
2026-12-02 09:25:39 UTC  CROP  P36 P36_c02.jpg scan_box=655,1516,962,1631 size=700x262
2026-12-02 09:25:39 UTC  CROP  P36 P36_c03.jpg scan_box=904,1508,1222,1624 size=700x255
2026-12-02 09:25:39 UTC  CROP  P36 P36_c04.jpg scan_box=1419,1513,1901,1672 size=700x231
2026-12-02 09:25:39 UTC  CROP  P37 P37_c01.jpg scan_box=11,1427,266,1637 size=700x576 on=page.jpg
2026-12-02 09:27:06 UTC  CROP  P34 P34_c02.jpg scan_box=1457,1461,1543,1517 size=700x456
2026-12-02 09:27:06 UTC  CROP  P35 P35_c02.jpg scan_box=1557,1458,1655,1518 size=700x429
2026-12-02 09:28:53 UTC  READINGS  places=29 letters=57 seen_sha256=2360f79d5ecae33db4688127668c56cf719e768708a96779ecea6ca90b3ee1a8
2026-12-02 09:36:14 UTC  APPLY  places=29 changed=12 page_sha256=840806366774df9bf24681f0d80057785a2257e223bb86571d9741d3ed222dd3 answers_sha256=5317478c598115583d96306e406dee1ca3e9d86737dab583396335e952f22579 unknown_commands=0
2026-12-02 09:36:15 UTC  DONE  all conditions hold
2026-12-02 09:38:41 UTC  APPLY  places=29 changed=13 page_sha256=18ba7cc4d54768e86f81cb8215be8a187965132d278ed249e92d05318b5990a1 answers_sha256=028ac0955c2ce0f3b1028f7ff8b1d609fcb21d16b6c825f20aed765ce5466f5a unknown_commands=0
2026-12-02 09:38:41 UTC  DONE  all conditions hold
2026-12-02 09:42:02 UTC  DONE  all conditions hold
```
