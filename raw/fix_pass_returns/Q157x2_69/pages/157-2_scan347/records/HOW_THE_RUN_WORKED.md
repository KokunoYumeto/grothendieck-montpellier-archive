# How the run worked: Q157x2_69_157-2_347

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_69_157-2_347

Page: cote 157-2, scan 347. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:27 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=30
2026-12-03 15:53:00 UTC  CROP  P03 P03_c01.jpg scan_box=1449,269,1550,357 size=700x610
2026-12-03 15:53:00 UTC  CROP  P04 P04_c01.jpg scan_box=1527,278,1668,369 size=700x452
2026-12-03 15:53:00 UTC  CROP  P08 P08_c01.jpg scan_box=1292,500,1490,588 size=700x311
2026-12-03 15:53:01 UTC  CROP  P13 P13_c01.jpg scan_box=521,1057,720,1150 size=700x327
2026-12-03 15:53:01 UTC  CROP  P14 P14_c01.jpg scan_box=220,1156,441,1248 size=700x291
2026-12-03 15:53:01 UTC  CROP  P19 P19_c01.jpg scan_box=1029,1484,1214,1609 size=700x473
2026-12-03 15:53:01 UTC  CROP  P20 P20_c01.jpg scan_box=237,1614,325,1701 size=700x692
2026-12-03 15:53:02 UTC  CROP  P22 P22_c01.jpg scan_box=1107,1588,1405,1674 size=700x202
2026-12-03 15:53:02 UTC  CROP  P24 P24_c01.jpg scan_box=1413,1768,1610,1835 size=700x238
2026-12-03 15:53:02 UTC  CROP  P27 P27_c01.jpg scan_box=259,1878,518,1996 size=700x319
2026-12-03 15:54:37 UTC  READINGS  places=10 letters=10 seen_sha256=033e8c1202b57346efb971c6370306afc78170dbd21295dacc73eaaa47755084
2026-12-03 15:56:43 UTC  CROP  X01 X01_c01.jpg scan_box=459,2049,553,2119 size=700x521 on=G05
2026-12-03 15:58:49 UTC  APPLY  places=10 changed=10 page_sha256=c11fde8876f8070e8b39cb6aacfa1f3537fbc3e92aec5047da6bf4a86ea7bcd4 answers_sha256=389d7c4e81d4eda68d3bdefb4a0a0a8374e63ad19f7edcc71527322becdbac65 unknown_commands=0
2026-12-03 15:58:49 UTC  DONE  all conditions hold
2026-12-03 15:59:44 UTC  DONE  all conditions hold
```
