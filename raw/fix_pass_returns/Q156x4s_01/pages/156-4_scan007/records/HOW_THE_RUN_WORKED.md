# How the run worked: Q156x4s_01_156-4_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_01_156-4_007

Page: cote 156-4, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| low | 7 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:32 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=43
2026-12-02 15:44:31 UTC  CROP  P01 P01_c01.jpg scan_box=275,115,851,228 size=700x137 on=page.jpg
2026-12-02 15:44:31 UTC  CROP  P03 P03_c01.jpg scan_box=629,285,1398,395 size=700x100
2026-12-02 15:44:31 UTC  CROP  P04 P04_c01.jpg scan_box=651,374,895,467 size=700x267
2026-12-02 15:44:31 UTC  CROP  P11 P11_c01.jpg scan_box=1042,805,1414,931 size=700x237
2026-12-02 15:44:32 UTC  CROP  P13 P13_c01.jpg scan_box=302,1018,536,1128 size=700x329
2026-12-02 15:44:32 UTC  CROP  P17 P17_c01.jpg scan_box=1028,1226,1461,1373 size=700x238
2026-12-02 15:44:32 UTC  CROP  P18 P18_c01.jpg scan_box=314,1393,397,1486 size=625x700
2026-12-02 15:44:32 UTC  CROP  P19 P19_c01.jpg scan_box=644,1361,998,1472 size=700x219
2026-12-02 15:44:32 UTC  CROP  P20 P20_c01.jpg scan_box=1414,1327,1639,1459 size=700x411
2026-12-02 15:44:32 UTC  CROP  P21 P21_c01.jpg scan_box=314,1490,511,1589 size=700x352
2026-12-02 15:44:32 UTC  CROP  P22 P22_c01.jpg scan_box=898,1463,1114,1583 size=700x389
2026-12-02 15:44:33 UTC  CROP  P23 P23_c01.jpg scan_box=1157,1406,1356,1479 size=700x257
2026-12-02 15:44:33 UTC  CROP  P24 P24_c01.jpg scan_box=1198,1457,1292,1564 size=615x700
2026-12-02 15:45:13 UTC  CROP  P25 P25_c01.jpg scan_box=373,1528,1069,1660 size=700x133
2026-12-02 15:45:13 UTC  CROP  P26 P26_c01.jpg scan_box=1187,1544,1605,1672 size=700x214
2026-12-02 15:45:13 UTC  CROP  P27 P27_c01.jpg scan_box=309,1737,609,1828 size=700x212
2026-12-02 15:45:13 UTC  CROP  P30 P30_c01.jpg scan_box=301,1797,665,1906 size=700x210
2026-12-02 15:45:13 UTC  CROP  P32 P32_c01.jpg scan_box=1288,1866,1602,1956 size=700x201
2026-12-02 15:45:13 UTC  CROP  P33 P33_c01.jpg scan_box=305,2021,593,2145 size=700x301
2026-12-02 15:45:14 UTC  CROP  P34 P34_c01.jpg scan_box=662,2020,968,2096 size=700x174
2026-12-02 15:45:14 UTC  CROP  P36 P36_c01.jpg scan_box=478,2137,575,2212 size=700x541
2026-12-02 15:45:14 UTC  CROP  P39 P39_c01.jpg scan_box=799,2155,1244,2239 size=700x132
2026-12-02 15:45:14 UTC  CROP  P40 P40_c01.jpg scan_box=322,2262,591,2339 size=700x200
2026-12-02 15:45:14 UTC  CROP  P43 P43_c01.jpg scan_box=1326,2268,1605,2346 size=700x196
2026-12-02 15:45:14 UTC  CROP  P09 P09_c01.jpg scan_box=778,691,869,794 size=618x700
2026-12-02 15:45:15 UTC  CROP  P15 P15_c01.jpg scan_box=837,1151,964,1275 size=700x683
2026-12-02 15:46:51 UTC  READINGS  places=24 letters=32 seen_sha256=eb9c501f49fbe8a67a655dbceaee20b63f5bc92fb0a729a14c1ffe84d9cbae6e
2026-12-02 15:47:45 UTC  CROP  X01 X01_c01.jpg scan_box=1091,1691,1289,1779 size=700x311 on=G04
2026-12-02 15:49:12 UTC  APPLY  places=24 changed=12 page_sha256=f9c2d28920cf6d4bd8560b61bcdd938ad12a6571155d3395ca58eef669ab209e answers_sha256=b4a61baf3065f6dd6fe681ffe1503f88d1c22fbea8768fd0cd4beaf17c59750f unknown_commands=0
2026-12-02 15:49:12 UTC  DONE  all conditions hold
```
