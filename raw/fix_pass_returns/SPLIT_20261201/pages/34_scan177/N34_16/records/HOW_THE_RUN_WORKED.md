# How the run worked: N34_16_34_177

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_16_34_177

Page: cote 34, scan 177. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:46:02 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=23
2026-12-01 17:46:38 UTC  CROP  P04 P04_c01.jpg scan_box=1340,132,1427,220 size=692x700
2026-12-01 17:46:39 UTC  CROP  P06 P06_c01.jpg scan_box=1321,180,1636,232 size=700x116
2026-12-01 17:46:40 UTC  CROP  P06 P06_c02.jpg scan_box=34,201,323,308 size=700x259 on=page.jpg
2026-12-01 17:46:41 UTC  CROP  P08 P08_c01.jpg scan_box=605,224,674,291 size=700x680
2026-12-01 17:46:43 UTC  CROP  P09 P09_c01.jpg scan_box=1096,207,1340,277 size=700x201
2026-12-01 17:46:44 UTC  CROP  P14 P14_c01.jpg scan_box=683,420,773,485 size=700x506
2026-12-01 17:46:44 UTC  CROP  P19 P19_c01.jpg scan_box=571,481,672,555 size=700x513
2026-12-01 17:46:45 UTC  CROP  P20 P20_c01.jpg scan_box=98,468,321,683 size=700x675
2026-12-01 17:46:45 UTC  CROP  P22 P22_c01.jpg scan_box=1354,624,1488,704 size=700x418
2026-12-01 17:46:46 UTC  CROP  P23 P23_c01.jpg scan_box=492,752,689,821 size=700x245
2026-12-01 17:46:47 UTC  CROP  P24 P24_c01.jpg scan_box=789,727,1019,814 size=700x265
2026-12-01 17:46:47 UTC  CROP  P25 P25_c01.jpg scan_box=721,710,1029,777 size=700x152
2026-12-01 17:46:47 UTC  CROP  P26 P26_c01.jpg scan_box=1114,724,1535,804 size=700x133
2026-12-01 17:46:47 UTC  CROP  P27 P27_c01.jpg scan_box=601,828,858,905 size=700x210
2026-12-01 17:46:48 UTC  CROP  P31 P31_c01.jpg scan_box=1345,972,1612,1077 size=700x275
2026-12-01 17:46:48 UTC  CROP  P38 P38_c01.jpg scan_box=441,1392,544,1491 size=700x673
2026-12-01 17:46:48 UTC  CROP  P40 P40_c01.jpg scan_box=1395,1436,1469,1507 size=700x672
2026-12-01 17:46:48 UTC  CROP  P41 P41_c01.jpg scan_box=910,1498,1031,1594 size=700x555
2026-12-01 17:46:49 UTC  CROP  P48 P48_c01.jpg scan_box=1065,1754,1257,1821 size=700x244
2026-12-01 17:46:49 UTC  CROP  P52 P52_c01.jpg scan_box=30,1218,380,1530 size=700x624 on=page.jpg
2026-12-01 17:47:20 UTC  CROP  P20 P20_c02.jpg scan_box=229,380,301,488 size=467x700
2026-12-01 17:47:20 UTC  CROP  P38 P38_c02.jpg scan_box=457,1484,548,1559 size=700x577
2026-12-01 17:47:20 UTC  CROP  P52 P52_c02.jpg scan_box=30,1435,319,1712 size=700x671 on=page.jpg
2026-12-01 17:48:00 UTC  READINGS  places=19 letters=37 seen_sha256=3b8b31e0ee48611420876721d1148e5b8854338bfaa272cfd60b44df0524e5bb
2026-12-01 17:50:01 UTC  APPLY  places=19 changed=11 page_sha256=5e0c51dc9b8acc6f1eebb178aa64060580415e93e1453c9cf07b458ca5290a52 answers_sha256=2fea62a6f118bf9a0aec90d45190ef820d95ef5d4354fdf46e97883a25281056 unknown_commands=0
2026-12-01 17:50:01 UTC  DONE  all conditions hold
2026-12-01 18:26:20 UTC  DONE  all conditions hold
```
