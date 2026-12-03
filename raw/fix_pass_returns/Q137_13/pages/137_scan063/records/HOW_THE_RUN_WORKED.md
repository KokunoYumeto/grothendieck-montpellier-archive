# How the run worked: Q137_13_137_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_13_137_063

Page: cote 137, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 09:35:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 2 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: X02 (none (G03 x1.00)), P24 (none (G03 x1.00)).

## The log

```
2026-12-03 09:13:19 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=32
2026-12-03 09:14:25 UTC  CROP  P01 P01_c01.jpg scan_box=341,73,1012,154 size=700x85
2026-12-03 09:14:25 UTC  CROP  P02 P02_c01.jpg scan_box=559,147,733,231 size=700x338
2026-12-03 09:14:25 UTC  CROP  P03 P03_c01.jpg scan_box=499,220,580,281 size=700x527
2026-12-03 09:14:26 UTC  CROP  P05 P05_c01.jpg scan_box=597,326,1092,391 size=700x92
2026-12-03 09:14:26 UTC  CROP  P07 P07_c01.jpg scan_box=656,452,771,509 size=700x347
2026-12-03 09:14:26 UTC  CROP  P08 P08_c01.jpg scan_box=957,392,1163,478 size=700x292
2026-12-03 09:14:27 UTC  CROP  P09 P09_c01.jpg scan_box=1143,433,1229,503 size=700x570
2026-12-03 09:14:27 UTC  CROP  P13 P13_c01.jpg scan_box=601,645,980,727 size=700x151
2026-12-03 09:14:28 UTC  CROP  P14 P14_c01.jpg scan_box=1248,629,1345,701 size=700x520
2026-12-03 09:14:28 UTC  CROP  P17 P17_c01.jpg scan_box=241,826,365,910 size=700x474
2026-12-03 09:14:28 UTC  CROP  P18 P18_c01.jpg scan_box=615,839,757,908 size=700x340
2026-12-03 09:14:29 UTC  CROP  P19 P19_c01.jpg scan_box=715,879,817,949 size=700x480
2026-12-03 09:14:29 UTC  CROP  P22 P22_c01.jpg scan_box=1089,969,1161,1028 size=700x574
2026-12-03 09:14:29 UTC  CROP  P23 P23_c01.jpg scan_box=1171,963,1270,1025 size=700x438
2026-12-03 09:14:30 UTC  CROP  P25 P25_c01.jpg scan_box=641,1020,770,1082 size=700x336
2026-12-03 09:14:30 UTC  CROP  P25 P25_c02.jpg scan_box=975,1011,1272,1079 size=700x160
2026-12-03 09:14:31 UTC  CROP  P26 P26_c01.jpg scan_box=881,1256,1324,1333 size=700x122
2026-12-03 09:14:31 UTC  CROP  P27 P27_c01.jpg scan_box=222,1517,422,1606 size=700x312
2026-12-03 09:14:31 UTC  CROP  P29 P29_c01.jpg scan_box=219,1629,1337,1720 size=700x57
2026-12-03 09:14:32 UTC  CROP  P30 P30_c01.jpg scan_box=649,2063,749,2125 size=700x434
2026-12-03 09:14:32 UTC  CROP  P31 P31_c01.jpg scan_box=238,2130,347,2197 size=700x430
2026-12-03 09:14:32 UTC  CROP  P32 P32_c01.jpg scan_box=1089,2111,1179,2170 size=700x459
2026-12-03 09:15:56 UTC  CROP  P05 P05_c02.jpg scan_box=790,324,1001,379 size=700x182
2026-12-03 09:15:56 UTC  CROP  X01 X01_c01.jpg scan_box=526,502,614,579 size=700x612 on=G02
2026-12-03 09:15:57 UTC  CROP  P23 P23_c02.jpg scan_box=242,1038,357,1130 size=700x560
2026-12-03 09:16:40 UTC  READINGS  places=23 letters=43 seen_sha256=5ce769422275baede25bd33370af649031896d8f02f6c11c281737461c62626a
2026-12-03 09:19:39 UTC  CROP  X03 X03_c01.jpg scan_box=797,900,1337,992 size=700x119 on=G03
2026-12-03 09:19:39 UTC  CROP  X04 X04_c01.jpg scan_box=405,1910,620,2010 size=700x326 on=page.jpg
2026-12-03 09:21:44 UTC  APPLY  places=23 changed=19 page_sha256=8dbc6623457190c4f0b31cefc9270c8f63a909d239ee0000a9b175628e5a1146 answers_sha256=30971122547ac0fea6490fe08cddb2b9ee7d1b1ec1cdb3961ad15ef45b644bfb unknown_commands=0
2026-12-03 09:21:44 UTC  DONE  all conditions hold
2026-12-03 09:33:53 UTC  APPLY  places=23 changed=19 page_sha256=dc67f5be13d290f1a0ad9bfb35974a250066552bf8e74fd46f6b1546e79c9791 answers_sha256=f51a0be995906f974ee1ca50deb40a6f5cbb4769361505564e1bbae55ac708a5 unknown_commands=0
2026-12-03 09:33:53 UTC  DONE  all conditions hold
2026-12-03 09:35:22 UTC  DONE  all conditions hold
```
