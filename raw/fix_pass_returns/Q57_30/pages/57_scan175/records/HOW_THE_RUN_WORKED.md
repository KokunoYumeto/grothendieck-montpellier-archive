# How the run worked: Q57_30_57_175

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_30_57_175

Page: cote 57, scan 175. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 1 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:12 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=32
2026-12-03 15:23:48 UTC  CROP  P02 P02_c01.jpg scan_box=1088,142,1270,218 size=700x292
2026-12-03 15:23:48 UTC  CROP  P06 P06_c01.jpg scan_box=250,332,867,424 size=700x104
2026-12-03 15:23:49 UTC  CROP  P10 P10_c01.jpg scan_box=941,492,1393,591 size=700x153
2026-12-03 15:23:49 UTC  CROP  P10 P10_c02.jpg scan_box=1128,463,1208,558 size=589x700
2026-12-03 15:23:49 UTC  CROP  P15 P15_c01.jpg scan_box=313,828,398,924 size=620x700 on=G02
2026-12-03 15:23:49 UTC  CROP  P18 P18_c01.jpg scan_box=319,958,432,1022 size=700x396
2026-12-03 15:23:50 UTC  CROP  P20 P20_c01.jpg scan_box=1416,917,1516,1002 size=700x595
2026-12-03 15:23:50 UTC  CROP  P22 P22_c01.jpg scan_box=310,1110,697,1195 size=700x154
2026-12-03 15:23:50 UTC  CROP  P24 P24_c01.jpg scan_box=335,1315,692,1463 size=700x290
2026-12-03 15:23:50 UTC  CROP  P27 P27_c01.jpg scan_box=667,1760,787,1834 size=700x432
2026-12-03 15:23:51 UTC  CROP  P28 P28_c01.jpg scan_box=908,1718,1122,1831 size=700x370
2026-12-03 15:23:51 UTC  CROP  P29 P29_c01.jpg scan_box=411,1860,502,1945 size=700x654
2026-12-03 15:23:51 UTC  CROP  P30 P30_c01.jpg scan_box=658,1846,926,1927 size=700x212
2026-12-03 15:23:51 UTC  CROP  P30 P30_c02.jpg scan_box=1120,1849,1492,1935 size=700x162
2026-12-03 15:23:52 UTC  CROP  P31 P31_c01.jpg scan_box=1149,1969,1484,2051 size=700x171
2026-12-03 15:23:52 UTC  CROP  P32 P32_c01.jpg scan_box=1491,1963,1644,2048 size=700x389
2026-12-03 15:23:52 UTC  CROP  P33 P33_c01.jpg scan_box=3,658,346,1004 size=694x700 on=page.jpg
2026-12-03 15:23:53 UTC  CROP  P33 P33_c02.jpg scan_box=3,912,327,1225 size=700x676 on=page.jpg
2026-12-03 15:23:53 UTC  CROP  X01 X01_c01.jpg scan_box=494,223,719,315 size=700x286 on=G01
2026-12-03 15:26:06 UTC  READINGS  places=19 letters=38 seen_sha256=85e514159d28521dad52aa69084843a5b940b9f6b9ed8fdbe6bb812621c4e350
2026-12-03 15:27:49 UTC  CROP  P10 P10_c03.jpg scan_box=955,504,1114,579 size=700x330
2026-12-03 15:27:49 UTC  CROP  X02 X02_c01.jpg scan_box=843,414,1156,486 size=700x161 on=G01
2026-12-03 15:27:49 UTC  CROP  P15 P15_c02.jpg scan_box=1359,726,1593,810 size=700x251 on=G02
2026-12-03 15:27:49 UTC  CROP  X03 X03_c01.jpg scan_box=1118,593,1572,720 size=700x196 on=G01
2026-12-03 15:30:06 UTC  CROP  P07 P07_c01.jpg scan_box=578,417,689,496 size=700x498 on=G01
2026-12-03 15:30:06 UTC  CROP-REFUSED  X01 used=24 cap=23
2026-12-03 15:32:54 UTC  APPLY  places=19 changed=11 page_sha256=ce373e6f4d441f114049055e8f245a6bc9d5d22c2d29b4d2421b0226581688b4 answers_sha256=68d4a0269a5d8c443439271a88894248481faa29fb35b0de5863901e4f6934fc unknown_commands=0
2026-12-03 15:32:54 UTC  DONE  all conditions hold
2026-12-03 15:33:56 UTC  DONE  all conditions hold
2026-12-03 15:35:23 UTC  DONE  all conditions hold
```
