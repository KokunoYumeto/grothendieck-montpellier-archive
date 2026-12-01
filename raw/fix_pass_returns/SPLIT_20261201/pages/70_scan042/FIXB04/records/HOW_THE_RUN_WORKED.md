# How the run worked: FIXB04_70_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB04_70_042

Page: cote 70, scan 42. Written by tools/done.py from out/progress.log, 2026-12-01 15:49:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:20:51 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=20
2026-12-01 15:21:14 UTC  CROP  P01 P01_c01.jpg scan_box=427,75,958,174 size=700x131
2026-12-01 15:21:15 UTC  CROP  P01 P01_c02.jpg scan_box=1080,69,1459,174 size=700x194
2026-12-01 15:21:16 UTC  CROP  P01 P01_c03.jpg scan_box=1456,47,1658,166 size=700x412
2026-12-01 15:21:17 UTC  CROP  P02 P02_c01.jpg scan_box=526,248,1027,383 size=700x189
2026-12-01 15:21:17 UTC  CROP  P02 P02_c02.jpg scan_box=1312,237,1661,334 size=700x195
2026-12-01 15:21:17 UTC  CROP  P03 P03_c01.jpg scan_box=999,393,1272,487 size=700x241
2026-12-01 15:21:19 UTC  CROP  P04 P04_c01.jpg scan_box=1343,455,1475,566 size=700x589
2026-12-01 15:21:20 UTC  CROP  P05 P05_c01.jpg scan_box=211,609,571,708 size=700x192
2026-12-01 15:21:22 UTC  CROP  P08 P08_c01.jpg scan_box=465,921,812,1044 size=700x248
2026-12-01 15:21:24 UTC  CROP  P09 P09_c01.jpg scan_box=808,880,1152,971 size=700x185
2026-12-01 15:21:25 UTC  CROP  P10 P10_c01.jpg scan_box=1142,1169,1476,1329 size=700x335
2026-12-01 15:21:26 UTC  CROP  P12 P12_c01.jpg scan_box=1013,1293,1152,1402 size=700x549
2026-12-01 15:21:27 UTC  CROP  P13 P13_c01.jpg scan_box=913,1392,1133,1584 size=700x611
2026-12-01 15:21:28 UTC  CROP  P13 P13_c02.jpg scan_box=1162,1695,1542,1804 size=700x201
2026-12-01 15:21:29 UTC  CROP  P14 P14_c01.jpg scan_box=962,1804,1463,1902 size=700x137
2026-12-01 15:21:43 UTC  CROP  P13 P13_c03.jpg scan_box=1162,1400,1606,1492 size=700x145
2026-12-01 15:21:44 UTC  CROP  P13 P13_c04.jpg scan_box=1187,1568,1595,1707 size=700x238
2026-12-01 15:21:45 UTC  CROP  P14 P14_c02.jpg scan_box=786,1808,947,1889 size=700x352
2026-12-01 15:21:45 UTC  CROP  P16 P16_c01.jpg scan_box=1167,1918,1399,2030 size=700x338
2026-12-01 15:21:46 UTC  CROP  P18 P18_c01.jpg scan_box=351,2038,645,2129 size=700x217
2026-12-01 15:21:47 UTC  CROP  P19 P19_c01.jpg scan_box=649,2079,835,2151 size=700x271
2026-12-01 15:21:47 UTC  CROP  P20 P20_c01.jpg scan_box=1136,2036,1208,2136 size=504x700
2026-12-01 15:21:48 UTC  CROP  P21 P21_c01.jpg scan_box=1281,2014,1604,2113 size=700x215
2026-12-01 15:21:49 UTC  CROP  P21 P21_c02.jpg scan_box=174,2154,490,2274 size=700x266
2026-12-01 15:21:51 UTC  CROP  P22 P22_c01.jpg scan_box=622,2149,873,2236 size=700x243
2026-12-01 15:21:53 UTC  CROP  P24 P24_c01.jpg scan_box=1117,2139,1448,2241 size=700x216
2026-12-01 15:21:54 UTC  CROP  P25 P25_c01.jpg scan_box=236,2256,403,2324 size=700x285
2026-12-01 15:21:55 UTC  CROP  P26 P26_c01.jpg scan_box=787,2240,884,2329 size=700x642
2026-12-01 15:21:56 UTC  CROP  P28 P28_c01.jpg scan_box=0,2188,223,2340 size=700x477 on=page.jpg
2026-12-01 15:22:28 UTC  READINGS  places=21 letters=31 seen_sha256=1ba60734838abccc09a1b8402d5b2ba78a2bbed4d0227c0e267827a4268ff90e
2026-12-01 15:22:59 UTC  CROP  P16 P16_c02.jpg scan_box=1275,1919,1369,2020 size=651x700
2026-12-01 15:23:01 UTC  CROP  P22 P22_c02.jpg scan_box=767,2142,873,2233 size=700x601
2026-12-01 15:23:02 UTC  CROP  P18 P18_c02.jpg scan_box=530,2038,645,2113 size=700x457
2026-12-01 15:23:02 UTC  CROP  P28 P28_c02.jpg scan_box=1484,215,1668,335 size=700x457 on=page.jpg
2026-12-01 15:23:03 UTC  CROP  P13 P13_c05.jpg scan_box=1397,1687,1541,1771 size=700x408
2026-12-01 15:23:03 UTC  CROP  P10 P10_c02.jpg scan_box=1233,1171,1398,1266 size=700x403
2026-12-01 15:23:04 UTC  CROP  P21 P21_c03.jpg scan_box=1288,2015,1608,2106 size=700x199
2026-12-01 15:23:05 UTC  CROP  P02 P02_c03.jpg scan_box=937,244,1036,392 size=468x700
2026-12-01 15:24:16 UTC  APPLY  places=21 changed=7 page_sha256=ece46fde438ef425092686657413a6d31f554a0b8fccb74ea2c1774ab793453f answers_sha256=f32e0601155a9e339ba0e02f8fa2585aaf2cda7cf50bd0b5df2cc3425b9948d0 unknown_commands=0
2026-12-01 15:24:34 UTC  DONE  all conditions hold
2026-12-01 15:49:20 UTC  DONE  all conditions hold
```
