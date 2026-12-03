# How the run worked: Q32_06_32_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_06_32_042

Page: cote 32, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 16:16:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:03:29 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=34
2026-12-03 16:05:41 UTC  CROP  P01 P01_c01.jpg scan_box=904,76,1056,141 size=700x299
2026-12-03 16:05:42 UTC  CROP  P02 P02_c01.jpg scan_box=531,158,636,233 size=700x500
2026-12-03 16:05:43 UTC  CROP  P02 P02_c02.jpg scan_box=911,162,1055,245 size=700x403
2026-12-03 16:05:43 UTC  CROP  P03 P03_c01.jpg scan_box=451,280,704,357 size=700x213
2026-12-03 16:05:44 UTC  CROP  P03 P03_c02.jpg scan_box=745,276,1036,389 size=700x272
2026-12-03 16:05:44 UTC  CROP  P05 P05_c01.jpg scan_box=342,447,471,521 size=700x402
2026-12-03 16:05:45 UTC  CROP  P06 P06_c01.jpg scan_box=1052,611,1202,674 size=700x294
2026-12-03 16:05:45 UTC  CROP  P09 P09_c01.jpg scan_box=731,913,886,1012 size=700x447
2026-12-03 16:05:46 UTC  CROP  P09 P09_c02.jpg scan_box=884,911,1024,1009 size=700x490
2026-12-03 16:05:46 UTC  CROP  P09 P09_c03.jpg scan_box=1071,921,1160,1018 size=642x700
2026-12-03 16:05:47 UTC  CROP  P11 P11_c01.jpg scan_box=339,1123,493,1188 size=700x295
2026-12-03 16:05:47 UTC  CROP  P13 P13_c01.jpg scan_box=355,1205,459,1266 size=700x411
2026-12-03 16:05:48 UTC  CROP  P14 P14_c01.jpg scan_box=443,1172,560,1308 size=602x700
2026-12-03 16:05:49 UTC  CROP  P18 P18_c01.jpg scan_box=790,1435,955,1556 size=700x513
2026-12-03 16:05:49 UTC  CROP  P20 P20_c01.jpg scan_box=933,1472,1207,1555 size=700x212
2026-12-03 16:05:50 UTC  CROP  P21 P21_c01.jpg scan_box=1459,1475,1623,1555 size=700x341
2026-12-03 16:05:51 UTC  CROP  P23 P23_c01.jpg scan_box=673,1565,763,1633 size=700x529
2026-12-03 16:05:51 UTC  CROP  P28 P28_c01.jpg scan_box=1294,1705,1427,1789 size=700x442
2026-12-03 16:05:52 UTC  CROP  P35 P35_c01.jpg scan_box=17,53,478,403 size=700x531 on=G01
2026-12-03 16:05:52 UTC  CROP  P36 P36_c01.jpg scan_box=25,433,337,693 size=700x583 on=G02
2026-12-03 16:08:56 UTC  READINGS  places=19 letters=37 seen_sha256=b7ffa54af9cf3443a0a3bd265a360f4858e61d96114de1a0ce79ccc7fe2363ec
2026-12-03 16:10:56 UTC  CROP  P03 P03_c03.jpg scan_box=761,333,863,390 size=700x391
2026-12-03 16:10:56 UTC  CROP  X01 X01_c01.jpg scan_box=608,781,687,835 size=700x478 on=G03
2026-12-03 16:10:57 UTC  CROP  P41 P41_c01.jpg scan_box=54,854,152,912 size=700x414 on=G03
2026-12-03 16:11:07 UTC  CROP  X01 X01_c02.jpg scan_box=595,1050,712,1106 size=700x335 on=G03
2026-12-03 16:11:07 UTC  CROP  X02 X02_c01.jpg scan_box=1546,2072,1658,2134 size=700x388 on=G06
2026-12-03 16:12:19 UTC  CROP  X03 X03_c01.jpg scan_box=402,852,534,912 size=700x318 on=G03
2026-12-03 16:16:25 UTC  APPLY  places=19 changed=10 page_sha256=bc1839efea05c884cb9c6395d23f17d7dfc0bbd3555c65dbc36b0fb842fe55e9 answers_sha256=db13649d913c94e63d26ed9750dfc16d124fa67df8b5c04f6fe42cb16b895f3c unknown_commands=0
2026-12-03 16:16:25 UTC  DONE  all conditions hold
2026-12-03 16:16:56 UTC  DONE  all conditions hold
```
