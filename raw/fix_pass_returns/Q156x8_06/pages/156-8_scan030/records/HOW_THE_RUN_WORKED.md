# How the run worked: Q156x8_06_156-8_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_06_156-8_030

Page: cote 156-8, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 09:25:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 27 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 15 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:38:26 UTC  PLACES  places=33 pictures=4 his=0 placed_by_map=37
2026-12-03 08:40:19 UTC  CROP  P01 P01_c01.jpg scan_box=414,51,814,164 size=700x198
2026-12-03 08:40:19 UTC  CROP  P05 P05_c01.jpg scan_box=1345,284,1429,354 size=700x583
2026-12-03 08:40:19 UTC  CROP  P06 P06_c01.jpg scan_box=284,476,655,561 size=700x160
2026-12-03 08:40:19 UTC  CROP  P07 P07_c01.jpg scan_box=849,669,1657,759 size=700x78
2026-12-03 08:40:19 UTC  CROP  P08 P08_c01.jpg scan_box=983,730,1177,820 size=700x325
2026-12-03 08:40:20 UTC  CROP  P08 P08_c02.jpg scan_box=1305,708,1617,805 size=700x218
2026-12-03 08:40:20 UTC  CROP  P12 P12_c01.jpg scan_box=1122,802,1551,880 size=700x127
2026-12-03 08:40:20 UTC  CROP  P14 P14_c01.jpg scan_box=291,1019,416,1105 size=700x482
2026-12-03 08:40:20 UTC  CROP  P15 P15_c01.jpg scan_box=609,956,814,1070 size=700x389
2026-12-03 08:40:20 UTC  CROP  P17 P17_c01.jpg scan_box=1442,918,1661,1016 size=700x313
2026-12-03 08:40:20 UTC  CROP  P20 P20_c01.jpg scan_box=1062,1170,1256,1258 size=700x318
2026-12-03 08:40:21 UTC  CROP  P21 P21_c01.jpg scan_box=315,1297,539,1372 size=700x234
2026-12-03 08:40:21 UTC  CROP  P23 P23_c01.jpg scan_box=1134,1230,1300,1311 size=700x342
2026-12-03 08:40:21 UTC  CROP  P24 P24_c01.jpg scan_box=1046,1303,1384,1386 size=700x172
2026-12-03 08:40:21 UTC  CROP  P25 P25_c01.jpg scan_box=607,1373,1020,1478 size=700x178
2026-12-03 08:40:21 UTC  CROP  P26 P26_c01.jpg scan_box=1140,1361,1288,1461 size=700x473
2026-12-03 08:40:21 UTC  CROP  P27 P27_c01.jpg scan_box=833,1576,1010,1674 size=700x388
2026-12-03 08:40:22 UTC  CROP  P29 P29_c01.jpg scan_box=358,1797,641,1896 size=700x245
2026-12-03 08:40:22 UTC  CROP  P31 P31_c01.jpg scan_box=774,1878,896,1983 size=700x602
2026-12-03 08:40:22 UTC  CROP  P32 P32_c01.jpg scan_box=1286,1844,1578,1958 size=700x273
2026-12-03 08:40:22 UTC  CROP  P35 P35_c01.jpg scan_box=888,1954,1125,2043 size=700x263
2026-12-03 08:40:22 UTC  CROP  P37 P37_c01.jpg scan_box=1391,2199,1477,2276 size=700x627
2026-12-03 08:40:57 UTC  CROP  P02 P02_c01.jpg scan_box=861,85,969,145 size=700x389
2026-12-03 08:40:57 UTC  CROP  P09 P09_c01.jpg scan_box=430,871,526,934 size=700x459
2026-12-03 08:40:57 UTC  CROP  P10 P10_c01.jpg scan_box=824,835,941,903 size=700x407
2026-12-03 08:40:58 UTC  CROP  P23 P23_c02.jpg scan_box=1273,1234,1399,1311 size=700x428
2026-12-03 08:40:58 UTC  CROP  P33 P33_c01.jpg scan_box=271,1969,592,2065 size=700x209
2026-12-03 08:40:58 UTC  CROP  P39 P39_c01.jpg scan_box=66,1645,233,1776 size=700x549 on=G04
2026-12-03 08:40:58 UTC  CROP  P40 P40_c01.jpg scan_box=45,1784,287,2007 size=700x645 on=G04
2026-12-03 08:40:58 UTC  CROP  P41 P41_c01.jpg scan_box=35,1965,356,2252 size=700x626 on=G04
2026-12-03 08:40:58 UTC  CROP  P42 P42_c01.jpg scan_box=56,2021,436,2327 size=700x564 on=G04
2026-12-03 08:40:59 UTC  CROP  P07 P07_c02.jpg scan_box=1068,673,1636,740 size=700x83
2026-12-03 08:42:15 UTC  READINGS  places=33 letters=64 seen_sha256=468392f6c465d325b707842b05f91a1b068004b05568dad65255415601973006
2026-12-03 08:51:46 UTC  APPLY  places=33 changed=15 page_sha256=288365f803d2332a5607c3ea9bff8cff747c12ae0c6da33c0f4f1058f6f9eab5 answers_sha256=10c5e239a206129b52aaccb374ccdb3f43376b912037c868d22d76cee997c4cd unknown_commands=0
2026-12-03 08:51:46 UTC  DONE  all conditions hold
2026-12-03 09:23:41 UTC  APPLY  places=33 changed=14 page_sha256=6c5e4440db7fbe066f7b85814def99f88a6b5c3e74e45810df55ad16f3cab833 answers_sha256=50b5e27e1851bf43a9fe57fccb54285aa22bb23a94a8d311c13628f41ab9085d unknown_commands=0
2026-12-03 09:23:41 UTC  DONE  all conditions hold
2026-12-03 09:25:12 UTC  DONE  all conditions hold
```
