# How the run worked: Q157x2_62_157-2_312

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_62_157-2_312

Page: cote 157-2, scan 312. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:55 UTC.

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
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:15:37 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=17
2026-12-03 16:17:16 UTC  CROP  P01 P01_c01.jpg scan_box=662,196,937,280 size=700x214
2026-12-03 16:17:16 UTC  CROP  P03 P03_c01.jpg scan_box=373,512,679,619 size=700x245
2026-12-03 16:17:16 UTC  CROP  P04 P04_c01.jpg scan_box=1312,666,1450,834 size=575x700
2026-12-03 16:17:17 UTC  CROP  P04 P04_c02.jpg scan_box=1020,765,1215,865 size=700x359
2026-12-03 16:17:17 UTC  CROP  P06 P06_c01.jpg scan_box=875,956,1099,1074 size=700x369
2026-12-03 16:17:17 UTC  CROP  P07 P07_c01.jpg scan_box=220,1080,826,1226 size=700x169
2026-12-03 16:17:17 UTC  CROP  P10 P10_c01.jpg scan_box=821,1242,1051,1311 size=700x210
2026-12-03 16:17:17 UTC  CROP  P13 P13_c01.jpg scan_box=519,1784,769,1866 size=700x230
2026-12-03 16:17:17 UTC  CROP  P16 P16_c01.jpg scan_box=349,2102,523,2192 size=700x362
2026-12-03 16:17:18 UTC  CROP  X01 X01_c01.jpg scan_box=1145,1369,1395,1551 size=700x510 on=G04
2026-12-03 16:17:18 UTC  CROP  X01 X01_c02.jpg scan_box=607,1477,833,1549 size=700x223 on=G04
2026-12-03 16:18:57 UTC  READINGS  places=8 letters=8 seen_sha256=14e7722557cdd66aa80bfbe0ab3d7416b366d861ae659ce60cff81f1e8dfccac
2026-12-03 16:24:12 UTC  APPLY  places=8 changed=4 page_sha256=15cb1cf4ca840d8547ddbc8cf0acaa73a9d62b0f19791c2b7f25e9f3fb7babec answers_sha256=ccaac4d300512f5413cedd488ebf1e54838446430d3aaad25a315f073ef9b9bd unknown_commands=0
2026-12-03 16:24:12 UTC  DONE  all conditions hold
2026-12-03 16:24:55 UTC  DONE  all conditions hold
```
