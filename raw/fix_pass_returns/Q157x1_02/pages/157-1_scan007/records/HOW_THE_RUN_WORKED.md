# How the run worked: Q157x1_02_157-1_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_02_157-1_007

Page: cote 157-1, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 18:18:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:09:39 UTC  PLACES  places=12 pictures=8 his=0 placed_by_map=13
2026-12-03 18:10:56 UTC  CROP  P01 P01_c01.jpg scan_box=1141,126,1323,217 size=700x350
2026-12-03 18:10:56 UTC  CROP  P02 P02_c01.jpg scan_box=259,395,491,469 size=700x223
2026-12-03 18:10:56 UTC  CROP  P03 P03_c01.jpg scan_box=265,462,407,528 size=700x325
2026-12-03 18:10:56 UTC  CROP  P04 P04_c01.jpg scan_box=546,584,795,665 size=700x228
2026-12-03 18:10:56 UTC  CROP  P05 P05_c01.jpg scan_box=608,703,746,815 size=700x568
2026-12-03 18:10:57 UTC  CROP  P06 P06_c01.jpg scan_box=1382,861,1513,941 size=700x427
2026-12-03 18:10:57 UTC  CROP  P07 P07_c01.jpg scan_box=678,970,925,1055 size=700x241
2026-12-03 18:10:57 UTC  CROP  P08 P08_c01.jpg scan_box=468,1072,679,1165 size=700x309
2026-12-03 18:10:57 UTC  CROP  P09 P09_c01.jpg scan_box=938,1305,1234,1416 size=700x262
2026-12-03 18:10:57 UTC  CROP  P10 P10_c01.jpg scan_box=789,1496,1002,1567 size=700x233
2026-12-03 18:10:57 UTC  CROP  P13 P13_c01.jpg scan_box=639,2126,998,2238 size=700x218
2026-12-03 18:10:58 UTC  CROP  P13 P13_c02.jpg scan_box=1195,2098,1564,2204 size=700x201
2026-12-03 18:10:58 UTC  CROP  P14 P14_c01.jpg scan_box=11,734,360,1162 size=571x700 on=page.jpg
2026-12-03 18:10:58 UTC  CROP  P14 P14_c02.jpg scan_box=11,490,424,834 size=700x583 on=page.jpg
2026-12-03 18:10:58 UTC  CROP  P14 P14_c03.jpg scan_box=139,315,464,611 size=700x638 on=page.jpg
2026-12-03 18:11:54 UTC  CROP  P01 P01_c02.jpg scan_box=977,123,1202,216 size=700x289
2026-12-03 18:12:48 UTC  READINGS  places=12 letters=12 seen_sha256=aace9c140dca6fc1e1f6e1b4a59b2065c4a176848d0e60e2d8b0b461b312e47c
2026-12-03 18:15:09 UTC  APPLY  places=12 changed=12 page_sha256=5c563c80f2a59f927947c2ef685ef824c84a9c2374ad46f4d15cf4de0b26d356 answers_sha256=0341cf379c74fe0cce1fb19b1b3115792fc88d8a369fe408ebd715dd9a0f74e8 unknown_commands=0
2026-12-03 18:15:09 UTC  DONE  all conditions hold
2026-12-03 18:18:00 UTC  APPLY  places=12 changed=12 page_sha256=ad078384eb66e36e1858dfe4398f77bc52320e6df9612e2a70fa6e1556b9386e answers_sha256=1565a3e487515aac1e6d7cab53236b467f52a7a122fdda197b6dbddd0f415244 unknown_commands=0
2026-12-03 18:18:00 UTC  DONE  all conditions hold
```
