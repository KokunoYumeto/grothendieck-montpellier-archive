# How the run worked: Q157x5_10_157-5_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_10_157-5_052

Page: cote 157-5, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:39 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-03 15:42:01 UTC  CROP  P01 P01_c01.jpg scan_box=1160,31,1491,170 size=700x294
2026-12-03 15:42:02 UTC  CROP  P02 P02_c01.jpg scan_box=462,318,611,380 size=700x291
2026-12-03 15:42:02 UTC  CROP  P03 P03_c01.jpg scan_box=1060,413,1152,485 size=700x548
2026-12-03 15:42:03 UTC  CROP  P04 P04_c01.jpg scan_box=282,580,371,643 size=700x496
2026-12-03 15:42:03 UTC  CROP  P05 P05_c01.jpg scan_box=208,651,401,757 size=700x384
2026-12-03 15:42:03 UTC  CROP  P07 P07_c01.jpg scan_box=885,609,1243,696 size=700x170
2026-12-03 15:42:04 UTC  CROP  P09 P09_c01.jpg scan_box=795,976,1017,1072 size=700x303
2026-12-03 15:42:04 UTC  CROP  P10 P10_c01.jpg scan_box=1123,1071,1568,1160 size=700x140
2026-12-03 15:42:04 UTC  CROP  P13 P13_c01.jpg scan_box=941,1437,1145,1570 size=700x456
2026-12-03 15:42:04 UTC  CROP  P15 P15_c01.jpg scan_box=1034,1777,1470,1868 size=700x146
2026-12-03 15:42:05 UTC  CROP  P16 P16_c01.jpg scan_box=982,2017,1240,2128 size=700x301
2026-12-03 15:42:05 UTC  CROP  P18 P18_c01.jpg scan_box=991,2224,1091,2331 size=654x700
2026-12-03 15:43:18 UTC  READINGS  places=12 letters=12 seen_sha256=c6dfe16f0f56ccdac8738262494c31e883de0e88aae40b659cdf34d795ab267f
2026-12-03 15:44:19 UTC  CROP  P10 P10_c02.jpg scan_box=728,1155,881,1243 size=700x403
2026-12-03 15:46:45 UTC  APPLY  places=12 changed=10 page_sha256=024f8baf5bfcb099fbaec31281af173529f337aae3cf207793cd836d82265e18 answers_sha256=2aa89c02889ee92c5a2da7d98be832cf6beed628f62fedb4d1ead3d8d730885f unknown_commands=0
2026-12-03 15:46:45 UTC  DONE  all conditions hold
2026-12-03 16:05:50 UTC  DONE  all conditions hold
```
