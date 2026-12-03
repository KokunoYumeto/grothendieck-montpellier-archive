# How the run worked: Q157x5_17_157-5_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_17_157-5_087

Page: cote 157-5, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:17 UTC.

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
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:47 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=21
2026-12-03 15:50:49 UTC  CROP  P01 P01_c01.jpg scan_box=225,323,482,437 size=700x311
2026-12-03 15:50:49 UTC  CROP  P02 P02_c01.jpg scan_box=235,528,360,618 size=700x504
2026-12-03 15:50:50 UTC  CROP  P03 P03_c01.jpg scan_box=474,491,777,593 size=700x236
2026-12-03 15:50:50 UTC  CROP  P04 P04_c01.jpg scan_box=611,693,733,833 size=610x700
2026-12-03 15:50:50 UTC  CROP  P05 P05_c01.jpg scan_box=943,684,1061,795 size=700x658
2026-12-03 15:50:50 UTC  CROP  P09 P09_c01.jpg scan_box=984,992,1101,1075 size=700x497
2026-12-03 15:50:51 UTC  CROP  P13 P13_c01.jpg scan_box=412,1307,719,1436 size=700x294
2026-12-03 15:50:51 UTC  CROP  P13 P13_c02.jpg scan_box=659,1307,947,1417 size=700x267
2026-12-03 15:50:51 UTC  CROP  P16 P16_c01.jpg scan_box=791,1864,954,1956 size=700x395
2026-12-03 15:50:51 UTC  CROP  P16 P16_c02.jpg scan_box=801,1963,940,2051 size=700x443
2026-12-03 15:50:51 UTC  CROP  P19 P19_c01.jpg scan_box=1352,2170,1584,2252 size=700x247
2026-12-03 15:50:52 UTC  CROP  P20 P20_c01.jpg scan_box=917,2230,1228,2335 size=700x236
2026-12-03 15:52:27 UTC  READINGS  places=10 letters=10 seen_sha256=2c8aff23ad9b86e6f060a904e7b72b01e79c05c93b31bc1d816402a40e95d1f8
2026-12-03 15:53:22 UTC  CROP  X01 X01_c01.jpg scan_box=307,2160,633,2275 size=700x247 on=G04
2026-12-03 15:54:10 UTC  APPLY  places=10 changed=8 page_sha256=35c21ae0b52b40b27c8b0b3c6c47f07bb192ad7a9a5cc1aca4f7de9fe13a3879 answers_sha256=4448ab5fee7298779481cb72d1ba44dda905639ef6fc56495097c0e60fa26a99 unknown_commands=0
2026-12-03 15:54:10 UTC  DONE  all conditions hold
2026-12-03 16:08:17 UTC  DONE  all conditions hold
```
