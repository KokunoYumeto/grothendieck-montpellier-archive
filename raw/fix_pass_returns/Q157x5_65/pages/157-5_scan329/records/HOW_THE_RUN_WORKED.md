# How the run worked: Q157x5_65_157-5_329

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_65_157-5_329

Page: cote 157-5, scan 329. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:53 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-03 15:42:13 UTC  CROP  P02 P02_c01.jpg scan_box=883,93,990,152 size=700x386
2026-12-03 15:42:14 UTC  CROP  P04 P04_c01.jpg scan_box=349,326,530,416 size=700x348
2026-12-03 15:42:14 UTC  CROP  P05 P05_c01.jpg scan_box=560,331,675,385 size=700x329
2026-12-03 15:42:14 UTC  CROP  P08 P08_c01.jpg scan_box=247,1227,361,1295 size=700x418
2026-12-03 15:42:15 UTC  CROP  P09 P09_c01.jpg scan_box=658,1120,1351,1286 size=700x168
2026-12-03 15:42:15 UTC  CROP  P10 P10_c01.jpg scan_box=823,1311,954,1377 size=700x353
2026-12-03 15:42:16 UTC  CROP  P11 P11_c01.jpg scan_box=352,1405,692,1505 size=700x206
2026-12-03 15:42:16 UTC  CROP  P12 P12_c01.jpg scan_box=663,1532,755,1602 size=700x533
2026-12-03 15:42:16 UTC  CROP  P13 P13_c01.jpg scan_box=445,1905,760,2053 size=700x329
2026-12-03 15:42:16 UTC  CROP  P13 P13_c02.jpg scan_box=973,1847,1395,2041 size=700x322
2026-12-03 15:42:17 UTC  CROP  P14 P14_c01.jpg scan_box=1216,2011,1317,2094 size=700x575
2026-12-03 15:42:17 UTC  CROP  P16 P16_c01.jpg scan_box=861,2233,959,2311 size=700x557
2026-12-03 15:43:34 UTC  READINGS  places=11 letters=11 seen_sha256=368f8ebe553537f9c8732c4ba81ce0817516d5f53e9c244b234b50f377c66670
2026-12-03 15:44:22 UTC  CROP  P13 P13_c03.jpg scan_box=186,1918,393,2002 size=700x284
2026-12-03 15:44:22 UTC  CROP  X01 X01_c01.jpg scan_box=846,304,932,369 size=700x529 on=G01
2026-12-03 15:44:23 UTC  CROP  P08 P08_c02.jpg scan_box=668,672,754,725 size=700x431 on=G02
2026-12-03 15:46:22 UTC  APPLY  places=11 changed=9 page_sha256=509bf69f896d9b30c651907e4a45031cabd71dcb6d5f44577182bbbd6531865b answers_sha256=56f419647a3aba201c5ceae07d3b78620e86687dd4ca4cfcaa55bd0333780d07 unknown_commands=0
2026-12-03 15:46:23 UTC  DONE  all conditions hold
2026-12-03 15:46:58 UTC  DONE  all conditions hold
```
