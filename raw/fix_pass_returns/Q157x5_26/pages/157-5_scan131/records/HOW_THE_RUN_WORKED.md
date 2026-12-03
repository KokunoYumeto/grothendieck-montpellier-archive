# How the run worked: Q157x5_26_157-5_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_26_157-5_131

Page: cote 157-5, scan 131. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:51 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=21
2026-12-03 15:24:56 UTC  CROP  P01 P01_c01.jpg scan_box=489,191,554,260 size=659x700
2026-12-03 15:24:56 UTC  CROP  P01 P01_c02.jpg scan_box=1349,144,1491,225 size=700x399
2026-12-03 15:24:57 UTC  CROP  P02 P02_c01.jpg scan_box=611,273,805,357 size=700x303 on=G01
2026-12-03 15:24:57 UTC  CROP  P03 P03_c01.jpg scan_box=664,437,963,561 size=700x290
2026-12-03 15:24:57 UTC  CROP  P05 P05_c01.jpg scan_box=816,967,977,1067 size=700x435
2026-12-03 15:24:58 UTC  CROP  P06 P06_c01.jpg scan_box=1154,936,1287,1038 size=700x537
2026-12-03 15:24:58 UTC  CROP  P11 P11_c01.jpg scan_box=534,1370,788,1494 size=700x342
2026-12-03 15:24:58 UTC  CROP  P11 P11_c02.jpg scan_box=875,1396,1090,1509 size=700x368
2026-12-03 15:24:58 UTC  CROP  P13 P13_c01.jpg scan_box=1171,1581,1310,1674 size=700x468
2026-12-03 15:24:59 UTC  CROP  P17 P17_c01.jpg scan_box=359,2190,614,2272 size=700x225
2026-12-03 15:24:59 UTC  CROP  P21 P21_c01.jpg scan_box=1154,2166,1348,2290 size=700x447
2026-12-03 15:26:02 UTC  READINGS  places=8 letters=8 seen_sha256=bd3bb9bd7aa1b4badba8431c41e7bd5d0b9103250f173de1daa4b05bfcaa1ef0
2026-12-03 15:26:49 UTC  CROP  P01 P01_c03.jpg scan_box=305,204,405,269 size=700x455
2026-12-03 15:27:33 UTC  APPLY  places=8 changed=7 page_sha256=a60eda81ae1a09bc05a18db9d9b1f242b4417fec2cc663e6947ba738699e0ede answers_sha256=a61f7f8c4fadae4d57ae788107abecf8c718dcdfbb31e247383586bf7eeb5b26 unknown_commands=0
2026-12-03 15:27:33 UTC  DONE  all conditions hold
```
