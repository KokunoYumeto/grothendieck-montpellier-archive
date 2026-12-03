# How the run worked: Q64_19_64_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_19_64_050

Page: cote 64, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:59 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=18
2026-12-03 15:33:52 UTC  CROP  P01 P01_c01.jpg scan_box=316,101,622,191 size=700x206
2026-12-03 15:33:53 UTC  CROP  P02 P02_c01.jpg scan_box=811,219,1285,287 size=700x100
2026-12-03 15:33:53 UTC  CROP  P03 P03_c01.jpg scan_box=887,559,1060,616 size=700x231
2026-12-03 15:33:53 UTC  CROP  P06 P06_c01.jpg scan_box=292,629,814,741 size=700x150
2026-12-03 15:33:53 UTC  CROP  P07 P07_c01.jpg scan_box=1332,944,1652,1065 size=700x265
2026-12-03 15:33:53 UTC  CROP  P07 P07_c02.jpg scan_box=623,1012,1148,1154 size=700x189
2026-12-03 15:33:54 UTC  CROP  P08 P08_c01.jpg scan_box=484,1167,560,1234 size=700x617
2026-12-03 15:33:54 UTC  CROP  P09 P09_c01.jpg scan_box=509,1245,604,1318 size=700x538
2026-12-03 15:33:54 UTC  CROP  P10 P10_c01.jpg scan_box=584,1418,673,1485 size=700x527
2026-12-03 15:33:54 UTC  CROP  P13 P13_c01.jpg scan_box=252,1730,513,1806 size=700x204
2026-12-03 15:33:55 UTC  CROP  P14 P14_c01.jpg scan_box=991,1741,1456,1847 size=700x160
2026-12-03 15:33:55 UTC  CROP  P16 P16_c01.jpg scan_box=833,2181,1041,2255 size=700x249
2026-12-03 15:33:55 UTC  CROP  P17 P17_c01.jpg scan_box=280,2259,460,2329 size=700x272
2026-12-03 15:33:55 UTC  CROP  P19 P19_c01.jpg scan_box=31,734,417,979 size=700x444
2026-12-03 15:33:56 UTC  CROP  P20 P20_c01.jpg scan_box=26,789,496,1230 size=700x657
2026-12-03 15:33:56 UTC  CROP  P21 P21_c01.jpg scan_box=28,1791,348,2015 size=700x490 on=G04
2026-12-03 15:36:04 UTC  READINGS  places=15 letters=30 seen_sha256=3de86f9e6e139821d90273c1384fe7cad4c212ca3820283f57053372ebb36cb4
2026-12-03 15:39:57 UTC  CROP  P10 P10_c02.jpg scan_box=556,1328,652,1415 size=700x634
2026-12-03 15:39:57 UTC  CROP  X01 X01_c01.jpg scan_box=835,1393,1001,1498 size=700x443 on=G04
2026-12-03 15:44:57 UTC  APPLY  places=15 changed=10 page_sha256=ed3148d42c7362fe7cf9cad04a61249698a8a5c433f891ea79c0500d42050431 answers_sha256=51ac7847d541fa53f2982c1eb96f6d6e2a68c8367c6df8dab326bd7764868ebf unknown_commands=0
2026-12-03 15:44:57 UTC  DONE  all conditions hold
2026-12-03 15:45:24 UTC  DONE  all conditions hold
```
