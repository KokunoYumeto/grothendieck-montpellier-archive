# How the run worked: Q161x6_05_161-6_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_05_161-6_027

Page: cote 161-6, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 23 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:39 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=43
2026-12-02 09:10:23 UTC  CROP  P01 P01_c01.jpg scan_box=825,156,927,245 size=700x611
2026-12-02 09:10:23 UTC  CROP  P02 P02_c01.jpg scan_box=969,175,1034,237 size=700x668
2026-12-02 09:10:23 UTC  CROP  P03 P03_c01.jpg scan_box=1289,165,1494,246 size=700x277
2026-12-02 09:10:24 UTC  CROP  P04 P04_c01.jpg scan_box=1019,250,1190,304 size=700x221
2026-12-02 09:10:24 UTC  CROP  P07 P07_c01.jpg scan_box=905,295,1260,381 size=700x170
2026-12-02 09:10:24 UTC  CROP  P08 P08_c01.jpg scan_box=710,372,988,454 size=700x206
2026-12-02 09:10:24 UTC  CROP  P09 P09_c01.jpg scan_box=1099,386,1291,449 size=700x230
2026-12-02 09:10:24 UTC  CROP  P11 P11_c01.jpg scan_box=1233,438,1428,504 size=700x237
2026-12-02 09:10:24 UTC  CROP  P12 P12_c01.jpg scan_box=587,501,647,565 size=656x700
2026-12-02 09:10:24 UTC  CROP  P13 P13_c01.jpg scan_box=860,701,966,789 size=700x581
2026-12-02 09:10:25 UTC  CROP  P17 P17_c01.jpg scan_box=352,862,575,924 size=700x195
2026-12-02 09:10:25 UTC  CROP  P18 P18_c01.jpg scan_box=590,850,1376,934 size=700x75
2026-12-02 09:10:25 UTC  CROP  P20 P20_c01.jpg scan_box=1491,978,1612,1051 size=700x422
2026-12-02 09:10:25 UTC  CROP  P21 P21_c01.jpg scan_box=827,1044,1052,1116 size=700x224
2026-12-02 09:10:25 UTC  CROP  P22 P22_c01.jpg scan_box=1294,1040,1694,1126 size=700x150
2026-12-02 09:10:25 UTC  CROP  P26 P26_c01.jpg scan_box=1065,1183,1286,1261 size=700x247
2026-12-02 09:10:25 UTC  CROP  P27 P27_c01.jpg scan_box=1484,1189,1566,1256 size=700x572
2026-12-02 09:11:01 UTC  CROP  P29 P29_c01.jpg scan_box=399,1340,503,1399 size=700x397
2026-12-02 09:11:01 UTC  CROP  P31 P31_c01.jpg scan_box=1158,1327,1307,1395 size=700x319
2026-12-02 09:11:01 UTC  CROP  P32 P32_c01.jpg scan_box=1444,1344,1566,1391 size=700x270
2026-12-02 09:11:02 UTC  CROP  P33 P33_c01.jpg scan_box=401,1384,867,1474 size=700x135
2026-12-02 09:11:02 UTC  CROP  P34 P34_c01.jpg scan_box=955,1410,1050,1485 size=700x553
2026-12-02 09:11:02 UTC  CROP  P36 P36_c01.jpg scan_box=752,1476,922,1578 size=700x420
2026-12-02 09:11:02 UTC  CROP  P37 P37_c01.jpg scan_box=1167,1462,1686,1612 size=700x202
2026-12-02 09:11:02 UTC  CROP  P39 P39_c01.jpg scan_box=645,1655,1098,1763 size=700x167
2026-12-02 09:11:02 UTC  CROP  P39 P39_c02.jpg scan_box=543,1801,982,1960 size=700x254
2026-12-02 09:11:03 UTC  CROP  P40 P40_c01.jpg scan_box=1233,1846,1669,1971 size=700x201
2026-12-02 09:11:03 UTC  CROP  P41 P41_c01.jpg scan_box=994,1973,1662,2067 size=700x99
2026-12-02 09:11:03 UTC  CROP  P43 P43_c01.jpg scan_box=1388,2137,1575,2194 size=700x213
2026-12-02 09:11:03 UTC  CROP  P44 P44_c01.jpg scan_box=21,1358,340,1642 size=700x623 on=G05
2026-12-02 09:11:03 UTC  CROP  P45 P45_c01.jpg scan_box=19,1671,437,2069 size=700x667 on=G05
2026-12-02 09:11:03 UTC  CROP  P45 P45_c02.jpg scan_box=17,1824,449,2182 size=700x580 on=G06
2026-12-02 09:12:36 UTC  READINGS  places=32 letters=62 seen_sha256=b1be7c5aab094a3b6897f5b0d747d5a2cad32835f4d6ce0baab65d2015193b60
2026-12-02 09:17:37 UTC  CROP  X01 X01_c01.jpg scan_box=470,874,576,914 size=700x264 on=G03
2026-12-02 09:17:37 UTC  APPLY  places=32 changed=8 page_sha256=51c3336965b8d4f331d3c2600868c095b5f9fb287e48b8e32f13b03e42b41722 answers_sha256=c44e73d164d7647b834f862a70d09c4711291f1535474077dea4b79a823bd862 unknown_commands=0
2026-12-02 09:17:37 UTC  DONE  all conditions hold
2026-12-02 09:46:02 UTC  APPLY  places=32 changed=8 page_sha256=e3066defe9edb5f30731bd18ea80e67ef8ea058b4c1204817decb8d3d0dec158 answers_sha256=c2dfe94ea68b9cf7a0b27e9de1763e98fac77152d9e06aa4de9024ea252e2e31 unknown_commands=0
2026-12-02 09:46:02 UTC  DONE  all conditions hold
2026-12-02 09:53:05 UTC  DONE  all conditions hold
```
