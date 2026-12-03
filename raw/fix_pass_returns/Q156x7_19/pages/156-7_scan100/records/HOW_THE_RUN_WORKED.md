# How the run worked: Q156x7_19_156-7_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_19_156-7_100

Page: cote 156-7, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 19:26:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |
| kept, without a close-up | 6 |

Changed without a close-up: P08 (none (G01 x0.85)).

## The log

```
2026-12-03 19:21:28 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=34
2026-12-03 19:22:33 UTC  CROP  P01 P01_c01.jpg scan_box=271,122,393,213 size=700x522
2026-12-03 19:22:33 UTC  CROP  P02 P02_c01.jpg scan_box=1468,220,1565,296 size=700x548
2026-12-03 19:22:33 UTC  CROP  P03 P03_c01.jpg scan_box=555,346,763,437 size=700x306
2026-12-03 19:22:33 UTC  CROP  P04 P04_c01.jpg scan_box=1366,359,1581,454 size=700x309
2026-12-03 19:22:33 UTC  CROP  P06 P06_c01.jpg scan_box=1439,446,1535,518 size=700x525
2026-12-03 19:22:33 UTC  CROP  P09 P09_c01.jpg scan_box=230,629,455,722 size=700x289
2026-12-03 19:22:33 UTC  CROP  P15 P15_c01.jpg scan_box=399,989,1115,1071 size=700x80
2026-12-03 19:22:34 UTC  CROP  P16 P16_c01.jpg scan_box=261,1075,558,1180 size=700x247
2026-12-03 19:22:34 UTC  CROP  P17 P17_c01.jpg scan_box=1076,1047,1177,1134 size=700x603
2026-12-03 19:22:34 UTC  CROP  P18 P18_c01.jpg scan_box=562,1163,677,1250 size=700x530
2026-12-03 19:22:34 UTC  CROP  P19 P19_c01.jpg scan_box=995,1167,1141,1251 size=700x403
2026-12-03 19:22:34 UTC  CROP  P20 P20_c01.jpg scan_box=1386,1149,1561,1245 size=700x384
2026-12-03 19:22:34 UTC  CROP  P22 P22_c01.jpg scan_box=266,1400,494,1493 size=700x286
2026-12-03 19:22:35 UTC  CROP  P23 P23_c01.jpg scan_box=778,1452,1010,1543 size=700x275
2026-12-03 19:22:35 UTC  CROP  P24 P24_c01.jpg scan_box=1059,1455,1148,1524 size=700x543
2026-12-03 19:22:35 UTC  CROP  P25 P25_c01.jpg scan_box=287,1572,431,1699 size=700x617
2026-12-03 19:22:35 UTC  CROP  P25 P25_c02.jpg scan_box=877,1560,1106,1660 size=700x306
2026-12-03 19:22:35 UTC  CROP  P25 P25_c03.jpg scan_box=1487,1491,1660,1633 size=700x575
2026-12-03 19:22:35 UTC  CROP  P26 P26_c01.jpg scan_box=770,1706,1060,1872 size=700x401
2026-12-03 19:22:35 UTC  CROP  P26 P26_c02.jpg scan_box=1273,1701,1629,1818 size=700x230
2026-12-03 19:22:36 UTC  CROP  P26 P26_c03.jpg scan_box=1368,1806,1667,1902 size=700x225
2026-12-03 19:22:36 UTC  CROP  P27 P27_c01.jpg scan_box=1036,1867,1606,1965 size=700x120
2026-12-03 19:22:36 UTC  CROP  P28 P28_c01.jpg scan_box=472,1972,631,2054 size=700x361
2026-12-03 19:22:36 UTC  CROP  P30 P30_c01.jpg scan_box=1172,1931,1372,2023 size=700x322
2026-12-03 19:22:36 UTC  CROP  P30 P30_c02.jpg scan_box=1380,1936,1658,2057 size=700x305
2026-12-03 19:22:36 UTC  CROP  P34 P34_c01.jpg scan_box=367,2234,524,2305 size=700x317
2026-12-03 19:23:29 UTC  READINGS  places=30 letters=58 seen_sha256=047f1b4783c4e7115130de2515dc69b4c9d1a7caf05c4f3774c719b02b312c93
2026-12-03 19:24:18 UTC  CROP  P10 P10_c01.jpg scan_box=816,612,987,705 size=700x381
2026-12-03 19:24:18 UTC  CROP  P22 P22_c02.jpg scan_box=429,1407,536,1487 size=700x523
2026-12-03 19:24:19 UTC  CROP  P27 P27_c02.jpg scan_box=728,1877,1069,1965 size=700x181
2026-12-03 19:24:19 UTC  CROP  X01 X01_c01.jpg scan_box=1276,980,1451,1066 size=700x344 on=G03
2026-12-03 19:24:19 UTC  CROP  P37 P37_c01.jpg scan_box=179,310,478,498 size=700x440 on=page.jpg
2026-12-03 19:26:27 UTC  APPLY  places=30 changed=12 page_sha256=1b32173b50e9a98ce6254427f0ab746cd58bfaf238615d46ea4074e4bbda663f answers_sha256=3b6b86e0074ede288665f3267b9f93b2a5eba8eca092697401c259f8d79ff676 unknown_commands=0
2026-12-03 19:26:27 UTC  DONE  all conditions hold
```
