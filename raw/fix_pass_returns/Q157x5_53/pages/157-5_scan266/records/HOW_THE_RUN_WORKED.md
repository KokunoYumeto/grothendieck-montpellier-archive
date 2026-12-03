# How the run worked: Q157x5_53_157-5_266

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_53_157-5_266

Page: cote 157-5, scan 266. Written by tools/done.py from out/progress.log, 2026-12-03 17:09:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:04:17 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=22
2026-12-03 17:05:29 UTC  CROP  P03 P03_c01.jpg scan_box=564,468,668,563 size=700x639
2026-12-03 17:05:29 UTC  CROP  P07 P07_c01.jpg scan_box=840,770,920,856 size=651x700
2026-12-03 17:05:29 UTC  CROP  P08 P08_c01.jpg scan_box=175,900,289,1003 size=700x632
2026-12-03 17:05:30 UTC  CROP  P09 P09_c01.jpg scan_box=468,868,649,947 size=700x306
2026-12-03 17:05:30 UTC  CROP  P09 P09_c02.jpg scan_box=655,863,844,936 size=700x270
2026-12-03 17:05:30 UTC  CROP  P13 P13_c01.jpg scan_box=1073,1052,1322,1157 size=700x295
2026-12-03 17:05:31 UTC  CROP  P14 P14_c01.jpg scan_box=87,908,252,1278 size=312x700
2026-12-03 17:05:31 UTC  CROP  P14 P14_c02.jpg scan_box=87,516,233,920 size=253x700
2026-12-03 17:05:32 UTC  CROP  P15 P15_c01.jpg scan_box=258,1321,784,1420 size=700x132
2026-12-03 17:05:32 UTC  CROP  P21 P21_c01.jpg scan_box=1510,2194,1667,2278 size=700x375
2026-12-03 17:07:14 UTC  READINGS  places=8 letters=8 seen_sha256=fa17d63fb2c46b48528eafe6d4da5050869538336b512abc855f0a4bdf31b2cb
2026-12-03 17:09:16 UTC  APPLY  places=8 changed=7 page_sha256=f059121f83ca3ba970c8c1c15938153a195efa8b4abecda79abe834c8658ce12 answers_sha256=cbe5dd2f56b15c0851ecb16bcbd4e0ec051d618e3d97da51d904f583673cd765 unknown_commands=0
2026-12-03 17:09:16 UTC  DONE  all conditions hold
```
