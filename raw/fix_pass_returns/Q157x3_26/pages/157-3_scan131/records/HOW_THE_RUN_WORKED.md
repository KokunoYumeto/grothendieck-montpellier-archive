# How the run worked: Q157x3_26_157-3_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_26_157-3_131

Page: cote 157-3, scan 131. Written by tools/done.py from out/progress.log, 2026-12-03 18:43:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:34:19 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=15
2026-12-03 18:35:31 UTC  CROP  P01 P01_c01.jpg scan_box=700,85,817,143 size=700x347
2026-12-03 18:35:31 UTC  CROP  P03 P03_c01.jpg scan_box=1241,242,1494,312 size=700x194
2026-12-03 18:35:31 UTC  CROP  P04 P04_c01.jpg scan_box=422,313,678,413 size=700x273
2026-12-03 18:35:31 UTC  CROP  P05 P05_c01.jpg scan_box=1235,974,1384,1046 size=700x338
2026-12-03 18:35:31 UTC  CROP  P06 P06_c01.jpg scan_box=1392,987,1508,1046 size=700x356
2026-12-03 18:35:31 UTC  CROP  P07 P07_c01.jpg scan_box=503,1306,718,1364 size=700x189
2026-12-03 18:35:31 UTC  CROP  P09 P09_c01.jpg scan_box=243,1559,400,1643 size=700x375
2026-12-03 18:35:32 UTC  CROP  P10 P10_c01.jpg scan_box=242,1716,403,1796 size=700x348
2026-12-03 18:35:32 UTC  CROP  P13 P13_c01.jpg scan_box=1396,2039,1602,2107 size=700x231
2026-12-03 18:35:32 UTC  CROP  P14 P14_c01.jpg scan_box=913,2103,1014,2164 size=700x423
2026-12-03 18:35:32 UTC  CROP  P15 P15_c01.jpg scan_box=272,2213,366,2283 size=700x521
2026-12-03 18:35:32 UTC  CROP  P15 P15_c02.jpg scan_box=834,2165,1011,2233 size=700x269
2026-12-03 18:35:33 UTC  CROP  P15 P15_c03.jpg scan_box=862,2264,1092,2337 size=700x222
2026-12-03 18:37:39 UTC  CROP  P15 P15_c04.jpg scan_box=557,2222,637,2302 size=700x700
2026-12-03 18:38:22 UTC  READINGS  places=11 letters=11 seen_sha256=45f67dc892f307fc22ae40e777a6151386103591a988a364290ea578eae65a8d
2026-12-03 18:43:31 UTC  APPLY  places=11 changed=8 page_sha256=a9e2af3059800b161f0b08c1d79e90ef434965f116791784644838d15baf35f6 answers_sha256=54d8c9221d192b66ea8d4ea6c955c44d1e512f689d942293b012caf4a5b0a6f9 unknown_commands=0
2026-12-03 18:43:31 UTC  DONE  all conditions hold
2026-12-03 18:43:58 UTC  DONE  all conditions hold
```
