# How the run worked: FIXA18_161-2_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA18_161-2_007

Page: cote 161-2, scan 7. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 46 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

46 places listed.

| by choice | places |
|---|---|
| a letter | 41 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 8 |
| STROKE | 28 |

| confidence | places |
|---|---|
| high | 40 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:54:39 UTC  PLACES  places=46 pictures=5 his=0 placed_by_map=44
2026-12-01 10:55:20 UTC  CROP  P01 P01_c01.jpg scan_box=394,211,529,268 size=700x296
2026-12-01 10:55:20 UTC  CROP  P04 P04_c01.jpg scan_box=1039,280,1326,343 size=700x154
2026-12-01 10:55:21 UTC  CROP  P05 P05_c01.jpg scan_box=655,346,739,411 size=700x542
2026-12-01 10:55:21 UTC  CROP  P06 P06_c01.jpg scan_box=756,337,831,405 size=700x635
2026-12-01 10:55:22 UTC  CROP  P07 P07_c01.jpg scan_box=844,349,927,410 size=700x514
2026-12-01 10:55:22 UTC  CROP  P08 P08_c01.jpg scan_box=886,435,1190,500 size=700x150
2026-12-01 10:55:22 UTC  CROP  P10 P10_c01.jpg scan_box=1239,595,1320,651 size=700x484
2026-12-01 10:55:23 UTC  CROP  P12 P12_c01.jpg scan_box=1437,583,1505,648 size=700x669
2026-12-01 10:55:23 UTC  CROP  P16 P16_c01.jpg scan_box=494,737,1001,797 size=700x83
2026-12-01 10:55:24 UTC  CROP  P18 P18_c01.jpg scan_box=551,884,596,941 size=553x700
2026-12-01 10:55:24 UTC  CROP  P21 P21_c01.jpg scan_box=449,1111,920,1190 size=700x117
2026-12-01 10:55:24 UTC  CROP  P22 P22_c01.jpg scan_box=1092,1122,1434,1193 size=700x145
2026-12-01 10:55:25 UTC  CROP  P24 P24_c01.jpg scan_box=263,1199,551,1273 size=700x180
2026-12-01 10:55:25 UTC  CROP  P24 P24_c02.jpg scan_box=594,1194,718,1242 size=700x271
2026-12-01 10:55:25 UTC  CROP  P24 P24_c03.jpg scan_box=1070,1185,1322,1265 size=700x222
2026-12-01 10:55:26 UTC  CROP  P25 P25_c01.jpg scan_box=265,1287,331,1352 size=700x689
2026-12-01 10:58:10 UTC  CROP  P28 P28_c01.jpg scan_box=373,1354,923,1425 size=700x90
2026-12-01 10:58:10 UTC  CROP  P30 P30_c01.jpg scan_box=1201,1352,1410,1419 size=700x224
2026-12-01 10:58:11 UTC  CROP  P31 P31_c01.jpg scan_box=920,1429,1188,1513 size=700x219
2026-12-01 10:58:11 UTC  CROP  P31 P31_c02.jpg scan_box=1262,1428,1499,1502 size=700x219
2026-12-01 10:58:12 UTC  CROP  P32 P32_c01.jpg scan_box=1466,1484,1681,1562 size=700x254
2026-12-01 10:58:12 UTC  CROP  P33 P33_c01.jpg scan_box=291,1518,567,1723 size=700x520
2026-12-01 10:58:13 UTC  CROP  P33 P33_c02.jpg scan_box=569,1510,917,1729 size=700x441
2026-12-01 10:58:21 UTC  CROP  P36 P36_c01.jpg scan_box=674,1847,823,1902 size=700x258
2026-12-01 10:58:21 UTC  CROP  P37 P37_c01.jpg scan_box=824,1855,1008,1909 size=700x205
2026-12-01 10:58:21 UTC  CROP  P38 P38_c01.jpg scan_box=1158,1857,1374,1933 size=700x246
2026-12-01 10:58:22 UTC  CROP  P39 P39_c01.jpg scan_box=452,1920,571,1986 size=700x388
2026-12-01 10:58:22 UTC  CROP  P40 P40_c01.jpg scan_box=1316,1925,1368,1967 size=700x565
2026-12-01 10:58:23 UTC  CROP  P41 P41_c01.jpg scan_box=484,2026,626,2086 size=700x296
2026-12-01 10:58:23 UTC  CROP  P43 P43_c01.jpg scan_box=1343,1985,1522,2069 size=700x328
2026-12-01 10:58:23 UTC  CROP  P44 P44_c01.jpg scan_box=1536,2035,1608,2104 size=700x671
2026-12-01 10:58:46 UTC  CROP  P45 P45_c01.jpg scan_box=74,1152,233,1262 size=700x484
2026-12-01 10:58:46 UTC  CROP  P46 P46_c01.jpg scan_box=23,2123,106,2195 size=700x607
2026-12-01 10:58:48 UTC  READINGS  places=46 letters=80 seen_sha256=da25875c93546b1a175eefd8d4ee7d1b2400cf27ad6ff983d510836c81e0da21
2026-12-01 10:59:06 UTC  CROP  P21 P21_c02.jpg scan_box=436,1108,609,1178 size=700x283
2026-12-01 10:59:06 UTC  CROP  P24 P24_c04.jpg scan_box=575,1222,935,1278 size=700x109
2026-12-01 10:59:06 UTC  CROP  P33 P33_c03.jpg scan_box=425,1572,562,1715 size=671x700
2026-12-01 10:59:07 UTC  CROP  P41 P41_c02.jpg scan_box=379,2025,660,2082 size=700x142
2026-12-01 10:59:07 UTC  CROP  P28 P28_c02.jpg scan_box=269,1350,432,1422 size=700x309
2026-12-01 10:59:52 UTC  APPLY  places=46 changed=7 page_sha256=9e56b3497b09a341b6cce704cd238d7f187fe4cec7c80c2842a8e9acbc142367 answers_sha256=e524a8cfbd4240ad5c4ec199f35dc644b9b6663a27fdf9e7e00f715d0766bc7c unknown_commands=0
2026-12-01 11:00:08 UTC  DONE  all conditions hold
2026-12-01 11:34:26 UTC  DONE  all conditions hold
2026-12-01 11:35:14 UTC  DONE  all conditions hold
```
