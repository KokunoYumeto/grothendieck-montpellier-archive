# How the run worked: Q157x5a_22_157-5_639

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_22_157-5_639

Page: cote 157-5, scan 639. Written by tools/done.py from out/progress.log, 2026-12-03 16:23:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:03:51 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=16
2026-12-03 16:04:29 UTC  CROP  P01 P01_c01.jpg scan_box=218,110,410,210 size=700x365
2026-12-03 16:04:29 UTC  CROP  P02 P02_c01.jpg scan_box=495,96,792,220 size=700x292
2026-12-03 16:04:30 UTC  CROP  P03 P03_c01.jpg scan_box=984,89,1439,216 size=700x195
2026-12-03 16:04:30 UTC  CROP  P04 P04_c01.jpg scan_box=422,216,521,309 size=700x658
2026-12-03 16:04:30 UTC  CROP  P07 P07_c01.jpg scan_box=1061,610,1324,691 size=700x216
2026-12-03 16:04:30 UTC  CROP  P10 P10_c01.jpg scan_box=884,996,1188,1124 size=700x295
2026-12-03 16:04:31 UTC  CROP  P10 P10_c02.jpg scan_box=1347,1012,1524,1097 size=700x336
2026-12-03 16:04:31 UTC  CROP  P13 P13_c01.jpg scan_box=842,1233,1013,1310 size=700x315
2026-12-03 16:04:31 UTC  CROP  P15 P15_c01.jpg scan_box=1135,2153,1253,2234 size=700x481
2026-12-03 16:04:32 UTC  CROP  X01 X01_c01.jpg scan_box=859,280,976,358 size=700x467 on=G01
2026-12-03 16:04:32 UTC  CROP  X01 X01_c02.jpg scan_box=879,449,984,503 size=700x360 on=G01
2026-12-03 16:05:49 UTC  READINGS  places=8 letters=8 seen_sha256=6506e57ffa3a3f95a4dc9f2e8f51a6688fb48dc5c6ffde2def06a562e7c1a1a7
2026-12-03 16:08:47 UTC  APPLY  places=8 changed=9 page_sha256=8465922e637e60a3fbb2bae0757e59a36476f8dfceb71c2d366e170135c0cd8f answers_sha256=461559bb53a5253eeb56c791cbad10a6dae600668dedf1226d31f594e76f1754 unknown_commands=0
2026-12-03 16:08:47 UTC  DONE  all conditions hold
2026-12-03 16:23:15 UTC  DONE  all conditions hold
```
