# How the run worked: Q64_26_64_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_26_64_090

Page: cote 64, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 7 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:54 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=18
2026-12-03 15:33:07 UTC  CROP  P01 P01_c01.jpg scan_box=1083,39,1221,140 size=700x512
2026-12-03 15:33:07 UTC  CROP  P02 P02_c01.jpg scan_box=1488,52,1579,140 size=700x677
2026-12-03 15:33:08 UTC  CROP  P03 P03_c01.jpg scan_box=1019,139,1253,258 size=700x356
2026-12-03 15:33:08 UTC  CROP  P04 P04_c01.jpg scan_box=1268,127,1668,267 size=700x245 on=page
2026-12-03 15:33:09 UTC  CROP  P05 P05_c01.jpg scan_box=1133,244,1375,372 size=700x370
2026-12-03 15:33:09 UTC  CROP  P06 P06_c01.jpg scan_box=1031,372,1128,470 size=693x700
2026-12-03 15:33:10 UTC  CROP  P07 P07_c01.jpg scan_box=568,507,735,647 size=700x587
2026-12-03 15:33:11 UTC  CROP  P07 P07_c02.jpg scan_box=747,499,1240,653 size=700x219
2026-12-03 15:33:11 UTC  CROP  P09 P09_c01.jpg scan_box=580,773,817,905 size=700x390
2026-12-03 15:33:12 UTC  CROP  P10 P10_c01.jpg scan_box=672,935,780,1014 size=700x512
2026-12-03 15:33:12 UTC  CROP  P12 P12_c01.jpg scan_box=604,1044,770,1156 size=700x472
2026-12-03 15:33:13 UTC  CROP  P12 P12_c02.jpg scan_box=632,1134,1060,1267 size=700x218
2026-12-03 15:33:14 UTC  CROP  P12 P12_c03.jpg scan_box=1575,1034,1645,1117 size=590x700
2026-12-03 15:33:14 UTC  CROP  P13 P13_c01.jpg scan_box=1039,1355,1377,1490 size=700x280
2026-12-03 15:33:15 UTC  CROP  P14 P14_c01.jpg scan_box=627,1540,1324,1675 size=700x136
2026-12-03 15:33:16 UTC  CROP  P15 P15_c01.jpg scan_box=1240,1667,1477,1769 size=700x301
2026-12-03 15:33:16 UTC  CROP  P16 P16_c01.jpg scan_box=429,1927,630,2031 size=700x362
2026-12-03 15:33:17 UTC  CROP  P16 P16_c02.jpg scan_box=635,1913,1192,2015 size=700x128
2026-12-03 15:33:17 UTC  CROP  P17 P17_c01.jpg scan_box=341,2027,821,2160 size=700x194
2026-12-03 15:34:42 UTC  CROP  P13 P13_c02.jpg scan_box=1336,1320,1676,1456 size=700x280 on=page
2026-12-03 15:34:43 UTC  CROP  P04 P04_c02.jpg scan_box=1490,160,1554,258 size=457x700
2026-12-03 15:35:34 UTC  READINGS  places=15 letters=22 seen_sha256=bec3fedde97e7f19d730834e520c83ec1a20a4d00ca1dc2a7561a87c36d15e2c
2026-12-03 15:39:54 UTC  APPLY  places=15 changed=15 page_sha256=c31920258df78ced3ac209f110bc5a0e9a131f1aacc31a4a71e9b7293fcda46c answers_sha256=09011f0970db4beb467978c6c124be00652f37cf87207454595794148c1bf747 unknown_commands=0
2026-12-03 15:40:35 UTC  APPLY  places=15 changed=15 page_sha256=c31920258df78ced3ac209f110bc5a0e9a131f1aacc31a4a71e9b7293fcda46c answers_sha256=68d642706b1df8ad7709f93fac35aa8d6b27e137955e8c645eb5edccb3e2a2c0 unknown_commands=0
2026-12-03 15:40:37 UTC  DONE  all conditions hold
2026-12-03 15:41:22 UTC  DONE  all conditions hold
```
