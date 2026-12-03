# How the run worked: Q157x2_26_157-2_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_26_157-2_131

Page: cote 157-2, scan 131. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X01 (none (G02 x0.96)).

## The log

```
2026-12-03 15:57:31 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=26
2026-12-03 15:58:36 UTC  CROP  P01 P01_c01.jpg scan_box=541,250,1056,590 size=700x462 on=page.jpg
2026-12-03 15:58:37 UTC  CROP  P01 P01_c02.jpg scan_box=413,454,939,775 size=700x427
2026-12-03 15:58:37 UTC  CROP  P01 P01_c03.jpg scan_box=978,510,1383,909 size=700x690
2026-12-03 15:58:38 UTC  CROP  P02 P02_c01.jpg scan_box=339,845,475,928 size=700x427
2026-12-03 15:58:39 UTC  CROP  P05 P05_c01.jpg scan_box=799,929,1411,1019 size=700x103
2026-12-03 15:58:39 UTC  CROP  P06 P06_c01.jpg scan_box=1267,1063,1435,1136 size=700x304
2026-12-03 15:58:40 UTC  CROP  P07 P07_c01.jpg scan_box=1464,1071,1543,1140 size=700x611
2026-12-03 15:58:40 UTC  CROP  P11 P11_c01.jpg scan_box=469,1499,556,1570 size=700x571
2026-12-03 15:58:41 UTC  CROP  P14 P14_c01.jpg scan_box=274,1564,557,1652 size=700x218
2026-12-03 15:58:42 UTC  CROP  P25 P25_c01.jpg scan_box=743,2132,939,2213 size=700x289
2026-12-03 16:00:38 UTC  READINGS  places=8 letters=8 seen_sha256=338c126c50e50958be93e2167077c4efeb100a5ed13efcf2be9e8c74ffb88d4e
2026-12-03 16:03:19 UTC  APPLY  places=8 changed=8 page_sha256=e13719821db45894801f34890c052e3a6e6e6e31c83048fa8961e27748efa787 answers_sha256=585f5eeb0b6071a2227499d39ee853b001c9d3fce31052272895ad060e7a4bf8 unknown_commands=0
2026-12-03 16:03:19 UTC  DONE  all conditions hold
```
