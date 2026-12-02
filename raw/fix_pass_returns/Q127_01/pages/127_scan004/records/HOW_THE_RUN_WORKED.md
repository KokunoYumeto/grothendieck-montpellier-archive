# How the run worked: Q127_01_127_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_01_127_004

Page: cote 127, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 49 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 52 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

49 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 10 |
| open | 16 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 25 |

| confidence | places |
|---|---|
| high | 32 |
| low | 10 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 31 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:26 UTC  PLACES  places=49 pictures=6 his=0 placed_by_map=58
2026-12-02 08:32:11 UTC  CROP  P02 P02_c01.jpg scan_box=261,145,365,234 size=700x599
2026-12-02 08:32:11 UTC  CROP  P04 P04_c01.jpg scan_box=268,235,469,305 size=700x244
2026-12-02 08:32:11 UTC  CROP  P06 P06_c01.jpg scan_box=268,425,523,494 size=700x189
2026-12-02 08:32:11 UTC  CROP  P08 P08_c01.jpg scan_box=940,383,1177,483 size=700x295
2026-12-02 08:32:12 UTC  CROP  P09 P09_c01.jpg scan_box=1199,426,1279,491 size=700x569
2026-12-02 08:32:12 UTC  CROP  P10 P10_c01.jpg scan_box=1272,419,1383,470 size=700x322
2026-12-02 08:32:12 UTC  CROP  P12 P12_c01.jpg scan_box=1210,452,1567,497 size=700x88
2026-12-02 08:32:12 UTC  CROP  P13 P13_c01.jpg scan_box=1239,308,1664,438 size=700x214
2026-12-02 08:32:12 UTC  CROP  P16 P16_c01.jpg scan_box=257,615,324,674 size=700x616
2026-12-02 08:32:12 UTC  CROP  P17 P17_c01.jpg scan_box=642,557,845,616 size=700x203
2026-12-02 08:32:12 UTC  CROP  P18 P18_c01.jpg scan_box=1176,550,1453,650 size=700x253
2026-12-02 08:32:13 UTC  CROP  P19 P19_c01.jpg scan_box=1411,539,1525,610 size=700x436
2026-12-02 08:32:13 UTC  CROP  P24 P24_c01.jpg scan_box=851,699,929,749 size=700x449
2026-12-02 08:32:13 UTC  CROP  P25 P25_c01.jpg scan_box=1378,681,1491,755 size=700x458
2026-12-02 08:32:13 UTC  CROP  P26 P26_c01.jpg scan_box=1474,678,1660,751 size=700x275
2026-12-02 08:32:13 UTC  CROP  P27 P27_c01.jpg scan_box=5,593,204,733 size=700x492 on=G01
2026-12-02 08:32:14 UTC  CROP  P28 P28_c01.jpg scan_box=34,764,210,852 size=700x350
2026-12-02 08:32:14 UTC  CROP  P29 P29_c01.jpg scan_box=813,720,880,793 size=642x700
2026-12-02 08:32:14 UTC  CROP  P30 P30_c01.jpg scan_box=1023,740,1114,811 size=700x546
2026-12-02 08:32:14 UTC  CROP  P32 P32_c01.jpg scan_box=1267,919,1465,1006 size=700x308
2026-12-02 08:32:14 UTC  CROP  P32 P32_c02.jpg scan_box=1415,908,1635,999 size=700x290
2026-12-02 08:33:02 UTC  CROP  P34 P34_c01.jpg scan_box=439,1012,763,1101 size=700x192 on=G03
2026-12-02 08:33:03 UTC  CROP  P35 P35_c01.jpg scan_box=725,946,1237,1021 size=700x103
2026-12-02 08:33:03 UTC  CROP  P36 P36_c01.jpg scan_box=310,1111,447,1212 size=700x516
2026-12-02 08:33:03 UTC  CROP  P37 P37_c01.jpg scan_box=689,1063,904,1149 size=700x280
2026-12-02 08:33:03 UTC  CROP  P40 P40_c01.jpg scan_box=263,1329,337,1381 size=700x492 on=G03
2026-12-02 08:33:03 UTC  CROP  P41 P41_c01.jpg scan_box=658,1320,920,1384 size=700x171 on=G03
2026-12-02 08:33:03 UTC  CROP  P42 P42_c01.jpg scan_box=884,1313,1095,1378 size=700x216 on=G03
2026-12-02 08:33:04 UTC  CROP  P43 P43_c01.jpg scan_box=1152,1298,1490,1363 size=700x135
2026-12-02 08:33:04 UTC  CROP  P44 P44_c01.jpg scan_box=923,1355,1330,1415 size=700x103
2026-12-02 08:33:04 UTC  CROP  P46 P46_c01.jpg scan_box=951,1421,1286,1510 size=700x186
2026-12-02 08:33:04 UTC  CROP  P47 P47_c01.jpg scan_box=290,1552,817,1612 size=700x80 on=G04
2026-12-02 08:33:04 UTC  CROP  P48 P48_c01.jpg scan_box=689,1576,1056,1641 size=700x124 on=G04
2026-12-02 08:33:04 UTC  CROP  P49 P49_c01.jpg scan_box=1049,1577,1314,1647 size=700x185 on=G04
2026-12-02 08:33:05 UTC  CROP  P50 P50_c01.jpg scan_box=1140,1558,1284,1621 size=700x306 on=G04
2026-12-02 08:33:05 UTC  CROP  P51 P51_c01.jpg scan_box=560,1645,703,1707 size=700x303 on=G04
2026-12-02 08:33:05 UTC  CROP  P52 P52_c01.jpg scan_box=1073,1629,1288,1693 size=700x208 on=G04
2026-12-02 08:33:05 UTC  CROP  P53 P53_c01.jpg scan_box=1213,1620,1361,1694 size=700x350 on=G04
2026-12-02 08:33:05 UTC  CROP  P54 P54_c01.jpg scan_box=1316,1631,1467,1690 size=700x274 on=G04
2026-12-02 08:33:06 UTC  CROP  P55 P55_c01.jpg scan_box=1479,1620,1595,1689 size=700x416 on=G04
2026-12-02 08:33:06 UTC  CROP  P56 P56_c01.jpg scan_box=1330,1578,1652,1658 size=700x174 on=G04
2026-12-02 08:33:06 UTC  CROP  P57 P57_c01.jpg scan_box=254,1676,689,1788 size=700x180
2026-12-02 08:33:06 UTC  CROP  P58 P58_c01.jpg scan_box=805,2064,1446,2127 size=700x69
2026-12-02 08:33:48 UTC  CROP  P43 P43_c02.jpg scan_box=651,1341,1134,1425 size=700x122
2026-12-02 08:33:49 UTC  CROP  P44 P44_c02.jpg scan_box=900,1370,1372,1427 size=700x85
2026-12-02 08:33:49 UTC  CROP  P59 P59_c01.jpg scan_box=130,277,273,367 size=700x441 on=G01
2026-12-02 08:33:49 UTC  CROP  P60 P60_c01.jpg scan_box=38,352,340,429 size=700x178 on=G01
2026-12-02 08:33:49 UTC  CROP  P61 P61_c01.jpg scan_box=39,449,200,562 size=700x491 on=G01
2026-12-02 08:33:49 UTC  CROP  P62 P62_c01.jpg scan_box=3,895,236,1467 size=285x700 on=page.jpg
2026-12-02 08:33:50 UTC  CROP  P63 P63_c01.jpg scan_box=1033,1214,1668,1448 size=700x258 on=G03
2026-12-02 08:33:50 UTC  CROP  P64 P64_c01.jpg scan_box=15,1438,640,1695 size=700x288 on=M01
2026-12-02 08:33:50 UTC  CROP  P65 P65_c01.jpg scan_box=14,1663,323,2088 size=509x700 on=M01
2026-12-02 08:41:02 UTC  READINGS  places=49 letters=97 seen_sha256=d9246505f682cf010384f1ffb7d3a7b5798c5bd3c3226c2a48c5c9e3930e31c1
2026-12-02 08:42:48 UTC  CROP  P18 P18_c02.jpg scan_box=1347,554,1472,654 size=700x560
2026-12-02 08:42:49 UTC  CROP  P32 P32_c03.jpg scan_box=294,868,758,940 size=700x109
2026-12-02 08:42:49 UTC  CROP  P56 P56_c02.jpg scan_box=1387,1582,1473,1637 size=700x448 on=G04
2026-12-02 08:42:49 UTC  CROP  P64 P64_c02.jpg scan_box=267,1321,649,1580 size=700x475 on=M01
2026-12-02 08:45:43 UTC  CROP  X01 X01_c01.jpg scan_box=1227,313,1662,450 size=700x220 on=G01
2026-12-02 08:45:43 UTC  CROP  X02 X02_c01.jpg scan_box=647,1064,978,1158 size=700x199 on=G03
2026-12-02 08:48:19 UTC  APPLY  places=49 changed=20 page_sha256=506c3efeca7e3a9ea1fc9330e3b76828c65599b39a9a1ea1c78e16aee31913a3 answers_sha256=091bf82589ff3dda93963416a232b8ca25b3f205a408771104bbe7385628723f unknown_commands=0
2026-12-02 08:48:19 UTC  DONE  all conditions hold
2026-12-02 09:06:18 UTC  APPLY  places=49 changed=20 page_sha256=506c3efeca7e3a9ea1fc9330e3b76828c65599b39a9a1ea1c78e16aee31913a3 answers_sha256=994c7c8e4e43b79c1845e6b68a8698de3e7c693d6cc212158b23bd31753c9bda unknown_commands=0
2026-12-02 09:06:19 UTC  DONE  all conditions hold
2026-12-02 09:07:15 UTC  APPLY  places=49 changed=20 page_sha256=7e39811d8182b154fa785a3c653de152cea588623cdbdbb8c8f63b972f8e982c answers_sha256=19d8a8db83acfa40318ad427741adae672c1cd04801c5d0332c155a75dbb59c6 unknown_commands=0
2026-12-02 09:07:15 UTC  DONE  all conditions hold
2026-12-02 09:07:49 UTC  DONE  all conditions hold
```
