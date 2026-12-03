# How the run worked: Q156x9_06_156-9_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_06_156-9_031

Page: cote 156-9, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: P26 (none (G04 x1.00)).

## The log

```
2026-12-03 15:06:00 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=32
2026-12-03 15:07:41 UTC  CROP  P02 P02_c01.jpg scan_box=424,218,514,298 size=700x622
2026-12-03 15:07:41 UTC  CROP  P03 P03_c01.jpg scan_box=530,186,815,264 size=700x192
2026-12-03 15:07:41 UTC  CROP  P06 P06_c01.jpg scan_box=165,653,364,763 size=700x387
2026-12-03 15:07:41 UTC  CROP  P07 P07_c01.jpg scan_box=460,652,662,726 size=700x256
2026-12-03 15:07:42 UTC  CROP  P09 P09_c01.jpg scan_box=1012,647,1205,725 size=700x283
2026-12-03 15:07:42 UTC  CROP  P11 P11_c01.jpg scan_box=350,733,605,813 size=700x220
2026-12-03 15:07:42 UTC  CROP  P13 P13_c01.jpg scan_box=1134,733,1349,806 size=700x238
2026-12-03 15:07:42 UTC  CROP  P19 P19_c01.jpg scan_box=489,1094,576,1169 size=700x603
2026-12-03 15:07:42 UTC  CROP  P21 P21_c01.jpg scan_box=745,1159,912,1264 size=700x440
2026-12-03 15:07:43 UTC  CROP  P23 P23_c01.jpg scan_box=1263,1288,1375,1368 size=700x500
2026-12-03 15:07:43 UTC  CROP  P24 P24_c01.jpg scan_box=646,1364,989,1461 size=700x198
2026-12-03 15:07:43 UTC  CROP  P25 P25_c01.jpg scan_box=464,1459,754,1572 size=700x273
2026-12-03 15:07:43 UTC  CROP  P27 P27_c01.jpg scan_box=617,1552,993,1650 size=700x182
2026-12-03 15:07:43 UTC  CROP  P28 P28_c01.jpg scan_box=1216,1594,1491,1669 size=700x191
2026-12-03 15:07:44 UTC  CROP  P29 P29_c01.jpg scan_box=1280,1651,1551,1736 size=700x220
2026-12-03 15:07:44 UTC  CROP  P30 P30_c01.jpg scan_box=219,1962,544,2050 size=700x190
2026-12-03 15:07:44 UTC  CROP  P31 P31_c01.jpg scan_box=600,1950,1182,2043 size=700x112
2026-12-03 15:07:44 UTC  CROP  P31 P31_c02.jpg scan_box=1363,1952,1553,2048 size=700x354
2026-12-03 15:07:45 UTC  CROP  P32 P32_c01.jpg scan_box=376,2033,934,2108 size=700x94
2026-12-03 15:07:45 UTC  CROP  P32 P32_c02.jpg scan_box=1078,2024,1304,2108 size=700x260
2026-12-03 15:07:45 UTC  CROP  P33 P33_c01.jpg scan_box=23,578,602,1097 size=700x627 on=page.jpg
2026-12-03 15:07:45 UTC  CROP  P33 P33_c02.jpg scan_box=7,1001,566,1535 size=700x669 on=page.jpg
2026-12-03 15:09:58 UTC  CROP  P33 P33_c03.jpg scan_box=63,299,662,794 size=700x578 on=page.jpg
2026-12-03 15:10:25 UTC  READINGS  places=20 letters=38 seen_sha256=2079173dfe942b85bb49a6751183b1e1eef4d95f29cc991c613860f660e8f8bd
2026-12-03 15:15:49 UTC  CROP  X01 X01_c01.jpg scan_box=446,474,540,565 size=700x678 on=G02
2026-12-03 15:20:06 UTC  APPLY  places=20 changed=13 page_sha256=412eb3807b5bf33da1c0f8bcbf7cfeacf48da86bd05c9d48aef9454f79f81552 answers_sha256=3bc25eb111ea6ef8882328fd581e78fe934bee6c38aae562bcc90f1aee243580 unknown_commands=0
2026-12-03 15:20:06 UTC  DONE  all conditions hold
2026-12-03 15:28:48 UTC  DONE  all conditions hold
```
