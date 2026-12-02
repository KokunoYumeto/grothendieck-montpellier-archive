# How the run worked: Q161x2_14_161-2_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_14_161-2_110

Page: cote 161-2, scan 110. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:26:06 UTC  PLACES  places=30 pictures=4 his=0 placed_by_map=41
2026-12-02 08:27:16 UTC  CROP  P01 P01_c01.jpg scan_box=205,47,428,126 size=700x248
2026-12-02 08:27:16 UTC  CROP  P02 P02_c01.jpg scan_box=683,132,1218,194 size=700x81
2026-12-02 08:27:16 UTC  CROP  P02 P02_c02.jpg scan_box=370,183,815,250 size=700x105
2026-12-02 08:27:17 UTC  CROP  P02 P02_c03.jpg scan_box=1401,172,1715,232 size=700x134
2026-12-02 08:27:17 UTC  CROP  P03 P03_c01.jpg scan_box=1323,249,1709,311 size=700x112
2026-12-02 08:27:17 UTC  CROP  P03 P03_c02.jpg scan_box=1410,304,1629,379 size=700x240
2026-12-02 08:27:17 UTC  CROP  P05 P05_c01.jpg scan_box=370,471,764,530 size=700x105
2026-12-02 08:27:17 UTC  CROP  P07 P07_c01.jpg scan_box=1468,526,1557,606 size=700x629
2026-12-02 08:27:17 UTC  CROP  P08 P08_c01.jpg scan_box=299,642,422,713 size=700x404
2026-12-02 08:27:17 UTC  CROP  P09 P09_c01.jpg scan_box=1498,611,1606,684 size=700x473
2026-12-02 08:27:18 UTC  CROP  P10 P10_c01.jpg scan_box=213,715,578,825 size=700x211
2026-12-02 08:27:18 UTC  CROP  P11 P11_c01.jpg scan_box=1248,690,1508,782 size=700x248
2026-12-02 08:27:18 UTC  CROP  P15 P15_c01.jpg scan_box=536,1115,662,1193 size=700x433
2026-12-02 08:27:18 UTC  CROP  P16 P16_c01.jpg scan_box=1252,1073,1363,1163 size=700x568
2026-12-02 08:27:18 UTC  CROP  P17 P17_c01.jpg scan_box=615,1176,936,1268 size=700x201
2026-12-02 08:27:18 UTC  CROP  P18 P18_c01.jpg scan_box=1188,1133,1384,1267 size=700x479
2026-12-02 08:27:19 UTC  CROP  P23 P23_c01.jpg scan_box=1026,1351,1123,1431 size=700x577
2026-12-02 08:27:19 UTC  CROP  P24 P24_c01.jpg scan_box=1133,1343,1246,1425 size=700x508
2026-12-02 08:27:19 UTC  CROP  P25 P25_c01.jpg scan_box=416,1460,529,1541 size=700x502
2026-12-02 08:27:19 UTC  CROP  P26 P26_c01.jpg scan_box=998,1445,1170,1539 size=700x383
2026-12-02 08:27:19 UTC  CROP  P27 P27_c01.jpg scan_box=670,1538,873,1638 size=700x345
2026-12-02 08:28:18 UTC  CROP  P30 P30_c01.jpg scan_box=866,1607,1591,1719 size=700x108
2026-12-02 08:28:18 UTC  CROP  P31 P31_c01.jpg scan_box=456,1728,558,1825 size=700x666
2026-12-02 08:28:18 UTC  CROP  P32 P32_c01.jpg scan_box=558,1672,751,1800 size=700x464
2026-12-02 08:28:19 UTC  CROP  P33 P33_c01.jpg scan_box=421,1813,722,1907 size=700x219
2026-12-02 08:28:19 UTC  CROP  P34 P34_c01.jpg scan_box=766,1792,1015,1887 size=700x267
2026-12-02 08:28:19 UTC  CROP  P35 P35_c01.jpg scan_box=1242,1780,1618,1888 size=700x201
2026-12-02 08:28:19 UTC  CROP  P36 P36_c01.jpg scan_box=837,1961,1054,2059 size=700x316
2026-12-02 08:28:19 UTC  CROP  P37 P37_c01.jpg scan_box=851,2051,1059,2123 size=700x242
2026-12-02 08:28:19 UTC  CROP  P38 P38_c01.jpg scan_box=1218,2026,1329,2126 size=700x631
2026-12-02 08:28:20 UTC  CROP  P39 P39_c01.jpg scan_box=1425,2038,1713,2131 size=700x226
2026-12-02 08:28:20 UTC  CROP  P40 P40_c01.jpg scan_box=1555,2112,1713,2191 size=700x350
2026-12-02 08:28:20 UTC  CROP  P41 P41_c01.jpg scan_box=579,2113,851,2200 size=700x224
2026-12-02 08:28:20 UTC  CROP  P02 P02_c04.jpg scan_box=989,129,1097,186 size=700x369
2026-12-02 08:29:41 UTC  READINGS  places=30 letters=60 seen_sha256=e28e9bfd4e5ab4abf1525510f58d21b094827dc2939d22a224b506c8ac2b61ba
2026-12-02 08:32:08 UTC  CROP  P25 P25_c02.jpg scan_box=496,1470,711,1549 size=700x257
2026-12-02 08:32:09 UTC  CROP  P36 P36_c02.jpg scan_box=654,2051,814,2128 size=700x337
2026-12-02 08:35:33 UTC  APPLY  places=30 changed=8 page_sha256=4e86e595d04bdb69ec66cee91e738cd5448d81cff4ef9631902a54819e0776b6 answers_sha256=3b243521b580f13a5cf2269389a92b8ea82b618b5786ee8f0efa52565e10fa63 unknown_commands=0
2026-12-02 08:35:33 UTC  DONE  all conditions hold
2026-12-02 08:48:36 UTC  DONE  all conditions hold
```
