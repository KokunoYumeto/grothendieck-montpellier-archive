# How the run worked: P79_12_79_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_12_79_178

Page: cote 79, scan 178. Written by tools/done.py from out/progress.log, 2026-12-01 18:38:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:34:44 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=28
2026-12-01 18:35:52 UTC  CROP  P01 P01_c01.jpg scan_box=1117,120,1368,215 size=700x265
2026-12-01 18:35:52 UTC  CROP  P01 P01_c02.jpg scan_box=888,122,970,216 size=611x700
2026-12-01 18:35:53 UTC  CROP  P02 P02_c01.jpg scan_box=269,272,558,330 size=700x140
2026-12-01 18:35:53 UTC  CROP  P03 P03_c01.jpg scan_box=1117,293,1244,361 size=700x375
2026-12-01 18:35:54 UTC  CROP  P04 P04_c01.jpg scan_box=1448,279,1653,381 size=700x348
2026-12-01 18:35:54 UTC  CROP  P05 P05_c01.jpg scan_box=252,405,363,509 size=700x656
2026-12-01 18:35:55 UTC  CROP  P07 P07_c01.jpg scan_box=1430,375,1576,481 size=700x508
2026-12-01 18:35:55 UTC  CROP  P09 P09_c01.jpg scan_box=948,444,1228,539 size=700x238
2026-12-01 18:35:55 UTC  CROP  P10 P10_c01.jpg scan_box=1208,441,1398,535 size=700x346
2026-12-01 18:35:56 UTC  CROP  P12 P12_c01.jpg scan_box=934,529,1068,605 size=700x397
2026-12-01 18:35:56 UTC  CROP  P14 P14_c01.jpg scan_box=281,710,440,759 size=700x216
2026-12-01 18:35:57 UTC  CROP  P15 P15_c01.jpg scan_box=1260,606,1442,697 size=700x350
2026-12-01 18:35:57 UTC  CROP  P15 P15_c02.jpg scan_box=1508,601,1659,690 size=700x413
2026-12-01 18:35:58 UTC  CROP  P16 P16_c01.jpg scan_box=276,902,348,1012 size=458x700
2026-12-01 18:35:59 UTC  CROP  P19 P19_c01.jpg scan_box=1113,937,1222,1056 size=641x700
2026-12-01 18:35:59 UTC  CROP  P19 P19_c02.jpg scan_box=1454,927,1644,1028 size=700x372
2026-12-01 18:36:00 UTC  CROP  P19 P19_c03.jpg scan_box=922,1106,1188,1205 size=700x261
2026-12-01 18:36:00 UTC  CROP  P21 P21_c01.jpg scan_box=283,1419,498,1489 size=700x228
2026-12-01 18:36:01 UTC  CROP  P22 P22_c01.jpg scan_box=1465,1326,1661,1387 size=700x218
2026-12-01 18:36:02 UTC  CROP  P23 P23_c01.jpg scan_box=671,1519,1088,1652 size=700x223
2026-12-01 18:36:02 UTC  CROP  P23 P23_c02.jpg scan_box=689,1605,1274,1747 size=700x170
2026-12-01 18:36:03 UTC  CROP  P25 P25_c01.jpg scan_box=626,1831,819,1922 size=700x330
2026-12-01 18:36:03 UTC  CROP  P26 P26_c01.jpg scan_box=562,1920,860,1994 size=700x174
2026-12-01 18:36:04 UTC  CROP  P27 P27_c01.jpg scan_box=637,1973,1100,2085 size=700x169
2026-12-01 18:36:04 UTC  CROP  P27 P27_c02.jpg scan_box=652,2072,1223,2182 size=700x135
2026-12-01 18:36:05 UTC  CROP  P28 P28_c01.jpg scan_box=526,2215,751,2279 size=700x199
2026-12-01 18:37:04 UTC  READINGS  places=20 letters=40 seen_sha256=f03c7d1dc9ea8ea21a8106829236a7b6705ec102090286f722499ca7eec619ac
2026-12-01 18:38:08 UTC  CROP  P23 P23_c03.jpg scan_box=857,1614,996,1696 size=700x413
2026-12-01 18:38:57 UTC  APPLY  places=20 changed=2 page_sha256=6ffa913ba9cbd77ec603a39fa3d36519b8dc9656b4a2a0e29708364bb10ea60c answers_sha256=2708d347ae902244fe50ab3fd4d3f3fa8f6b3b87ed398e5c2345c5bebbbfcbd2 unknown_commands=0
2026-12-01 18:38:58 UTC  DONE  all conditions hold
```
