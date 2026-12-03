# How the run worked: Q156x8_21_156-8_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_21_156-8_108

Page: cote 156-8, scan 108. Written by tools/done.py from out/progress.log, 2026-12-03 14:46:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 10 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:25:30 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=26
2026-12-03 14:27:01 UTC  CROP  P01 P01_c01.jpg scan_box=426,75,810,152 size=700x140
2026-12-03 14:27:02 UTC  CROP  P02 P02_c01.jpg scan_box=826,72,1227,170 size=700x171
2026-12-03 14:27:02 UTC  CROP  P03 P03_c01.jpg scan_box=323,272,439,345 size=700x441
2026-12-03 14:27:02 UTC  CROP  P04 P04_c01.jpg scan_box=626,227,812,351 size=700x467
2026-12-03 14:27:02 UTC  CROP  P07 P07_c01.jpg scan_box=368,737,658,858 size=700x292
2026-12-03 14:27:02 UTC  CROP  P08 P08_c01.jpg scan_box=563,829,738,987 size=700x632
2026-12-03 14:27:02 UTC  CROP  P08 P08_c02.jpg scan_box=729,827,879,990 size=644x700
2026-12-03 14:27:03 UTC  CROP  P08 P08_c03.jpg scan_box=902,813,1122,963 size=700x477
2026-12-03 14:27:03 UTC  CROP  P09 P09_c01.jpg scan_box=741,1000,955,1092 size=700x301
2026-12-03 14:27:03 UTC  CROP  P09 P09_c02.jpg scan_box=1434,942,1588,1063 size=700x550
2026-12-03 14:27:03 UTC  CROP  P10 P10_c01.jpg scan_box=637,1104,856,1254 size=700x479
2026-12-03 14:27:03 UTC  CROP  P12 P12_c01.jpg scan_box=837,1366,1037,1508 size=700x497
2026-12-03 14:27:03 UTC  CROP  P12 P12_c02.jpg scan_box=1160,1357,1411,1530 size=700x482
2026-12-03 14:27:03 UTC  CROP  P13 P13_c01.jpg scan_box=1002,1526,1202,1645 size=700x416
2026-12-03 14:27:04 UTC  CROP  P14 P14_c01.jpg scan_box=1386,1543,1473,1627 size=700x676
2026-12-03 14:27:04 UTC  CROP  P16 P16_c01.jpg scan_box=1192,1734,1547,1848 size=700x225
2026-12-03 14:27:04 UTC  CROP  P17 P17_c01.jpg scan_box=1071,1834,1371,1941 size=700x250
2026-12-03 14:27:04 UTC  CROP  P18 P18_c01.jpg scan_box=1014,1965,1132,2043 size=700x463
2026-12-03 14:27:04 UTC  CROP  P22 P22_c01.jpg scan_box=637,2200,1134,2287 size=700x123
2026-12-03 14:27:04 UTC  CROP  P23 P23_c01.jpg scan_box=1317,2187,1559,2276 size=700x257
2026-12-03 14:27:05 UTC  CROP  P24 P24_c01.jpg scan_box=609,2239,872,2347 size=700x287 on=page.jpg
2026-12-03 14:27:05 UTC  CROP  P25 P25_c01.jpg scan_box=921,2244,1304,2338 size=700x172
2026-12-03 14:27:05 UTC  CROP  P26 P26_c01.jpg scan_box=1278,2215,1657,2343 size=700x236 on=page.jpg
2026-12-03 14:29:37 UTC  READINGS  places=24 letters=47 seen_sha256=fee4cab3e8f5a6ecb3fe45ff986acf606521fcd141057705d0cd81e704c625eb
2026-12-03 14:31:27 UTC  CROP  P06 P06_c01.jpg scan_box=1369,442,1530,526 size=700x365
2026-12-03 14:31:27 UTC  CROP  P10 P10_c02.jpg scan_box=868,1084,1337,1236 size=700x227
2026-12-03 14:31:27 UTC  CROP  P25 P25_c02.jpg scan_box=910,2199,1254,2303 size=700x212
2026-12-03 14:31:27 UTC  CROP  P09 P09_c03.jpg scan_box=953,963,1448,1087 size=700x175
2026-12-03 14:34:50 UTC  APPLY  places=24 changed=11 page_sha256=0d19c404c80f687d7217c1585486cf2eb79b96a28b4944e0c0df53c4fe3c139f answers_sha256=3e367095f7208f9214b67ca4d38ced842d7bf22ebe575d802a430cd532c61085 unknown_commands=0
2026-12-03 14:34:50 UTC  DONE  all conditions hold
2026-12-03 14:46:44 UTC  DONE  all conditions hold
```
