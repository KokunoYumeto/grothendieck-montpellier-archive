# How the run worked: Q157x3_01_157-3_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_01_157-3_006

Page: cote 157-3, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:18 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=14
2026-12-03 15:40:43 UTC  CROP  P01 P01_c01.jpg scan_box=521,146,722,215 size=700x240
2026-12-03 15:40:43 UTC  CROP  P01 P01_c02.jpg scan_box=864,142,1073,212 size=700x234
2026-12-03 15:40:44 UTC  CROP  X01 X01_c01.jpg scan_box=886,338,1005,404 size=700x388 on=G01
2026-12-03 15:40:45 UTC  CROP  X01 X01_c02.jpg scan_box=887,541,1053,605 size=700x270 on=G01
2026-12-03 15:40:45 UTC  CROP  P04 P04_c01.jpg scan_box=816,938,1097,1024 size=700x214
2026-12-03 15:40:46 UTC  CROP  P05 P05_c01.jpg scan_box=268,1065,550,1149 size=700x209
2026-12-03 15:40:47 UTC  CROP  P06 P06_c01.jpg scan_box=514,1027,798,1143 size=700x286
2026-12-03 15:40:47 UTC  CROP  P09 P09_c01.jpg scan_box=490,1511,599,1585 size=700x475
2026-12-03 15:40:48 UTC  CROP  P10 P10_c01.jpg scan_box=536,1596,629,1669 size=700x549
2026-12-03 15:40:49 UTC  CROP  P14 P14_c01.jpg scan_box=629,2161,803,2281 size=700x483
2026-12-03 15:40:50 UTC  CROP  P14 P14_c02.jpg scan_box=929,2153,1561,2271 size=700x131
2026-12-03 15:41:55 UTC  CROP  P14 P14_c03.jpg scan_box=707,2155,826,2256 size=700x594
2026-12-03 15:42:15 UTC  READINGS  places=7 letters=7 seen_sha256=7af917861cba26d9f7576918f0fc8143b304d478a2a65802ade1ce4d3bfa3fe7
2026-12-03 15:47:05 UTC  APPLY  places=7 changed=7 page_sha256=371c5305691249b7aa1a16dd96eceb426c279a0f93f2c7da716b96aef575b77e answers_sha256=7bf01f4e63594ce9645a2c98d7f6253c56f864407222775dff285f400e6bc5ea unknown_commands=0
2026-12-03 15:47:05 UTC  DONE  all conditions hold
2026-12-03 15:47:34 UTC  DONE  all conditions hold
```
