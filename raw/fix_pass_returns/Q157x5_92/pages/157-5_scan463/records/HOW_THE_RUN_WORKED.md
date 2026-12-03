# How the run worked: Q157x5_92_157-5_463

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_92_157-5_463

Page: cote 157-5, scan 463. Written by tools/done.py from out/progress.log, 2026-12-03 16:10:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P04 (none (G01 x0.76)).

## The log

```
2026-12-03 15:45:11 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=25
2026-12-03 15:46:13 UTC  CROP  P01 P01_c01.jpg scan_box=242,122,317,210 size=597x700
2026-12-03 15:46:14 UTC  CROP  P07 P07_c01.jpg scan_box=256,643,598,743 size=700x205
2026-12-03 15:46:15 UTC  CROP  P08 P08_c01.jpg scan_box=1192,600,1428,685 size=700x252
2026-12-03 15:46:15 UTC  CROP  P11 P11_c01.jpg scan_box=928,966,1000,1026 size=700x583
2026-12-03 15:46:16 UTC  CROP  P12 P12_c01.jpg scan_box=843,1025,1574,1145 size=700x115
2026-12-03 15:46:19 UTC  CROP  P15 P15_c01.jpg scan_box=389,1396,554,1491 size=700x403
2026-12-03 15:46:20 UTC  CROP  P18 P18_c01.jpg scan_box=419,1531,1033,1666 size=700x154
2026-12-03 15:46:21 UTC  CROP  P18 P18_c02.jpg scan_box=992,1474,1569,1594 size=700x146
2026-12-03 15:46:22 UTC  CROP  P20 P20_c01.jpg scan_box=1251,1572,1392,1707 size=700x670
2026-12-03 15:46:23 UTC  CROP  P22 P22_c01.jpg scan_box=312,1887,484,1988 size=700x411
2026-12-03 15:46:24 UTC  CROP  P23 P23_c01.jpg scan_box=328,2010,503,2133 size=700x492
2026-12-03 15:47:38 UTC  CROP  P26 P26_c01.jpg scan_box=12,788,353,1278 size=487x700
2026-12-03 15:47:39 UTC  CROP  P26 P26_c02.jpg scan_box=15,1234,341,1748 size=444x700
2026-12-03 15:47:40 UTC  CROP  P26 P26_c03.jpg scan_box=14,1672,327,2000 size=668x700
2026-12-03 15:48:59 UTC  READINGS  places=12 letters=12 seen_sha256=6140daee2ef60339d5e75ca62e98b8c4121003d7009430d9b79ec0aa04897ef3
2026-12-03 15:53:05 UTC  APPLY  places=12 changed=8 page_sha256=9e3bfe5d589415fd43e038ae91c007f2e37997ed05633400ddcb28baf6450f3e answers_sha256=ed733a9efb37a000f6cf33e4af9297887645eb2dde15e94338630fb763690a30 unknown_commands=1
2026-12-03 15:53:05 UTC  DONE  all conditions hold
2026-12-03 15:54:13 UTC  DONE  all conditions hold
2026-12-03 16:02:54 UTC  CROP  X01 X01_c01.jpg scan_box=253,412,566,510 size=700x219 on=G01
2026-12-03 16:04:27 UTC  APPLY  places=12 changed=9 page_sha256=3e98c7bf01338f4b582cb166b48cd3b73818288673634c513eb0604cb28649a7 answers_sha256=ed733a9efb37a000f6cf33e4af9297887645eb2dde15e94338630fb763690a30 unknown_commands=1
2026-12-03 16:04:27 UTC  DONE  all conditions hold
2026-12-03 16:10:29 UTC  DONE  all conditions hold
```
