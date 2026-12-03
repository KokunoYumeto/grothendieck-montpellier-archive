# How the run worked: Q157x1_53_157-1_270

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_53_157-1_270

Page: cote 157-1, scan 270. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:47:02 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=16
2026-12-03 18:47:35 UTC  CROP  P02 P02_c01.jpg scan_box=248,220,660,336 size=700x197
2026-12-03 18:47:36 UTC  CROP  P04 P04_c01.jpg scan_box=378,439,688,570 size=700x296
2026-12-03 18:47:36 UTC  CROP  P04 P04_c02.jpg scan_box=790,422,1164,532 size=700x206
2026-12-03 18:47:36 UTC  CROP  P06 P06_c01.jpg scan_box=486,750,668,849 size=700x381
2026-12-03 18:47:36 UTC  CROP  P13 P13_c01.jpg scan_box=927,1564,1212,1658 size=700x231
2026-12-03 18:47:36 UTC  CROP  P14 P14_c01.jpg scan_box=1200,1629,1534,1751 size=700x256
2026-12-03 18:47:36 UTC  CROP  P15 P15_c01.jpg scan_box=624,1935,827,2044 size=700x376
2026-12-03 18:47:37 UTC  CROP  P16 P16_c01.jpg scan_box=654,2258,930,2343 size=700x216
2026-12-03 18:47:37 UTC  CROP  P16 P16_c02.jpg scan_box=915,2184,1287,2326 size=700x267
2026-12-03 18:48:21 UTC  READINGS  places=7 letters=7 seen_sha256=ed8216845d34b0b7145327d5556f27236a18ea498c7e096cd7bdaf8c33d52b8d
2026-12-03 18:50:13 UTC  APPLY  places=7 changed=7 page_sha256=833d835e8d87f38000c5b26a9481f694106c40bf1ef29ac0b01aaf130482fc95 answers_sha256=52beec78f416be959adb96d091db36915434bfbbd0cb8e63bcad5dfd7b1d89e6 unknown_commands=0
2026-12-03 18:50:13 UTC  DONE  all conditions hold
2026-12-03 18:50:33 UTC  DONE  all conditions hold
```
