# How the run worked: Q156x8_04_156-8_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_04_156-8_023

Page: cote 156-8, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 11:57:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:05 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=28
2026-12-03 11:46:58 UTC  CROP  P03 P03_c01.jpg scan_box=274,185,407,250 size=700x342
2026-12-03 11:46:58 UTC  CROP  P04 P04_c01.jpg scan_box=750,160,909,220 size=700x264
2026-12-03 11:46:58 UTC  CROP  P05 P05_c01.jpg scan_box=428,312,655,399 size=700x268
2026-12-03 11:46:58 UTC  CROP  P05 P05_c02.jpg scan_box=900,289,1278,392 size=700x191
2026-12-03 11:46:58 UTC  CROP  P05 P05_c03.jpg scan_box=859,388,1094,481 size=700x277
2026-12-03 11:46:59 UTC  CROP  P05 P05_c04.jpg scan_box=1160,455,1348,542 size=700x324
2026-12-03 11:46:59 UTC  CROP  P06 P06_c01.jpg scan_box=275,668,455,743 size=700x292
2026-12-03 11:46:59 UTC  CROP  P07 P07_c01.jpg scan_box=243,753,586,827 size=700x151
2026-12-03 11:46:59 UTC  CROP  P08 P08_c01.jpg scan_box=629,704,720,800 size=664x700
2026-12-03 11:46:59 UTC  CROP  P09 P09_c01.jpg scan_box=720,732,856,814 size=700x422
2026-12-03 11:47:00 UTC  CROP  P12 P12_c01.jpg scan_box=579,867,809,984 size=700x356
2026-12-03 11:47:00 UTC  CROP  P12 P12_c02.jpg scan_box=264,991,596,1156 size=700x348
2026-12-03 11:47:00 UTC  CROP  P13 P13_c01.jpg scan_box=573,1105,782,1203 size=700x328
2026-12-03 11:47:00 UTC  CROP  P14 P14_c01.jpg scan_box=1482,1056,1610,1169 size=700x618
2026-12-03 11:47:00 UTC  CROP  P15 P15_c01.jpg scan_box=297,1211,376,1287 size=700x673
2026-12-03 11:47:00 UTC  CROP  P17 P17_c01.jpg scan_box=546,1253,913,1355 size=700x195
2026-12-03 11:47:01 UTC  CROP  P18 P18_c01.jpg scan_box=977,1323,1250,1408 size=700x218
2026-12-03 11:47:01 UTC  CROP  P21 P21_c01.jpg scan_box=497,1833,1309,1941 size=700x93
2026-12-03 11:47:01 UTC  CROP  P22 P22_c01.jpg scan_box=564,1962,832,2052 size=700x235
2026-12-03 11:47:01 UTC  CROP  P22 P22_c02.jpg scan_box=891,2029,1119,2107 size=700x239
2026-12-03 11:47:01 UTC  CROP  P23 P23_c01.jpg scan_box=693,2092,967,2150 size=700x148
2026-12-03 11:47:02 UTC  CROP  P23 P23_c02.jpg scan_box=1351,2051,1573,2127 size=700x240
2026-12-03 11:47:02 UTC  CROP  P24 P24_c01.jpg scan_box=1438,2119,1593,2199 size=700x361
2026-12-03 11:47:02 UTC  CROP  P25 P25_c01.jpg scan_box=316,2229,381,2297 size=669x700
2026-12-03 11:47:02 UTC  CROP  P26 P26_c01.jpg scan_box=884,2207,1058,2276 size=700x278
2026-12-03 11:47:02 UTC  CROP  P27 P27_c01.jpg scan_box=1186,2200,1275,2265 size=700x511
2026-12-03 11:47:02 UTC  CROP  P28 P28_c01.jpg scan_box=543,2272,690,2345 size=700x348
2026-12-03 11:47:03 UTC  CROP  P28 P28_c02.jpg scan_box=837,2267,1079,2342 size=700x217
2026-12-03 11:47:03 UTC  CROP  P28 P28_c03.jpg scan_box=1086,2268,1249,2339 size=700x305
2026-12-03 11:47:03 UTC  CROP  P28 P28_c04.jpg scan_box=1369,2259,1568,2339 size=700x281
2026-12-03 11:47:03 UTC  CROP  P29 P29_c01.jpg scan_box=7,562,347,974 size=578x700 on=page.jpg
2026-12-03 11:47:03 UTC  CROP  P30 P30_c01.jpg scan_box=15,612,260,984 size=461x700 on=G03
2026-12-03 11:48:15 UTC  READINGS  places=27 letters=54 seen_sha256=cf15b4e2c7d05feff7bc30000ff992123b1e70e1c61891f34fa3ebe33f1a42ed
2026-12-03 11:49:15 UTC  CROP  P30 P30_c02.jpg scan_box=263,174,497,256 size=700x245 on=G01
2026-12-03 11:50:38 UTC  APPLY  places=27 changed=11 page_sha256=8b4d4b75b1013428fa39bf852ac2c39913d5b179360bb0b5dd547fc10e39de4f answers_sha256=67d31ca018ca8a4ca6f4ef16985711501552deb0e6999782a8ae1194c66eedc5 unknown_commands=0
2026-12-03 11:50:38 UTC  DONE  all conditions hold
2026-12-03 11:57:25 UTC  DONE  all conditions hold
```
