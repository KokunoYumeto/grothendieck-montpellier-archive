# How the run worked: Q157x3_11_157-3_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_11_157-3_052

Page: cote 157-3, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 15:02:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:54:45 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=35
2026-12-03 14:56:00 UTC  CROP  P03 P03_c01.jpg scan_box=757,295,1055,363 size=700x160
2026-12-03 14:56:01 UTC  CROP  P05 P05_c01.jpg scan_box=1427,311,1660,398 size=700x261
2026-12-03 14:56:01 UTC  CROP  P05 P05_c02.jpg scan_box=215,354,343,409 size=700x301
2026-12-03 14:56:01 UTC  CROP  P07 P07_c01.jpg scan_box=836,388,1262,479 size=700x150
2026-12-03 14:56:01 UTC  CROP  P10 P10_c01.jpg scan_box=1041,603,1236,655 size=700x187
2026-12-03 14:56:01 UTC  CROP  P11 P11_c01.jpg scan_box=1395,642,1662,699 size=700x149
2026-12-03 14:56:02 UTC  CROP  P12 P12_c01.jpg scan_box=346,641,710,706 size=700x125
2026-12-03 14:56:02 UTC  CROP  P13 P13_c01.jpg scan_box=929,664,1065,713 size=700x252
2026-12-03 14:56:02 UTC  CROP  P14 P14_c01.jpg scan_box=403,759,576,805 size=700x186
2026-12-03 14:56:02 UTC  CROP  P16 P16_c01.jpg scan_box=474,917,607,973 size=700x295
2026-12-03 14:56:02 UTC  CROP  P19 P19_c01.jpg scan_box=1172,961,1314,1030 size=700x340
2026-12-03 14:56:02 UTC  CROP  P20 P20_c01.jpg scan_box=224,1099,680,1194 size=700x146 on=G03
2026-12-03 14:56:03 UTC  CROP  P21 P21_c01.jpg scan_box=1502,1195,1637,1253 size=700x301
2026-12-03 14:56:03 UTC  CROP  P22 P22_c01.jpg scan_box=1044,1326,1290,1413 size=700x248
2026-12-03 14:56:03 UTC  CROP  P23 P23_c01.jpg scan_box=451,1410,812,1465 size=700x107
2026-12-03 14:56:03 UTC  CROP  P26 P26_c01.jpg scan_box=1158,1584,1648,1690 size=700x151
2026-12-03 14:56:03 UTC  CROP  P28 P28_c01.jpg scan_box=1422,1659,1647,1726 size=700x208
2026-12-03 14:56:03 UTC  CROP  P29 P29_c01.jpg scan_box=607,1818,920,1891 size=700x163
2026-12-03 14:56:04 UTC  CROP  P31 P31_c01.jpg scan_box=1344,1864,1667,2008 size=700x312
2026-12-03 14:56:04 UTC  CROP  P31 P31_c02.jpg scan_box=1570,1877,1668,1935 size=700x414
2026-12-03 14:56:04 UTC  CROP  P34 P34_c01.jpg scan_box=1112,2041,1224,2110 size=700x431
2026-12-03 14:56:04 UTC  CROP  P35 P35_c01.jpg scan_box=556,2134,1186,2207 size=700x81
2026-12-03 14:56:04 UTC  CROP  P36 P36_c01.jpg scan_box=25,623,229,779 size=700x535 on=G03
2026-12-03 14:56:05 UTC  CROP  P39 P39_c01.jpg scan_box=19,1174,374,1819 size=385x700 on=page.jpg
2026-12-03 14:56:05 UTC  CROP  P41 P41_c01.jpg scan_box=12,2067,298,2315 size=700x607
2026-12-03 14:57:17 UTC  CROP  P10 P10_c02.jpg scan_box=1036,620,1340,681 size=700x140
2026-12-03 14:57:57 UTC  READINGS  places=23 letters=23 seen_sha256=b34166209dfdba2616df192c31865c9b2f5b5063a4f544a2238dd09a62cb8da0
2026-12-03 15:00:46 UTC  CROP  X01 X01_c01.jpg scan_box=289,1405,675,1473 size=700x123 on=G04
2026-12-03 15:02:48 UTC  APPLY-STOPPED  row P41: confidence is ''; write high, medium or low.
2026-12-03 15:02:55 UTC  APPLY  places=23 changed=15 page_sha256=3a890d414c65559975b4089c1f24ce031c6c4b08ea43cc77d40ea7995ff4a95f answers_sha256=35e406816eb680adfb7dd03417ad0b9ffd7bd330235888acd1846e57fe943ba2 unknown_commands=0
2026-12-03 15:02:55 UTC  DONE  all conditions hold
```
