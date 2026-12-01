# How the run worked: FIXA64_83_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA64_83_070

Page: cote 83, scan 70. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:21:43 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-01 15:22:04 UTC  CROP  P02 P02_c01.jpg scan_box=488,150,890,281 size=700x228
2026-12-01 15:22:04 UTC  CROP  P02 P02_c02.jpg scan_box=883,149,1380,245 size=700x135
2026-12-01 15:22:04 UTC  CROP  P04 P04_c01.jpg scan_box=531,329,1113,444 size=700x138
2026-12-01 15:22:04 UTC  CROP  P04 P04_c02.jpg scan_box=1091,323,1258,407 size=700x352
2026-12-01 15:22:04 UTC  CROP  P04 P04_c03.jpg scan_box=637,435,1113,551 size=700x171
2026-12-01 15:22:04 UTC  CROP  P04 P04_c04.jpg scan_box=1102,415,1369,528 size=700x296
2026-12-01 15:22:04 UTC  CROP  P05 P05_c01.jpg scan_box=1244,524,1516,639 size=700x296
2026-12-01 15:22:04 UTC  CROP  P06 P06_c01.jpg scan_box=766,975,956,1067 size=700x339
2026-12-01 15:22:04 UTC  CROP  P07 P07_c01.jpg scan_box=1322,1044,1544,1134 size=700x284
2026-12-01 15:22:04 UTC  CROP  P08 P08_c01.jpg scan_box=1502,1254,1606,1352 size=700x660
2026-12-01 15:22:04 UTC  CROP  P10 P10_c01.jpg scan_box=580,1509,771,1596 size=700x319
2026-12-01 15:22:04 UTC  CROP  P10 P10_c02.jpg scan_box=782,1518,1012,1617 size=700x301
2026-12-01 15:22:04 UTC  CROP  P10 P10_c03.jpg scan_box=1069,1480,1432,1615 size=700x260
2026-12-01 15:22:04 UTC  CROP  P11 P11_c01.jpg scan_box=378,1749,487,1855 size=700x681
2026-12-01 15:22:04 UTC  CROP  P11 P11_c02.jpg scan_box=497,1727,961,1807 size=700x121
2026-12-01 15:22:04 UTC  CROP  P11 P11_c03.jpg scan_box=1249,1623,1501,1788 size=700x458
2026-12-01 15:22:04 UTC  CROP  P12 P12_c01.jpg scan_box=522,1990,615,2059 size=700x519
2026-12-01 15:22:04 UTC  CROP  P13 P13_c01.jpg scan_box=279,2080,366,2133 size=700x426
2026-12-01 15:22:04 UTC  CROP  P14 P14_c01.jpg scan_box=542,2138,783,2200 size=700x180
2026-12-01 15:22:04 UTC  CROP  P14 P14_c02.jpg scan_box=1111,2081,1288,2169 size=700x348
2026-12-01 15:22:04 UTC  CROP  P14 P14_c03.jpg scan_box=532,2193,1079,2264 size=700x91
2026-12-01 15:22:05 UTC  CROP  P14 P14_c04.jpg scan_box=515,2270,1068,2349 size=700x100
2026-12-01 15:22:05 UTC  CROP  P14 P14_c05.jpg scan_box=1303,2252,1592,2330 size=700x189
2026-12-01 15:22:26 UTC  CROP  P02 P02_c03.jpg scan_box=455,156,657,282 size=700x437
2026-12-01 15:22:26 UTC  CROP  P04 P04_c05.jpg scan_box=749,330,851,404 size=700x508
2026-12-01 15:22:26 UTC  CROP  P10 P10_c04.jpg scan_box=994,1434,1217,1573 size=700x436
2026-12-01 15:22:26 UTC  CROP  P10 P10_c05.jpg scan_box=1464,1485,1653,1615 size=700x481
2026-12-01 15:22:26 UTC  CROP  P11 P11_c04.jpg scan_box=1392,1702,1506,1781 size=700x485
2026-12-01 15:22:26 UTC  CROP  P11 P11_c05.jpg scan_box=1375,1544,1671,1835 size=700x688 on=page.jpg
2026-12-01 15:22:26 UTC  CROP  P14 P14_c06.jpg scan_box=532,2185,844,2261 size=700x171
2026-12-01 15:22:26 UTC  CROP  P14 P14_c07.jpg scan_box=910,2275,1065,2343 size=700x307
2026-12-01 15:22:50 UTC  READINGS  places=11 letters=20 seen_sha256=1a911d7ca85c0c369a059a4776254aad89f1e93658e4c19672474b1c06e5c247
2026-12-01 15:23:14 UTC  CROP  P10 P10_c06.jpg scan_box=650,1518,721,1601 size=599x700
2026-12-01 15:23:14 UTC  CROP  P10 P10_c07.jpg scan_box=934,1517,1000,1581 size=700x679
2026-12-01 15:23:14 UTC  CROP-REFUSED  P10 used=33 cap=33
2026-12-01 15:26:38 UTC  APPLY  places=11 changed=5 page_sha256=c1b9f2402f9defd3bc6d171bcd2e422fd7e111a8310d69e61f1c10ec18f83aca answers_sha256=d14988717f5631620067cae537176d64bcca8d5918bc4c9ce4453175a7c783d6 unknown_commands=0
2026-12-01 15:26:57 UTC  DONE  all conditions hold
2026-12-01 15:43:14 UTC  DONE  all conditions hold
2026-12-01 15:45:33 UTC  DONE  all conditions hold
```
