# How the run worked: Q157x5_09_157-5_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_09_157-5_046

Page: cote 157-5, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P04 (none (G01 x0.71)).

## The log

```
2026-12-03 16:16:15 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=18
2026-12-03 16:18:07 UTC  CROP  P01 P01_c01.jpg scan_box=1084,123,1186,186 size=700x432
2026-12-03 16:18:07 UTC  CROP  P02 P02_c01.jpg scan_box=1177,111,1406,180 size=700x211
2026-12-03 16:18:07 UTC  CROP  P03 P03_c01.jpg scan_box=744,212,1043,304 size=700x215
2026-12-03 16:18:07 UTC  CROP  P06 P06_c01.jpg scan_box=505,620,770,750 size=700x343
2026-12-03 16:18:08 UTC  CROP  P08 P08_c01.jpg scan_box=1415,475,1656,590 size=700x334
2026-12-03 16:18:08 UTC  CROP  P09 P09_c01.jpg scan_box=558,793,857,925 size=700x309
2026-12-03 16:18:08 UTC  CROP  P16 P16_c01.jpg scan_box=618,1392,827,1521 size=700x432 on=G02
2026-12-03 16:18:08 UTC  CROP  P16 P16_c02.jpg scan_box=1152,1575,1359,1682 size=700x362
2026-12-03 16:18:08 UTC  CROP  P17 P17_c01.jpg scan_box=486,2207,573,2262 size=700x443
2026-12-03 16:18:08 UTC  CROP  P18 P18_c01.jpg scan_box=492,2249,641,2345 size=700x451
2026-12-03 16:18:09 UTC  CROP  P18 P18_c02.jpg scan_box=837,2231,1027,2340 size=700x402
2026-12-03 16:20:25 UTC  CROP  P18 P18_c03.jpg scan_box=1553,2181,1677,2296 size=700x649
2026-12-03 16:21:19 UTC  READINGS  places=10 letters=10 seen_sha256=ff9244291440b5448449b9846a86362b786510f68139d4f12e4b0f5b13565077
2026-12-03 16:23:36 UTC  CROP  X01 X01_c01.jpg scan_box=910,308,1010,373 size=700x455 on=G01
2026-12-03 16:25:26 UTC  APPLY  places=10 changed=8 page_sha256=218256e2f03edbf584db1b8f5ebc57fc490dc05329c1c23d9544d73fa8af3ce3 answers_sha256=9ad8eee9eddde4ec22a3b781e7b33963f501d561e86a65210b62c8365739cfff unknown_commands=0
2026-12-03 16:25:26 UTC  DONE  all conditions hold
```
