# How the run worked: Q156x9_22_156-9_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_22_156-9_109

Page: cote 156-9, scan 109. Written by tools/done.py from out/progress.log, 2026-12-03 15:12:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SKELETON | 9 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 23 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 2 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: P30 (none (G05 x0.74)), P32 (none (G05 x0.74)).

## The log

```
2026-12-03 14:47:42 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=41
2026-12-03 14:48:59 UTC  CROP  P02 P02_c01.jpg scan_box=922,59,1016,130 size=700x529
2026-12-03 14:49:00 UTC  CROP  P03 P03_c01.jpg scan_box=328,148,527,223 size=700x264
2026-12-03 14:49:00 UTC  CROP  P04 P04_c01.jpg scan_box=759,142,893,215 size=700x381
2026-12-03 14:49:00 UTC  CROP  P05 P05_c01.jpg scan_box=1008,149,1183,215 size=700x264
2026-12-03 14:49:00 UTC  CROP  P07 P07_c01.jpg scan_box=987,220,1213,283 size=700x195
2026-12-03 14:49:01 UTC  CROP  P08 P08_c01.jpg scan_box=701,305,763,374 size=629x700
2026-12-03 14:49:01 UTC  CROP  P09 P09_c01.jpg scan_box=1004,311,1109,376 size=700x433
2026-12-03 14:49:01 UTC  CROP  P12 P12_c01.jpg scan_box=425,384,500,442 size=700x541
2026-12-03 14:49:01 UTC  CROP  P15 P15_c01.jpg scan_box=1079,564,1426,643 size=700x159
2026-12-03 14:49:01 UTC  CROP  P18 P18_c01.jpg scan_box=291,961,428,1010 size=700x250
2026-12-03 14:49:02 UTC  CROP  P19 P19_c01.jpg scan_box=442,960,531,1015 size=700x433
2026-12-03 14:49:02 UTC  CROP  P20 P20_c01.jpg scan_box=1117,944,1196,996 size=700x461
2026-12-03 14:49:02 UTC  CROP  P21 P21_c01.jpg scan_box=955,995,1550,1082 size=700x102
2026-12-03 14:49:03 UTC  CROP  P22 P22_c01.jpg scan_box=287,1305,397,1378 size=700x465
2026-12-03 14:49:03 UTC  CROP  P24 P24_c01.jpg scan_box=1308,1361,1485,1437 size=700x301
2026-12-03 14:49:03 UTC  CROP  P25 P25_c01.jpg scan_box=1474,1360,1657,1441 size=700x310
2026-12-03 14:49:03 UTC  CROP  P26 P26_c01.jpg scan_box=393,1426,1011,1547 size=700x137
2026-12-03 14:49:04 UTC  CROP  P26 P26_c02.jpg scan_box=1000,1416,1661,1539 size=700x130
2026-12-03 14:49:04 UTC  CROP  P27 P27_c01.jpg scan_box=217,1547,358,1630 size=700x412
2026-12-03 14:50:14 UTC  CROP  P28 P28_c01.jpg scan_box=459,1647,675,1716 size=700x224
2026-12-03 14:50:14 UTC  CROP  P33 P33_c01.jpg scan_box=283,2147,669,2236 size=700x161
2026-12-03 14:50:14 UTC  CROP  P35 P35_c01.jpg scan_box=1317,2113,1412,2168 size=700x405
2026-12-03 14:50:14 UTC  CROP  P36 P36_c01.jpg scan_box=390,2226,461,2282 size=700x552
2026-12-03 14:50:15 UTC  CROP  P37 P37_c01.jpg scan_box=609,2210,677,2274 size=700x659
2026-12-03 14:50:15 UTC  CROP  P38 P38_c01.jpg scan_box=975,2193,1055,2251 size=700x508
2026-12-03 14:50:15 UTC  CROP  P39 P39_c01.jpg scan_box=1303,2147,1635,2236 size=700x188
2026-12-03 14:50:15 UTC  CROP  P40 P40_c01.jpg scan_box=931,2245,1007,2305 size=700x553
2026-12-03 14:50:15 UTC  CROP  P41 P41_c01.jpg scan_box=454,2279,965,2354 size=700x103
2026-12-03 14:50:16 UTC  CROP  P41 P41_c02.jpg scan_box=1032,2269,1651,2354 size=700x96
2026-12-03 14:50:16 UTC  CROP  P42 P42_c01.jpg scan_box=15,1439,290,1569 size=700x331 on=G04
2026-12-03 14:50:16 UTC  CROP  P43 P43_c01.jpg scan_box=9,1698,292,2171 size=419x700 on=G05
2026-12-03 14:50:16 UTC  CROP  P44 P44_c01.jpg scan_box=10,1887,250,2344 size=368x700 on=G05
2026-12-03 14:51:09 UTC  CROP  P44 P44_c02.jpg scan_box=0,1682,350,2347 size=368x700 on=G05
2026-12-03 14:51:09 UTC  CROP  P26 P26_c03.jpg scan_box=1210,1468,1668,1547 size=700x121
2026-12-03 14:52:08 UTC  READINGS  places=33 letters=62 seen_sha256=19b830d8158256baa198c7bf6cac23aae28535449ba8f65652402d48fc9cdcf6
2026-12-03 14:52:57 UTC  CROP  P41 P41_c03.jpg scan_box=316,2268,404,2316 size=700x382
2026-12-03 14:55:23 UTC  APPLY  places=33 changed=16 page_sha256=c7e4e8fea7cb9c865fa97567b3b903bf91471a4a828f6c70d5ab0d2cdf90184b answers_sha256=971b90221d635091392a63d6e4d2666535a8f42169160bbeceb4e297101a5363 unknown_commands=0
2026-12-03 14:55:23 UTC  DONE  all conditions hold
2026-12-03 15:12:49 UTC  DONE  all conditions hold
```
