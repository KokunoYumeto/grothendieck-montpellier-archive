# How the run worked: Q157x5_86_157-5_433

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_86_157-5_433

Page: cote 157-5, scan 433. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:59 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=23
2026-12-03 15:36:16 UTC  CROP  P02 P02_c01.jpg scan_box=1095,318,1207,410 size=700x575
2026-12-03 15:36:17 UTC  CROP  P03 P03_c01.jpg scan_box=1242,388,1320,488 size=546x700
2026-12-03 15:36:17 UTC  CROP  P04 P04_c01.jpg scan_box=1026,499,1167,602 size=700x511
2026-12-03 15:36:17 UTC  CROP  P06 P06_c01.jpg scan_box=647,869,734,970 size=603x700
2026-12-03 15:36:17 UTC  CROP  P07 P07_c01.jpg scan_box=1001,834,1100,941 size=648x700
2026-12-03 15:36:18 UTC  CROP  P08 P08_c01.jpg scan_box=606,963,677,1025 size=700x611
2026-12-03 15:36:18 UTC  CROP  P09 P09_c01.jpg scan_box=1249,933,1518,1023 size=700x234
2026-12-03 15:36:18 UTC  CROP  P10 P10_c01.jpg scan_box=779,1063,973,1138 size=700x271
2026-12-03 15:36:19 UTC  CROP  P11 P11_c01.jpg scan_box=479,1259,924,1402 size=700x225
2026-12-03 15:36:19 UTC  CROP  P13 P13_c01.jpg scan_box=930,1340,1035,1446 size=693x700
2026-12-03 15:36:19 UTC  CROP  P17 P17_c01.jpg scan_box=1241,1490,1493,1601 size=700x308
2026-12-03 15:36:19 UTC  CROP  P21 P21_c01.jpg scan_box=854,2006,980,2107 size=700x561
2026-12-03 15:36:20 UTC  CROP  P22 P22_c01.jpg scan_box=1118,1988,1385,2084 size=700x252
2026-12-03 15:37:45 UTC  CROP  P04 P04_c02.jpg scan_box=230,567,354,656 size=700x502
2026-12-03 15:37:46 UTC  CROP  P11 P11_c02.jpg scan_box=513,1273,621,1377 size=700x674
2026-12-03 15:37:46 UTC  CROP  X01 X01_c01.jpg scan_box=594,1454,756,1571 size=700x506 on=G03
2026-12-03 15:38:25 UTC  READINGS  places=13 letters=13 seen_sha256=c4a5a977e010d9fa3f49cb34de530c604b439abd58051d4127a9677d95b3428c
2026-12-03 15:42:35 UTC  APPLY  places=13 changed=9 page_sha256=8e2f4a98dc974277a4f8948ffbdd4fde93a8d07357fd566a91152247175fe5fa answers_sha256=fe89ac2bf548371847b0248c73d660ff17060ee39ca23d5bfc045225bdb5cbb6 unknown_commands=0
2026-12-03 15:42:35 UTC  DONE  all conditions hold
2026-12-03 15:55:55 UTC  DONE  all conditions hold
```
