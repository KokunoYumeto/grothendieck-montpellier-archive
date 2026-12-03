# How the run worked: Q157x1_11_157-1_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_11_157-1_053

Page: cote 157-1, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:20 UTC.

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
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:57 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=17
2026-12-03 15:18:35 UTC  CROP  P02 P02_c01.jpg scan_box=910,317,1007,407 size=700x649
2026-12-03 15:18:35 UTC  CROP  P06 P06_c01.jpg scan_box=620,498,851,581 size=700x252
2026-12-03 15:18:36 UTC  CROP  P07 P07_c01.jpg scan_box=517,624,744,724 size=700x308
2026-12-03 15:18:36 UTC  CROP  P08 P08_c01.jpg scan_box=882,614,1025,825 size=474x700
2026-12-03 15:18:36 UTC  CROP  P08 P08_c02.jpg scan_box=1136,603,1282,716 size=700x542
2026-12-03 15:18:36 UTC  CROP  P10 P10_c01.jpg scan_box=759,894,857,949 size=700x393
2026-12-03 15:18:36 UTC  CROP  P11 P11_c01.jpg scan_box=895,938,1228,1045 size=700x225
2026-12-03 15:18:37 UTC  CROP  P12 P12_c01.jpg scan_box=719,1250,921,1313 size=700x218
2026-12-03 15:18:37 UTC  CROP  P14 P14_c01.jpg scan_box=1359,1388,1573,1465 size=700x252
2026-12-03 15:18:37 UTC  CROP  P16 P16_c01.jpg scan_box=694,2031,773,2114 size=666x700
2026-12-03 15:18:37 UTC  CROP  P16 P16_c02.jpg scan_box=1323,1881,1418,1954 size=700x538
2026-12-03 15:18:38 UTC  CROP  P17 P17_c01.jpg scan_box=745,2240,874,2311 size=700x385
2026-12-03 15:19:43 UTC  READINGS  places=10 letters=10 seen_sha256=1e15cd634c35d6c1d4de1c2ed2f7f501e639ceaf779d19f74fb2e801d3bb8803
2026-12-03 15:21:20 UTC  APPLY  places=10 changed=7 page_sha256=b3e8787c2a52ff35d9f501f57f0e46eafd587ddd25bd7755cb3826c697609315 answers_sha256=8372106ea7a15d2a2b79245e04b423db0653ad5572c5c5f7f7e04cda6c054d53 unknown_commands=0
2026-12-03 15:21:20 UTC  DONE  all conditions hold
```
