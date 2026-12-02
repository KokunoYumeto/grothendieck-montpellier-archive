# How the run worked: Q63_03_63_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_03_63_098

Page: cote 63, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 65 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 66 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

65 places listed.

| by choice | places |
|---|---|
| a letter | 37 |
| mine | 13 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 12 |
| SENSE | 2 |
| SKELETON | 15 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 49 |
| low | 6 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 2 |
| kept, on a close-up | 43 |
| kept, without a close-up | 1 |

Changed without a close-up: P12 (none (G01 x1.00)), P13 (none (G01 x1.00)).

## The log

```
2026-12-02 08:44:53 UTC  PLACES  places=65 pictures=6 his=0 placed_by_map=78
2026-12-02 08:47:37 UTC  CROP  P01 P01_c01.jpg scan_box=749,37,1042,103 size=700x158
2026-12-02 08:47:37 UTC  CROP  P02 P02_c01.jpg scan_box=500,99,611,150 size=700x322
2026-12-02 08:47:38 UTC  CROP  P03 P03_c01.jpg scan_box=808,145,964,203 size=700x260
2026-12-02 08:47:38 UTC  CROP  P04 P04_c01.jpg scan_box=1016,149,1500,206 size=700x82
2026-12-02 08:47:38 UTC  CROP  P06 P06_c01.jpg scan_box=505,207,625,285 size=700x455
2026-12-02 08:47:38 UTC  CROP  P08 P08_c01.jpg scan_box=622,297,689,355 size=700x606
2026-12-02 08:47:38 UTC  CROP  P11 P11_c01.jpg scan_box=845,360,966,426 size=700x382
2026-12-02 08:47:39 UTC  CROP  P14 P14_c01.jpg scan_box=234,471,457,523 size=700x163
2026-12-02 08:47:39 UTC  CROP  P15 P15_c01.jpg scan_box=832,406,1118,484 size=700x191
2026-12-02 08:47:39 UTC  CROP  P17 P17_c01.jpg scan_box=1341,413,1612,485 size=700x186
2026-12-02 08:47:39 UTC  CROP  P18 P18_c01.jpg scan_box=215,506,838,583 size=700x87
2026-12-02 08:47:39 UTC  CROP  P20 P20_c01.jpg scan_box=752,549,953,606 size=700x199
2026-12-02 08:47:39 UTC  CROP  P21 P21_c01.jpg scan_box=14,528,90,593 size=700x599
2026-12-02 08:47:40 UTC  CROP  P22 P22_c01.jpg scan_box=299,639,372,715 size=672x700
2026-12-02 08:47:40 UTC  CROP  P23 P23_c01.jpg scan_box=17,783,88,860 size=645x700
2026-12-02 08:47:40 UTC  CROP  P24 P24_c01.jpg scan_box=114,805,223,860 size=700x353
2026-12-02 08:48:11 UTC  CROP  P25 P25_c01.jpg scan_box=122,860,222,920 size=700x420 on=G03
2026-12-02 08:48:11 UTC  CROP  P26 P26_c01.jpg scan_box=243,608,404,669 size=700x265
2026-12-02 08:48:11 UTC  CROP  P27 P27_c01.jpg scan_box=644,614,712,677 size=700x649
2026-12-02 08:48:11 UTC  CROP  P28 P28_c01.jpg scan_box=712,590,1155,666 size=700x120
2026-12-02 08:48:11 UTC  CROP  P29 P29_c01.jpg scan_box=1226,538,1354,629 size=700x498
2026-12-02 08:48:12 UTC  CROP  P30 P30_c01.jpg scan_box=489,666,609,723 size=700x332
2026-12-02 08:48:12 UTC  CROP  P31 P31_c01.jpg scan_box=769,645,880,723 size=700x492
2026-12-02 08:48:12 UTC  CROP  P33 P33_c01.jpg scan_box=1043,682,1301,767 size=700x231
2026-12-02 08:48:12 UTC  CROP  P34 P34_c01.jpg scan_box=263,775,495,866 size=700x275
2026-12-02 08:48:12 UTC  CROP  P35 P35_c01.jpg scan_box=625,775,861,850 size=700x222
2026-12-02 08:48:13 UTC  CROP  P38 P38_c01.jpg scan_box=1455,807,1654,888 size=700x285
2026-12-02 08:48:13 UTC  CROP  P39 P39_c01.jpg scan_box=543,942,617,1007 size=700x615
2026-12-02 08:48:13 UTC  CROP  P40 P40_c01.jpg scan_box=887,922,930,979 size=528x700
2026-12-02 08:48:13 UTC  CROP  P42 P42_c01.jpg scan_box=262,1018,463,1094 size=700x265
2026-12-02 08:48:13 UTC  CROP  P43 P43_c01.jpg scan_box=779,985,973,1072 size=700x314
2026-12-02 08:48:13 UTC  CROP  P46 P46_c01.jpg scan_box=717,1081,804,1159 size=700x628
2026-12-02 08:48:14 UTC  CROP  P47 P47_c01.jpg scan_box=1169,1056,1254,1143 size=684x700
2026-12-02 08:48:34 UTC  CROP  P48 P48_c01.jpg scan_box=1260,1056,1469,1142 size=700x288
2026-12-02 08:48:34 UTC  CROP  P50 P50_c01.jpg scan_box=1343,1224,1594,1283 size=700x165
2026-12-02 08:48:34 UTC  CROP  P51 P51_c01.jpg scan_box=291,1259,669,1325 size=700x122
2026-12-02 08:48:34 UTC  CROP  P52 P52_c01.jpg scan_box=839,1270,984,1327 size=700x275
2026-12-02 08:48:34 UTC  CROP  P53 P53_c01.jpg scan_box=1234,1266,1346,1326 size=700x375
2026-12-02 08:48:34 UTC  CROP  P55 P55_c01.jpg scan_box=604,1350,746,1412 size=700x306
2026-12-02 08:48:35 UTC  CROP  P58 P58_c01.jpg scan_box=767,1404,859,1461 size=700x434
2026-12-02 08:48:35 UTC  CROP  P59 P59_c01.jpg scan_box=555,1559,940,1645 size=700x156
2026-12-02 08:48:35 UTC  CROP  P60 P60_c01.jpg scan_box=1018,1545,1355,1624 size=700x164
2026-12-02 08:48:35 UTC  CROP  P61 P61_c01.jpg scan_box=257,1657,489,1721 size=700x193
2026-12-02 08:48:35 UTC  CROP  P62 P62_c01.jpg scan_box=688,1648,822,1718 size=700x366
2026-12-02 08:48:35 UTC  CROP  P63 P63_c01.jpg scan_box=1145,1614,1526,1693 size=700x145
2026-12-02 08:48:36 UTC  CROP  P64 P64_c01.jpg scan_box=281,1736,623,1787 size=700x104
2026-12-02 08:48:36 UTC  CROP  P65 P65_c01.jpg scan_box=974,1685,1146,1745 size=700x244
2026-12-02 08:48:36 UTC  CROP  P66 P66_c01.jpg scan_box=1342,1660,1442,1725 size=700x455
2026-12-02 08:49:15 UTC  CROP  P67 P67_c01.jpg scan_box=1486,1670,1599,1721 size=700x316
2026-12-02 08:49:16 UTC  CROP  P69 P69_c01.jpg scan_box=1071,1719,1226,1780 size=700x275
2026-12-02 08:49:16 UTC  CROP  P71 P71_c01.jpg scan_box=800,1792,962,1861 size=700x298
2026-12-02 08:49:16 UTC  CROP  P73 P73_c01.jpg scan_box=1242,1785,1314,1842 size=700x554
2026-12-02 08:49:16 UTC  CROP  P74 P74_c01.jpg scan_box=1143,1824,1644,1893 size=700x96
2026-12-02 08:49:16 UTC  CROP  P75 P75_c01.jpg scan_box=862,1872,1166,1942 size=700x161
2026-12-02 08:49:16 UTC  CROP  P76 P76_c01.jpg scan_box=1469,1837,1655,1906 size=700x260
2026-12-02 08:49:16 UTC  CROP  P77 P77_c01.jpg scan_box=1281,1889,1366,1971 size=700x675
2026-12-02 08:49:17 UTC  CROP  P79 P79_c01.jpg scan_box=1143,1962,1220,2022 size=700x545
2026-12-02 08:49:17 UTC  CROP  P80 P80_c01.jpg scan_box=1276,1957,1349,2014 size=700x547
2026-12-02 08:49:17 UTC  CROP  P81 P81_c01.jpg scan_box=1395,1945,1657,2014 size=700x184
2026-12-02 08:49:17 UTC  CROP  P83 P83_c01.jpg scan_box=1089,2050,1366,2119 size=700x174
2026-12-02 08:49:17 UTC  CROP  P84 P84_c01.jpg scan_box=16,1289,266,1669 size=461x700
2026-12-02 08:49:17 UTC  CROP  P85 P85_c01.jpg scan_box=74,1840,366,1933 size=700x223 on=G05
2026-12-02 08:49:52 UTC  CROP  P51 P51_c02.jpg scan_box=1529,1222,1618,1286 size=700x503
2026-12-02 08:49:52 UTC  CROP  P52 P52_c02.jpg scan_box=723,1288,848,1347 size=700x330
2026-12-02 08:49:53 UTC  CROP  P55 P55_c02.jpg scan_box=482,1346,555,1403 size=700x547
2026-12-02 08:49:53 UTC  CROP  P80 P80_c02.jpg scan_box=1256,1964,1390,2014 size=700x261
2026-12-02 08:52:43 UTC  READINGS  places=65 letters=128 seen_sha256=ceb6b71dfba471985f599d6244004c88b5ab92954012d2473afa4d949b3fe291
2026-12-02 08:53:28 UTC  CROP  P63 P63_c02.jpg scan_box=1311,1625,1429,1724 size=700x587
2026-12-02 08:59:57 UTC  CROP  X01 X01_c01.jpg scan_box=957,1471,1094,1523 size=700x266 on=G05
2026-12-02 09:01:35 UTC  APPLY  places=65 changed=21 page_sha256=9c037bd9da3e6333071820c2bd11cf9f741aa59ef6e789a71fd99459bf44e53f answers_sha256=c8a0f6a481f69a33a1dd8fd09600b7f9aacc88b2b2bf245f6f546fccc7903dfc unknown_commands=0
2026-12-02 09:01:35 UTC  DONE  all conditions hold
2026-12-02 09:02:53 UTC  APPLY  places=65 changed=21 page_sha256=9c037bd9da3e6333071820c2bd11cf9f741aa59ef6e789a71fd99459bf44e53f answers_sha256=03a86aa725de21ef2592b7eac105766f6a892f14772081c33085f7873ca1a503 unknown_commands=0
2026-12-02 09:02:54 UTC  DONE  all conditions hold
2026-12-02 09:03:58 UTC  DONE  all conditions hold
```
