# How the run worked: Q157x1_29_157-1_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_29_157-1_149

Page: cote 157-1, scan 149. Written by tools/done.py from out/progress.log, 2026-12-03 16:41:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:31:15 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=7
2026-12-03 16:31:48 UTC  CROP  P01 P01_c01.jpg scan_box=459,181,1016,494 size=700x393
2026-12-03 16:31:48 UTC  CROP  P01 P01_c02.jpg scan_box=1033,157,1436,304 size=700x255
2026-12-03 16:31:48 UTC  CROP  P01 P01_c03.jpg scan_box=559,429,1519,640 size=700x154
2026-12-03 16:31:48 UTC  CROP  P02 P02_c01.jpg scan_box=318,748,1080,890 size=700x130
2026-12-03 16:31:48 UTC  CROP  P04 P04_c01.jpg scan_box=742,1342,1094,1460 size=700x235
2026-12-03 16:31:48 UTC  CROP  P06 P06_c01.jpg scan_box=838,1865,1192,1998 size=700x263
2026-12-03 16:31:49 UTC  CROP  P07 P07_c01.jpg scan_box=625,2052,1286,2252 size=700x212
2026-12-03 16:31:49 UTC  CROP  P07 P07_c02.jpg scan_box=1262,2001,1640,2321 size=700x593
2026-12-03 16:33:05 UTC  READINGS  places=5 letters=5 seen_sha256=475dd1833128da801c4a705b0de7643504909568b9a7170e7cdea5331cff5270
2026-12-03 16:34:58 UTC  APPLY  places=5 changed=5 page_sha256=317b4e9a90ae1f77dae7d6b37fcabfe493e15db0602cec25d3c563e3a7fe7ecb answers_sha256=52f29d138aa2365d87c95a7811401201065fd5c047d5b356db370705f85b2603 unknown_commands=0
2026-12-03 16:34:58 UTC  DONE  all conditions hold
2026-12-03 16:41:59 UTC  DONE  all conditions hold
```
