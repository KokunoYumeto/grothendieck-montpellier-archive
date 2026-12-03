# How the run worked: Q64_27_64_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_27_64_095

Page: cote 64, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:00 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=24
2026-12-03 15:38:05 UTC  CROP  P01 P01_c01.jpg scan_box=298,70,493,162 size=700x330
2026-12-03 15:38:05 UTC  CROP  P02 P02_c01.jpg scan_box=559,160,818,258 size=700x265
2026-12-03 15:38:05 UTC  CROP  P03 P03_c01.jpg scan_box=281,301,612,385 size=700x178
2026-12-03 15:38:06 UTC  CROP  P05 P05_c01.jpg scan_box=1226,190,1540,331 size=700x314
2026-12-03 15:38:06 UTC  CROP  P06 P06_c01.jpg scan_box=471,366,885,527 size=700x272
2026-12-03 15:38:07 UTC  CROP  P07 P07_c01.jpg scan_box=1352,355,1641,450 size=700x230
2026-12-03 15:38:07 UTC  CROP  P10 P10_c01.jpg scan_box=253,1138,339,1254 size=519x700
2026-12-03 15:38:08 UTC  CROP  P12 P12_c01.jpg scan_box=255,1355,337,1460 size=547x700
2026-12-03 15:38:08 UTC  CROP  P13 P13_c01.jpg scan_box=535,1405,925,1518 size=700x203
2026-12-03 15:38:08 UTC  CROP  P14 P14_c01.jpg scan_box=466,1480,911,1649 size=700x266
2026-12-03 15:38:09 UTC  CROP  P14 P14_c02.jpg scan_box=519,1624,946,1921 size=700x487
2026-12-03 15:38:09 UTC  CROP  P14 P14_c03.jpg scan_box=962,1460,1456,1582 size=700x173
2026-12-03 15:38:09 UTC  CROP  P15 P15_c01.jpg scan_box=1058,1613,1474,1711 size=700x165
2026-12-03 15:38:10 UTC  CROP  P16 P16_c01.jpg scan_box=1016,1865,1143,1960 size=700x524
2026-12-03 15:38:10 UTC  CROP  P17 P17_c01.jpg scan_box=1226,1865,1470,1980 size=700x330
2026-12-03 15:38:10 UTC  CROP  P21 P21_c01.jpg scan_box=278,2294,381,2346 size=700x353
2026-12-03 15:38:10 UTC  CROP  P22 P22_c01.jpg scan_box=395,2280,638,2349 size=700x199
2026-12-03 15:38:11 UTC  CROP  P23 P23_c01.jpg scan_box=711,2260,1085,2352 size=700x172
2026-12-03 15:38:11 UTC  CROP  P24 P24_c01.jpg scan_box=1101,2269,1463,2342 size=700x141
2026-12-03 15:38:11 UTC  CROP  P25 P25_c01.jpg scan_box=14,466,303,846 size=532x700 on=G01
2026-12-03 15:38:11 UTC  CROP  P25 P25_c02.jpg scan_box=167,291,452,598 size=650x700 on=G01
2026-12-03 15:38:12 UTC  CROP  P25 P25_c03.jpg scan_box=294,151,532,439 size=578x700 on=G01
2026-12-03 15:41:05 UTC  READINGS  places=18 letters=33 seen_sha256=74a3f7a883548c45ea9efcc10201a4127220de20941fafd801f0993709eff64e
2026-12-03 15:43:01 UTC  CROP  P06 P06_c02.jpg scan_box=258,409,470,505 size=700x317
2026-12-03 15:48:16 UTC  APPLY  places=18 changed=6 page_sha256=2c1ace63524d6fa1356f2d1b4c8017cdaead49cfcde0fd6200b1def3a1f8578a answers_sha256=9efcac0b4b3e71acb140348874f1d9267f96647e8490fb0022e48032bbdcc461 unknown_commands=0
2026-12-03 15:48:16 UTC  DONE  all conditions hold
2026-12-03 15:56:39 UTC  DONE  all conditions hold
```
