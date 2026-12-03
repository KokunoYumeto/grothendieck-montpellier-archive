# How the run worked: Q157x1_13_157-1_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_13_157-1_062

Page: cote 157-1, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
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
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:46 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=18
2026-12-03 15:23:24 UTC  CROP  P01 P01_c01.jpg scan_box=738,59,940,188 size=700x447
2026-12-03 15:23:24 UTC  CROP  P01 P01_c02.jpg scan_box=992,174,1215,316 size=700x446
2026-12-03 15:23:25 UTC  CROP  P02 P02_c01.jpg scan_box=624,641,825,711 size=700x244
2026-12-03 15:23:26 UTC  CROP  P05 P05_c01.jpg scan_box=205,1022,300,1098 size=700x560
2026-12-03 15:23:27 UTC  CROP  P10 P10_c01.jpg scan_box=655,1625,939,1717 size=700x227
2026-12-03 15:23:27 UTC  CROP  P12 P12_c01.jpg scan_box=1158,1780,1331,1851 size=700x287
2026-12-03 15:23:28 UTC  CROP  P13 P13_c01.jpg scan_box=830,1874,1007,1948 size=700x293
2026-12-03 15:23:29 UTC  CROP  P13 P13_c02.jpg scan_box=1196,1859,1518,1969 size=700x239
2026-12-03 15:23:30 UTC  CROP  P18 P18_c01.jpg scan_box=627,2306,896,2358 size=700x135
2026-12-03 15:23:55 UTC  CROP  X01 X01_c01.jpg scan_box=1484,1333,1615,1446 size=700x604 on=G04
2026-12-03 15:24:43 UTC  READINGS  places=7 letters=7 seen_sha256=6f4ac4f5d42b8dfb0b8df7ca59e8a130fd5af4ac3cd220c56683ebc65131f541
2026-12-03 15:26:54 UTC  APPLY  places=7 changed=6 page_sha256=894911427fa9837c25a9434681e59219a0f060fe8ef852255b2211d3653b072b answers_sha256=c16248e2f1b95c74a4c5f83e9f1e31a4185e181e1739b24171c1ee0d7c579d97 unknown_commands=0
2026-12-03 15:26:55 UTC  DONE  all conditions hold
```
