# How the run worked: Q157x2_27_157-2_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_27_157-2_137

Page: cote 157-2, scan 137. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:16 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=30
2026-12-03 15:37:36 UTC  CROP  P04 P04_c01.jpg scan_box=570,402,955,491 size=700x162
2026-12-03 15:37:36 UTC  CROP  P04 P04_c02.jpg scan_box=1113,394,1449,478 size=700x175
2026-12-03 15:37:36 UTC  CROP  P04 P04_c03.jpg scan_box=714,459,1091,549 size=700x167
2026-12-03 15:37:37 UTC  CROP  P04 P04_c04.jpg scan_box=1312,469,1553,606 size=700x398
2026-12-03 15:37:38 UTC  CROP  P05 P05_c01.jpg scan_box=1307,607,1661,670 size=700x125
2026-12-03 15:37:38 UTC  CROP  P06 P06_c01.jpg scan_box=252,704,465,758 size=700x177
2026-12-03 15:37:38 UTC  CROP  P08 P08_c01.jpg scan_box=254,888,621,951 size=700x120
2026-12-03 15:37:39 UTC  CROP  P09 P09_c01.jpg scan_box=263,1022,437,1089 size=700x270
2026-12-03 15:37:39 UTC  CROP  P10 P10_c01.jpg scan_box=696,989,787,1053 size=700x492
2026-12-03 15:37:40 UTC  CROP  P10 P10_c02.jpg scan_box=903,972,994,1059 size=700x669
2026-12-03 15:37:40 UTC  CROP  P13 P13_c01.jpg scan_box=693,1299,789,1359 size=700x438
2026-12-03 15:37:40 UTC  CROP  P14 P14_c01.jpg scan_box=1044,1281,1362,1357 size=700x167
2026-12-03 15:37:41 UTC  CROP  P17 P17_c01.jpg scan_box=648,1595,830,1667 size=700x277
2026-12-03 15:37:41 UTC  CROP  P19 P19_c01.jpg scan_box=1108,1664,1371,1732 size=700x181
2026-12-03 15:37:42 UTC  CROP  P20 P20_c01.jpg scan_box=1035,1735,1168,1822 size=700x458
2026-12-03 15:37:42 UTC  CROP  P24 P24_c01.jpg scan_box=147,1892,323,1954 size=700x247
2026-12-03 15:37:42 UTC  CROP  P25 P25_c01.jpg scan_box=254,1990,441,2053 size=700x236
2026-12-03 15:37:43 UTC  CROP  P27 P27_c01.jpg scan_box=654,2077,775,2179 size=700x590
2026-12-03 15:37:43 UTC  CROP  P31 P31_c01.jpg scan_box=10,32,541,606 size=648x700 on=G01
2026-12-03 15:39:31 UTC  CROP  P31 P31_c02.jpg scan_box=59,60,430,236 size=700x332 on=G01
2026-12-03 15:40:39 UTC  READINGS  places=15 letters=15 seen_sha256=45f3fb18aee1632d8851c82d42c3e2b8df14b1c4de27693a3ec60e86f8955b3a
2026-12-03 15:43:14 UTC  CROP  X01 X01_c01.jpg scan_box=1536,1736,1665,1836 size=700x543 on=G05
2026-12-03 15:47:13 UTC  APPLY  places=15 changed=13 page_sha256=33ae73fb07cfe1cb10792b9c125e535d610e7b8857aa3a75a57f1310a2916804 answers_sha256=d30dc3c71f4bd41b27b0f6698deb225ec7e72949f08b218d665397bb383dd8a2 unknown_commands=0
2026-12-03 15:47:13 UTC  DONE  all conditions hold
2026-12-03 15:59:44 UTC  DONE  all conditions hold
```
