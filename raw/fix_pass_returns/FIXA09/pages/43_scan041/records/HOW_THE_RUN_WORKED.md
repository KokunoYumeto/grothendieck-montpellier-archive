# How the run worked: FIXA09_43_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA09_43_041

Page: cote 43, scan 41. Written by tools/done.py from out/progress.log, 2026-12-01 10:44:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:01:33 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=0
2026-12-01 10:02:55 UTC  CROP  P01 P01_c01.jpg scan_box=1434,2013,1512,2094 size=674x700 on=G03
2026-12-01 10:02:55 UTC  CROP  P01 P01_c02.jpg scan_box=1137,1971,1351,2092 size=700x396 on=G03
2026-12-01 10:02:55 UTC  CROP  P01 P01_c03.jpg scan_box=720,1967,1059,2115 size=700x306 on=G03
2026-12-01 10:02:55 UTC  CROP  P01 P01_c04.jpg scan_box=304,1962,409,2104 size=518x700 on=G03
2026-12-01 10:02:55 UTC  CROP  P02 P02_c01.jpg scan_box=1054,1841,1383,1972 size=700x279 on=G03
2026-12-01 10:02:55 UTC  CROP  P03 P03_c01.jpg scan_box=1153,1733,1336,1845 size=700x428 on=G03
2026-12-01 10:02:55 UTC  CROP  P03 P03_c02.jpg scan_box=683,1713,910,1817 size=700x321 on=G03
2026-12-01 10:02:55 UTC  CROP  P04 P04_c01.jpg scan_box=818,1458,1190,1618 size=700x301 on=G03
2026-12-01 10:02:55 UTC  CROP  P04 P04_c02.jpg scan_box=178,1519,721,1610 size=700x117 on=G03
2026-12-01 10:03:15 UTC  CROP  P04 P04_c03.jpg scan_box=171,1393,745,1611 size=700x266 on=page
2026-12-01 10:03:15 UTC  CROP  P05 P05_c01.jpg scan_box=808,1219,1151,1334 size=700x235
2026-12-01 10:03:15 UTC  CROP  P05 P05_c02.jpg scan_box=385,1251,654,1333 size=700x213
2026-12-01 10:03:15 UTC  CROP  P05 P05_c03.jpg scan_box=84,1231,381,1334 size=700x243
2026-12-01 10:03:15 UTC  CROP  P06 P06_c01.jpg scan_box=841,1066,1043,1209 size=700x496 on=G02
2026-12-01 10:03:15 UTC  CROP  P06 P06_c02.jpg scan_box=142,1059,553,1152 size=700x158 on=G02
2026-12-01 10:03:15 UTC  CROP  P06 P06_c03.jpg scan_box=30,1039,121,1122 size=700x638 on=G02
2026-12-01 10:03:16 UTC  CROP  P07 P07_c01.jpg scan_box=1094,913,1444,1039 size=700x252 on=G02
2026-12-01 10:03:16 UTC  CROP  P07 P07_c02.jpg scan_box=133,895,545,1012 size=700x199 on=G02
2026-12-01 10:03:16 UTC  CROP  P08 P08_c01.jpg scan_box=177,752,508,894 size=700x300 on=G01
2026-12-01 10:03:16 UTC  CROP  P09 P09_c01.jpg scan_box=977,670,1103,765 size=700x528 on=page
2026-12-01 10:03:16 UTC  CROP  P10 P10_c01.jpg scan_box=787,586,970,746 size=700x612 on=page
2026-12-01 10:03:16 UTC  CROP  P11 P11_c01.jpg scan_box=794,418,1152,583 size=700x323 on=page
2026-12-01 10:03:16 UTC  CROP  P12 P12_c01.jpg scan_box=813,236,1285,442 size=700x306 on=page
2026-12-01 10:03:16 UTC  CROP  P12 P12_c02.jpg scan_box=235,258,833,442 size=700x215 on=page
2026-12-01 10:03:39 UTC  CROP  P12 P12_c03.jpg scan_box=319,64,837,263 size=700x269 on=page
2026-12-01 10:03:39 UTC  CROP  P12 P12_c04.jpg scan_box=1076,53,1278,160 size=700x371 on=page
2026-12-01 10:03:39 UTC  CROP  P01 P01_c05.jpg scan_box=425,1971,667,2088 size=700x338 on=G03
2026-12-01 10:03:39 UTC  CROP  P04 P04_c04.jpg scan_box=988,1363,1487,1481 size=700x166 on=page
2026-12-01 10:04:38 UTC  READINGS  places=12 letters=24 seen_sha256=532eca1896bfe790a98b276f5539a0ae1ff188415d48fb5dc5c901cedb270f20
2026-12-01 10:05:49 UTC  CROP  P02 P02_c02.jpg scan_box=998,1852,1191,1974 size=700x442 on=G03
2026-12-01 10:05:50 UTC  CROP  P05 P05_c04.jpg scan_box=52,1222,252,1343 size=700x424
2026-12-01 10:05:50 UTC  CROP  P07 P07_c03.jpg scan_box=403,929,538,1004 size=700x389 on=G02
2026-12-01 10:05:50 UTC  CROP  P08 P08_c02.jpg scan_box=424,800,513,891 size=685x700 on=G01
2026-12-01 10:05:50 UTC  CROP  P12 P12_c05.jpg scan_box=460,110,612,251 size=700x649 on=page
2026-12-01 10:05:50 UTC  CROP  P04 P04_c05.jpg scan_box=826,1387,1123,1511 size=700x292 on=G03
2026-12-01 10:05:50 UTC  CROP  P09 P09_c02.jpg scan_box=844,578,966,685 size=700x614 on=page
2026-12-01 10:06:40 UTC  APPLY  places=12 changed=8 page_sha256=4d2e9b60df9fc100cb39d186d616474efd2fd054072a9e768ed78049c3ff17b6 answers_sha256=5f20d834251623d68b0ca51627a66e7a9d13714bee1cc8bc6d861327e3ad8696 unknown_commands=0
2026-12-01 10:06:42 UTC  DONE  all conditions hold
2026-12-01 10:44:08 UTC  DONE  all conditions hold
```
