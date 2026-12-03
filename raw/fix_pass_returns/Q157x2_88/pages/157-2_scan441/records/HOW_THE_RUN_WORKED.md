# How the run worked: Q157x2_88_157-2_441

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_88_157-2_441

Page: cote 157-2, scan 441. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:56 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=23
2026-12-03 15:39:09 UTC  CROP  P02 P02_c01.jpg scan_box=1399,87,1586,178 size=700x341
2026-12-03 15:39:10 UTC  CROP  P03 P03_c01.jpg scan_box=931,183,1068,245 size=700x317
2026-12-03 15:39:10 UTC  CROP  P05 P05_c01.jpg scan_box=590,425,719,509 size=700x456
2026-12-03 15:39:10 UTC  CROP  P06 P06_c01.jpg scan_box=1026,518,1650,703 size=700x208
2026-12-03 15:39:10 UTC  CROP  P07 P07_c01.jpg scan_box=717,1207,844,1295 size=700x485
2026-12-03 15:39:11 UTC  CROP  P16 P16_c01.jpg scan_box=762,1485,1023,1612 size=700x341
2026-12-03 15:39:11 UTC  CROP  P17 P17_c01.jpg scan_box=1217,1436,1395,1546 size=700x433
2026-12-03 15:39:11 UTC  CROP  P19 P19_c01.jpg scan_box=256,1750,543,1869 size=700x290
2026-12-03 15:39:11 UTC  CROP  P20 P20_c01.jpg scan_box=1449,1676,1654,1767 size=700x311
2026-12-03 15:39:12 UTC  CROP  P22 P22_c01.jpg scan_box=451,2187,996,2270 size=700x107
2026-12-03 15:39:12 UTC  CROP  P04 P04_c01.jpg scan_box=765,260,864,320 size=700x424
2026-12-03 15:39:49 UTC  CROP  P16 P16_c02.jpg scan_box=598,1515,844,1626 size=700x316
2026-12-03 15:39:49 UTC  CROP  P20 P20_c02.jpg scan_box=286,1820,513,1943 size=700x379
2026-12-03 15:40:37 UTC  READINGS  places=10 letters=10 seen_sha256=6d7ab03bdc5de57e4c419e21d290bd9e5ebfce3ed87611da595f938bed60d7b8
2026-12-03 15:42:23 UTC  CROP  X01 X01_c01.jpg scan_box=241,1574,579,1713 size=700x288 on=G02
2026-12-03 15:43:08 UTC  APPLY  places=10 changed=9 page_sha256=d452b3007c76f7f09d65f39a9ab1c392599a8e7137fa273795fb25b49978ffef answers_sha256=4fbfda727174bed171dc2678245ee7d78f0ab820033e8f833246b115f3e28f2a unknown_commands=0
2026-12-03 15:43:08 UTC  DONE  all conditions hold
2026-12-03 15:53:02 UTC  DONE  all conditions hold
```
