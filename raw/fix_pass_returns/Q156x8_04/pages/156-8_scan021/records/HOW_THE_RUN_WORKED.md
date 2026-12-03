# How the run worked: Q156x8_04_156-8_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_04_156-8_021

Page: cote 156-8, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 10:35:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |
| kept, without a close-up | 3 |

Changed without a close-up: P10 (none (G05 x0.89)).

## The log

```
2026-12-03 10:32:01 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=12
2026-12-03 10:33:04 UTC  CROP  P01 P01_c01.jpg scan_box=592,56,680,132 size=700x605
2026-12-03 10:33:04 UTC  CROP  P01 P01_c02.jpg scan_box=1350,55,1466,130 size=700x453
2026-12-03 10:33:05 UTC  CROP  P02 P02_c01.jpg scan_box=559,161,638,238 size=700x682
2026-12-03 10:33:05 UTC  CROP  P02 P02_c02.jpg scan_box=1296,149,1407,228 size=700x498
2026-12-03 10:33:05 UTC  CROP  P05 P05_c01.jpg scan_box=637,472,804,574 size=700x428
2026-12-03 10:33:05 UTC  CROP  P06 P06_c01.jpg scan_box=675,563,866,656 size=700x341
2026-12-03 10:33:05 UTC  CROP  P06 P06_c02.jpg scan_box=1037,554,1308,637 size=700x214
2026-12-03 10:33:05 UTC  CROP  P06 P06_c03.jpg scan_box=1321,547,1557,635 size=700x261
2026-12-03 10:33:05 UTC  CROP  P06 P06_c04.jpg scan_box=1187,628,1393,700 size=700x245
2026-12-03 10:33:06 UTC  CROP  P07 P07_c01.jpg scan_box=298,856,368,955 size=495x700
2026-12-03 10:33:06 UTC  CROP  P08 P08_c01.jpg scan_box=681,1024,877,1108 size=700x300
2026-12-03 10:33:06 UTC  CROP  P08 P08_c02.jpg scan_box=1192,1043,1518,1180 size=700x294
2026-12-03 10:33:06 UTC  CROP  P08 P08_c03.jpg scan_box=362,1152,600,1236 size=700x247
2026-12-03 10:33:06 UTC  CROP  P09 P09_c01.jpg scan_box=1146,1504,1525,1649 size=700x268
2026-12-03 10:33:06 UTC  CROP  P13 P13_c01.jpg scan_box=9,37,350,491 size=526x700 on=G01
2026-12-03 10:33:07 UTC  CROP  P14 P14_c01.jpg scan_box=50,564,244,731 size=700x603 on=G02
2026-12-03 10:33:07 UTC  CROP  P15 P15_c01.jpg scan_box=1266,405,1667,558 size=700x267 on=G02
2026-12-03 10:34:01 UTC  READINGS  places=14 letters=28 seen_sha256=2bc96efa27e6aa0b4068d2a185e2bf54d98d05ee26cf6b40d408a569405e9e18
2026-12-03 10:34:56 UTC  CROP  P02 P02_c03.jpg scan_box=970,142,1053,231 size=653x700
2026-12-03 10:34:56 UTC  CROP  P14 P14_c02.jpg scan_box=1269,406,1665,550 size=700x255 on=G02
2026-12-03 10:34:56 UTC  CROP  P15 P15_c02.jpg scan_box=46,565,244,732 size=700x590 on=G02
2026-12-03 10:35:54 UTC  APPLY  places=14 changed=10 page_sha256=7f055657588929d7d00ccdb54b2f8ee4bd1c4cf939e4468d470dc86c007ae0b7 answers_sha256=b7750c92e8f12942ed85ac341ed378f9778013254b5c825f9545d391ebe62d5e unknown_commands=0
2026-12-03 10:35:54 UTC  DONE  all conditions hold
```
