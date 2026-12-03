# How the run worked: Q57_12_57_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_12_57_185

Page: cote 57, scan 185. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:16 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=15
2026-12-03 15:26:05 UTC  CROP  P01 P01_c01.jpg scan_box=912,171,1045,246 size=700x395
2026-12-03 15:26:05 UTC  CROP  P02 P02_c01.jpg scan_box=1042,157,1237,244 size=700x312
2026-12-03 15:26:06 UTC  CROP  P04 P04_c01.jpg scan_box=292,474,348,531 size=688x700
2026-12-03 15:26:06 UTC  CROP  P05 P05_c01.jpg scan_box=345,467,771,545 size=700x128
2026-12-03 15:26:07 UTC  CROP  P06 P06_c01.jpg scan_box=883,457,977,528 size=700x529
2026-12-03 15:26:07 UTC  CROP  P10 P10_c01.jpg scan_box=815,794,1361,909 size=700x147
2026-12-03 15:26:07 UTC  CROP  P11 P11_c01.jpg scan_box=736,981,873,1057 size=700x388
2026-12-03 15:26:07 UTC  CROP  P13 P13_c01.jpg scan_box=718,1421,829,1492 size=700x448
2026-12-03 15:26:08 UTC  CROP  P13 P13_c02.jpg scan_box=1213,1413,1392,1558 size=700x567
2026-12-03 15:26:08 UTC  CROP  P13 P13_c03.jpg scan_box=1052,1581,1197,1696 size=700x555
2026-12-03 15:26:08 UTC  CROP  P14 P14_c01.jpg scan_box=713,1693,985,1784 size=700x234
2026-12-03 15:26:49 UTC  READINGS  places=9 letters=17 seen_sha256=180ae0c0c1a22c61a2f64fabe53d17deb21dcc6e681c3786c6cac7e83b92bec1
2026-12-03 15:27:15 UTC  CROP  P13 P13_c04.jpg scan_box=1318,1568,1470,1637 size=700x318
2026-12-03 15:27:15 UTC  CROP  X01 X01_c01.jpg scan_box=312,1824,492,1933 size=700x424 on=G04
2026-12-03 15:28:24 UTC  APPLY  places=9 changed=3 page_sha256=dece9996274603e7cd1c7c2e45a4d30fab8c55a864b91e07da022aaca6cdaa21 answers_sha256=5004b52bbf8cea8ba883d4121570c2db95ef18989de716db5dd7bbeaa6652e84 unknown_commands=0
2026-12-03 15:28:24 UTC  DONE  all conditions hold
```
