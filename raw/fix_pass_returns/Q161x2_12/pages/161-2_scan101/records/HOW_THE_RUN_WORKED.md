# How the run worked: Q161x2_12_161-2_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_12_161-2_101

Page: cote 161-2, scan 101. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 8 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:43:49 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=35
2026-12-02 08:44:51 UTC  CROP  P01 P01_c01.jpg scan_box=1420,120,1647,258 size=700x426
2026-12-02 08:44:51 UTC  CROP  P02 P02_c01.jpg scan_box=817,264,919,320 size=700x384
2026-12-02 08:44:51 UTC  CROP  P03 P03_c01.jpg scan_box=1089,243,1403,333 size=700x201
2026-12-02 08:44:52 UTC  CROP  P04 P04_c01.jpg scan_box=855,311,1431,398 size=700x106
2026-12-02 08:44:52 UTC  CROP  P05 P05_c01.jpg scan_box=322,410,528,471 size=700x207
2026-12-02 08:44:52 UTC  CROP  P06 P06_c01.jpg scan_box=573,390,745,461 size=700x289
2026-12-02 08:44:52 UTC  CROP  P08 P08_c01.jpg scan_box=329,475,610,530 size=700x137
2026-12-02 08:44:52 UTC  CROP  P09 P09_c01.jpg scan_box=844,478,1021,531 size=700x210
2026-12-02 08:44:53 UTC  CROP  P12 P12_c01.jpg scan_box=765,584,925,672 size=700x385
2026-12-02 08:44:53 UTC  CROP  P13 P13_c01.jpg scan_box=775,651,1445,732 size=700x85
2026-12-02 08:44:53 UTC  CROP  P13 P13_c02.jpg scan_box=1189,719,1606,802 size=700x139
2026-12-02 08:44:53 UTC  CROP  P14 P14_c01.jpg scan_box=375,993,536,1092 size=700x430
2026-12-02 08:44:53 UTC  CROP  P16 P16_c01.jpg scan_box=338,1162,689,1219 size=700x114
2026-12-02 08:44:53 UTC  CROP  P18 P18_c01.jpg scan_box=784,1202,934,1282 size=700x373
2026-12-02 08:44:54 UTC  CROP  P19 P19_c01.jpg scan_box=592,1270,1018,1374 size=700x171
2026-12-02 08:44:54 UTC  CROP  P19 P19_c02.jpg scan_box=1149,1261,1522,1440 size=700x336
2026-12-02 08:44:54 UTC  CROP  P20 P20_c01.jpg scan_box=544,1491,708,1555 size=700x273
2026-12-02 08:44:54 UTC  CROP  P21 P21_c01.jpg scan_box=1095,1452,1235,1562 size=700x550
2026-12-02 08:44:54 UTC  CROP  P23 P23_c01.jpg scan_box=1241,1557,1661,1654 size=700x162
2026-12-02 08:44:54 UTC  CROP  P24 P24_c01.jpg scan_box=443,1636,939,1710 size=700x104
2026-12-02 08:44:55 UTC  CROP  P25 P25_c01.jpg scan_box=523,1872,876,1945 size=700x145
2026-12-02 08:44:55 UTC  CROP  P26 P26_c01.jpg scan_box=966,1838,1112,1915 size=700x369
2026-12-02 08:44:55 UTC  CROP  P27 P27_c01.jpg scan_box=1341,1854,1464,1927 size=700x415
2026-12-02 08:44:55 UTC  CROP  P29 P29_c01.jpg scan_box=459,2012,736,2088 size=700x192
2026-12-02 08:44:55 UTC  CROP  P30 P30_c01.jpg scan_box=993,2002,1113,2084 size=700x478
2026-12-02 08:44:56 UTC  CROP  P31 P31_c01.jpg scan_box=1333,2007,1522,2066 size=700x219
2026-12-02 08:44:56 UTC  CROP  P32 P32_c01.jpg scan_box=718,2089,803,2165 size=700x626
2026-12-02 08:44:56 UTC  CROP  P33 P33_c01.jpg scan_box=851,2086,970,2152 size=700x388
2026-12-02 08:44:56 UTC  CROP  P34 P34_c01.jpg scan_box=1123,2064,1619,2181 size=700x165
2026-12-02 08:44:56 UTC  CROP  P35 P35_c01.jpg scan_box=1031,2159,1308,2207 size=700x121
2026-12-02 08:46:05 UTC  CROP  P13 P13_c03.jpg scan_box=1262,801,1677,909 size=700x182 on=page.jpg
2026-12-02 08:46:05 UTC  CROP  P08 P08_c02.jpg scan_box=430,467,820,539 size=700x129
2026-12-02 08:47:07 UTC  READINGS  places=28 letters=56 seen_sha256=55014bd9e3c2766c139287e2320f3cd17b107861817041e9a331c1fef1e2b263
2026-12-02 08:49:54 UTC  APPLY  places=28 changed=6 page_sha256=569ff36d11b07127dc0783aa01ecac354f2d48f41ffc218bf4f86604f457689a answers_sha256=7f203dc1aecfedda29f2623cf32274194eb66066e00de0b2fe096ed0a51b0065 unknown_commands=0
2026-12-02 08:49:55 UTC  DONE  all conditions hold
2026-12-02 08:59:34 UTC  APPLY  places=28 changed=6 page_sha256=569ff36d11b07127dc0783aa01ecac354f2d48f41ffc218bf4f86604f457689a answers_sha256=7f341e2c6c5fb525279a76bd28cb22125a27e321725d2f9488ef276add3bdcb4 unknown_commands=0
2026-12-02 08:59:34 UTC  DONE  all conditions hold
2026-12-02 09:03:47 UTC  DONE  all conditions hold
```
