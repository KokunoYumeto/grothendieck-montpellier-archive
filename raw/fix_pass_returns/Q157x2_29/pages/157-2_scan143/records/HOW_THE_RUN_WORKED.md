# How the run worked: Q157x2_29_157-2_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_29_157-2_143

Page: cote 157-2, scan 143. Written by tools/done.py from out/progress.log, 2026-12-03 16:23:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:18:30 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=22
2026-12-03 16:19:25 UTC  CROP  P02 P02_c01.jpg scan_box=643,68,741,142 size=700x529
2026-12-03 16:19:25 UTC  CROP  P03 P03_c01.jpg scan_box=831,54,897,132 size=592x700
2026-12-03 16:19:26 UTC  CROP  P04 P04_c01.jpg scan_box=1259,212,1348,293 size=700x637
2026-12-03 16:19:26 UTC  CROP  P09 P09_c01.jpg scan_box=1356,785,1615,895 size=700x297
2026-12-03 16:19:26 UTC  CROP  P10 P10_c01.jpg scan_box=1341,890,1437,980 size=700x656
2026-12-03 16:19:26 UTC  CROP  P13 P13_c01.jpg scan_box=872,1120,1095,1229 size=700x342
2026-12-03 16:19:26 UTC  CROP  P15 P15_c01.jpg scan_box=564,1599,718,1727 size=700x582
2026-12-03 16:19:26 UTC  CROP  P15 P15_c02.jpg scan_box=1221,1559,1599,1706 size=700x272
2026-12-03 16:19:27 UTC  CROP  P16 P16_c01.jpg scan_box=226,1728,335,1813 size=700x546
2026-12-03 16:19:27 UTC  CROP  P17 P17_c01.jpg scan_box=543,1710,670,1791 size=700x446
2026-12-03 16:19:27 UTC  CROP  P20 P20_c01.jpg scan_box=582,2009,763,2128 size=700x460
2026-12-03 16:19:27 UTC  CROP  P20 P20_c02.jpg scan_box=1217,1981,1647,2130 size=700x243
2026-12-03 16:19:27 UTC  CROP  P21 P21_c01.jpg scan_box=220,2143,327,2215 size=700x471
2026-12-03 16:20:23 UTC  CROP  P13 P13_c02.jpg scan_box=1126,1127,1331,1254 size=700x434
2026-12-03 16:20:51 UTC  READINGS  places=11 letters=11 seen_sha256=48545b517bd7a9ffd78d4050c89c252c1469f5a4ff59a7148e396e51c10c34e4
2026-12-03 16:22:01 UTC  CROP  X01 X01_c01.jpg scan_box=669,421,872,696 size=517x700 on=G02
2026-12-03 16:22:01 UTC  CROP  P06 P06_c01.jpg scan_box=430,739,705,830 size=700x232 on=G02
2026-12-03 16:22:01 UTC  CROP  X02 X02_c01.jpg scan_box=531,1469,641,1567 size=700x624 on=G04
2026-12-03 16:22:02 UTC  CROP  X03 X03_c01.jpg scan_box=787,1906,1009,1976 size=700x221 on=G05
2026-12-03 16:23:56 UTC  APPLY  places=11 changed=11 page_sha256=9014b42e098c063bd1422b071bee371a73b319efa74b2b9de1859e817ffdd47c answers_sha256=3fe6c1936a0dc4abd27d13819117052c32c8f982190990034f95a4bd8f43c79e unknown_commands=0
2026-12-03 16:23:56 UTC  DONE  all conditions hold
```
