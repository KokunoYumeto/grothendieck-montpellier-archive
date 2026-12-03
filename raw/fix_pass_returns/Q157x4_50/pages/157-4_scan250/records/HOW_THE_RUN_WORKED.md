# How the run worked: Q157x4_50_157-4_250

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_50_157-4_250

Page: cote 157-4, scan 250. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P07 (none (G01 x0.64)).

## The log

```
2026-12-03 15:20:41 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=43
2026-12-03 15:22:33 UTC  CROP  P01 P01_c01.jpg scan_box=218,116,559,197 size=700x166
2026-12-03 15:22:33 UTC  CROP  P04 P04_c01.jpg scan_box=873,428,1139,525 size=700x255
2026-12-03 15:22:34 UTC  CROP  P05 P05_c01.jpg scan_box=218,605,625,709 size=700x179
2026-12-03 15:22:34 UTC  CROP  P06 P06_c01.jpg scan_box=628,675,737,775 size=700x642
2026-12-03 15:22:34 UTC  CROP  P08 P08_c01.jpg scan_box=352,900,466,1025 size=638x700
2026-12-03 15:22:35 UTC  CROP  P10 P10_c01.jpg scan_box=668,895,883,1004 size=700x355
2026-12-03 15:22:35 UTC  CROP  P12 P12_c01.jpg scan_box=350,1142,509,1222 size=700x352
2026-12-03 15:22:35 UTC  CROP  P14 P14_c01.jpg scan_box=361,1198,503,1315 size=700x577
2026-12-03 15:22:36 UTC  CROP  P16 P16_c01.jpg scan_box=1045,1103,1158,1176 size=700x452
2026-12-03 15:22:36 UTC  CROP  P24 P24_c01.jpg scan_box=1316,1225,1661,1286 size=700x124
2026-12-03 15:22:36 UTC  CROP  P30 P30_c01.jpg scan_box=301,1519,456,1634 size=700x519 on=M01
2026-12-03 15:22:37 UTC  CROP  P32 P32_c01.jpg scan_box=1505,1569,1665,1737 size=667x700 on=page.jpg
2026-12-03 15:22:37 UTC  CROP  P34 P34_c01.jpg scan_box=1326,1748,1631,1831 size=700x190
2026-12-03 15:22:37 UTC  CROP  P36 P36_c01.jpg scan_box=625,1938,893,2012 size=700x193
2026-12-03 15:22:37 UTC  CROP  P40 P40_c01.jpg scan_box=781,2076,988,2173 size=700x328
2026-12-03 15:22:38 UTC  CROP  P41 P41_c01.jpg scan_box=96,2168,278,2305 size=700x527 on=M01
2026-12-03 15:22:38 UTC  CROP  P44 P44_c01.jpg scan_box=19,1047,414,1633 size=472x700 on=page.jpg
2026-12-03 15:22:38 UTC  CROP  P44 P44_c02.jpg scan_box=87,497,566,1083 size=572x700 on=page.jpg
2026-12-03 15:22:38 UTC  CROP  P44 P44_c03.jpg scan_box=207,95,705,613 size=673x700 on=page.jpg
2026-12-03 15:23:31 UTC  CROP  P41 P41_c02.jpg scan_box=272,2192,491,2296 size=700x332 on=M01
2026-12-03 15:23:31 UTC  CROP  P29 P29_c01.jpg scan_box=958,1315,1378,1420 size=700x175 on=G02
2026-12-03 15:25:41 UTC  READINGS  places=19 letters=19 seen_sha256=c360974b1bb1efcc5bd15cb112d4cfc29ef9c0311e8762f88bb3ef1fbb54a847
2026-12-03 15:27:33 UTC  CROP  X01 X01_c01.jpg scan_box=988,2147,1163,2223 size=700x304 on=G04
2026-12-03 15:27:33 UTC  CROP  X02 X02_c01.jpg scan_box=866,1325,1386,1416 size=700x123 on=G02
2026-12-03 15:27:34 UTC  CROP  X03 X03_c01.jpg scan_box=1410,1276,1670,1375 size=700x267 on=G02
2026-12-03 15:27:34 UTC  CROP  X04 X04_c01.jpg scan_box=980,1253,1388,1322 size=700x118 on=G02
2026-12-03 15:32:13 UTC  APPLY  places=19 changed=16 page_sha256=81fd0d59c49119069744ea814a5382ecf1decdd34dc780c71fd335e9538ee36b answers_sha256=16fa15b3438f7f2ac657203d5897202c4747e560a627c3aa540d6bc953891762 unknown_commands=0
2026-12-03 15:32:13 UTC  DONE  all conditions hold
```
