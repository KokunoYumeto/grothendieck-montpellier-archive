# How the run worked: Q157x2_14_157-2_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_14_157-2_069

Page: cote 157-2, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:38 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=15
2026-12-03 15:30:35 UTC  CROP  P01 P01_c01.jpg scan_box=545,188,779,380 size=700x574
2026-12-03 15:30:35 UTC  CROP  P01 P01_c02.jpg scan_box=795,203,951,306 size=700x462
2026-12-03 15:30:35 UTC  CROP  P03 P03_c01.jpg scan_box=230,481,333,560 size=700x537
2026-12-03 15:30:36 UTC  CROP  P05 P05_c01.jpg scan_box=1174,450,1358,530 size=700x304
2026-12-03 15:30:36 UTC  CROP  P06 P06_c01.jpg scan_box=472,574,830,675 size=700x197
2026-12-03 15:30:36 UTC  CROP  P06 P06_c02.jpg scan_box=824,561,1303,661 size=700x146
2026-12-03 15:30:37 UTC  CROP  P07 P07_c01.jpg scan_box=344,689,575,780 size=700x276
2026-12-03 15:30:37 UTC  CROP  P09 P09_c01.jpg scan_box=927,1127,990,1192 size=678x700
2026-12-03 15:30:37 UTC  CROP  P15 P15_c01.jpg scan_box=788,2097,875,2181 size=700x676
2026-12-03 15:31:19 UTC  READINGS  places=7 letters=7 seen_sha256=b5b3b85774466222250c848e001cb8404d0c31d160904dcb3e6b8b27a60b8c7f
2026-12-03 15:32:03 UTC  CROP  P03 P03_c02.jpg scan_box=270,480,554,563 size=700x205
2026-12-03 15:32:52 UTC  APPLY  places=7 changed=6 page_sha256=d57f166a66aa097a0cb0df20cf58664ddcf538a5f981afa15976f37dec060534 answers_sha256=2df0216cbac8bffac860375c81ad7bc5c55ee141e7454b402325359724c81baa unknown_commands=0
2026-12-03 15:32:52 UTC  DONE  all conditions hold
```
