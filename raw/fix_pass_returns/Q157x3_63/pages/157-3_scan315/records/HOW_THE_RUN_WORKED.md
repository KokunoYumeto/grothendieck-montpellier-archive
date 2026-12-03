# How the run worked: Q157x3_63_157-3_315

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_63_157-3_315

Page: cote 157-3, scan 315. Written by tools/done.py from out/progress.log, 2026-12-03 18:25:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:22:12 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=8
2026-12-03 18:22:38 UTC  CROP  P02 P02_c01.jpg scan_box=1117,249,1364,356 size=700x303
2026-12-03 18:22:38 UTC  CROP  P03 P03_c01.jpg scan_box=207,530,737,628 size=700x129
2026-12-03 18:22:38 UTC  CROP  P04 P04_c01.jpg scan_box=225,686,957,777 size=700x87
2026-12-03 18:22:38 UTC  CROP  P05 P05_c01.jpg scan_box=542,809,916,942 size=700x249
2026-12-03 18:22:38 UTC  CROP  P05 P05_c02.jpg scan_box=517,912,936,1104 size=700x321
2026-12-03 18:22:38 UTC  CROP  P07 P07_c01.jpg scan_box=168,1966,535,2092 size=700x240
2026-12-03 18:22:38 UTC  CROP  P09 P09_c01.jpg scan_box=7,15,347,482 size=510x700 on=page.jpg
2026-12-03 18:23:40 UTC  READINGS  places=6 letters=6 seen_sha256=91c39dd827de7061018fd1d61117c4e9d765c1609cb4d86822696666be0b4243
2026-12-03 18:24:34 UTC  CROP  P03 P03_c02.jpg scan_box=1373,459,1485,521 size=700x388
2026-12-03 18:24:34 UTC  CROP  P05 P05_c03.jpg scan_box=735,891,826,1098 size=308x700
2026-12-03 18:24:35 UTC  CROP  X01 X01_c01.jpg scan_box=406,29,659,180 size=700x418 on=G01
2026-12-03 18:25:33 UTC  APPLY  places=6 changed=5 page_sha256=39b06b6b5d2bf703f0d206d35ff11d0c8d6d6dfd1b34d5ee02bc3988797684ab answers_sha256=90da961149826b0f883e548603a4baa49ad9b1cb583a0a14723d8c685c06daae unknown_commands=0
2026-12-03 18:25:33 UTC  DONE  all conditions hold
```
