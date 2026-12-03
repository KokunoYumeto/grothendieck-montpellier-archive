# How the run worked: Q157x1_12_157-1_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_12_157-1_057

Page: cote 157-1, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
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
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:37 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=20
2026-12-03 15:21:25 UTC  CROP  P01 P01_c01.jpg scan_box=750,51,1118,177 size=700x240
2026-12-03 15:21:25 UTC  CROP  P03 P03_c01.jpg scan_box=220,620,297,704 size=642x700
2026-12-03 15:21:25 UTC  CROP  P04 P04_c01.jpg scan_box=907,579,1180,707 size=700x328
2026-12-03 15:21:25 UTC  CROP  P05 P05_c01.jpg scan_box=525,700,688,780 size=700x344
2026-12-03 15:21:26 UTC  CROP  P08 P08_c01.jpg scan_box=1162,814,1655,959 size=700x206
2026-12-03 15:21:26 UTC  CROP  P08 P08_c02.jpg scan_box=1505,858,1644,947 size=700x448
2026-12-03 15:21:26 UTC  CROP  P09 P09_c01.jpg scan_box=411,929,955,1061 size=700x170
2026-12-03 15:21:26 UTC  CROP  P12 P12_c01.jpg scan_box=194,1332,345,1434 size=700x473
2026-12-03 15:21:27 UTC  CROP  P13 P13_c01.jpg scan_box=670,1516,796,1584 size=700x378
2026-12-03 15:21:27 UTC  CROP  P15 P15_c01.jpg scan_box=319,1761,616,1854 size=700x219
2026-12-03 15:21:27 UTC  CROP  P17 P17_c01.jpg scan_box=576,1869,696,1935 size=700x385
2026-12-03 15:21:27 UTC  CROP  P20 P20_c01.jpg scan_box=1522,2106,1613,2158 size=700x400
2026-12-03 15:21:28 UTC  CROP  P21 P21_c01.jpg scan_box=0,830,436,1549 size=424x700 on=page.jpg
2026-12-03 15:22:26 UTC  READINGS  places=11 letters=11 seen_sha256=19aab480cca46683f1984934d839be5ed0eaeec18dac9ff66d1322fa6900fe9e
2026-12-03 15:24:49 UTC  APPLY  places=11 changed=5 page_sha256=15565347e0d919294c55e5e2c927e988e61001ec69e0694dc036f9c750442c31 answers_sha256=f20a51914a7dc28a75f8f583a11dec11e4c8afc0656e7877396641f401c1182a unknown_commands=0
2026-12-03 15:24:49 UTC  DONE  all conditions hold
```
