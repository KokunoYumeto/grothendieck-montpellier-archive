# How the run worked: Q157x2_14_157-2_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_14_157-2_072

Page: cote 157-2, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:12 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=21
2026-12-03 15:48:07 UTC  CROP  P02 P02_c01.jpg scan_box=116,269,388,351 size=700x211
2026-12-03 15:48:07 UTC  CROP  P03 P03_c01.jpg scan_box=1146,288,1333,362 size=700x277
2026-12-03 15:48:08 UTC  CROP  P04 P04_c01.jpg scan_box=1302,366,1613,465 size=700x223
2026-12-03 15:48:08 UTC  CROP  P05 P05_c01.jpg scan_box=459,433,710,566 size=700x371
2026-12-03 15:48:08 UTC  CROP  P05 P05_c02.jpg scan_box=695,437,874,545 size=700x422
2026-12-03 15:48:08 UTC  CROP  P06 P06_c01.jpg scan_box=1346,554,1595,660 size=700x298
2026-12-03 15:48:09 UTC  CROP  P07 P07_c01.jpg scan_box=786,807,917,921 size=700x609
2026-12-03 15:48:09 UTC  CROP  P07 P07_c02.jpg scan_box=1029,806,1165,893 size=700x448
2026-12-03 15:48:09 UTC  CROP  P11 P11_c01.jpg scan_box=594,1217,825,1306 size=700x270
2026-12-03 15:48:09 UTC  CROP  P15 P15_c01.jpg scan_box=845,1455,929,1540 size=692x700
2026-12-03 15:48:09 UTC  CROP  P16 P16_c01.jpg scan_box=1192,1448,1526,1546 size=700x205
2026-12-03 15:48:10 UTC  CROP  P18 P18_c01.jpg scan_box=658,1846,718,1925 size=532x700
2026-12-03 15:49:26 UTC  READINGS  places=10 letters=10 seen_sha256=79d4cd8eaa0c5b3fab0bcf3797c1bb29527a76b94dc26a7e9bd5d73ed440d5bc
2026-12-03 15:53:12 UTC  APPLY  places=10 changed=6 page_sha256=0a9895dcb4b8562f4b657c1267070cfbf044860d75c8499cb67b98900547daaf answers_sha256=6e67316f42fd0f34e08159d5d6f47f5b6f72e756a0df393beb0fe52ba91fa606 unknown_commands=0
2026-12-03 15:53:12 UTC  DONE  all conditions hold
2026-12-03 15:53:44 UTC  DONE  all conditions hold
```
