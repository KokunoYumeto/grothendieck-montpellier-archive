# How the run worked: Q157x3_51_157-3_252

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_51_157-3_252

Page: cote 157-3, scan 252. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 13 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:27 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-03 15:18:43 UTC  CROP  P01 P01_c01.jpg scan_box=608,223,768,291 size=700x298
2026-12-03 15:18:43 UTC  CROP  P01 P01_c02.jpg scan_box=934,214,1068,316 size=700x533
2026-12-03 15:18:44 UTC  CROP  P02 P02_c01.jpg scan_box=370,305,437,524 size=214x700
2026-12-03 15:18:44 UTC  CROP  P03 P03_c01.jpg scan_box=1145,375,1340,461 size=700x309
2026-12-03 15:18:44 UTC  CROP  P05 P05_c01.jpg scan_box=1034,707,1141,784 size=700x504
2026-12-03 15:18:44 UTC  CROP  P06 P06_c01.jpg scan_box=214,874,339,959 size=700x476
2026-12-03 15:18:45 UTC  CROP  P07 P07_c01.jpg scan_box=345,1006,417,1052 size=700x447
2026-12-03 15:18:45 UTC  CROP  P08 P08_c01.jpg scan_box=1242,890,1451,971 size=700x271
2026-12-03 15:18:45 UTC  CROP  P09 P09_c01.jpg scan_box=563,1063,788,1161 size=700x305
2026-12-03 15:18:45 UTC  CROP  P13 P13_c01.jpg scan_box=250,1685,356,1762 size=700x508
2026-12-03 15:18:45 UTC  CROP  P14 P14_c01.jpg scan_box=404,1771,545,1834 size=700x313
2026-12-03 15:18:46 UTC  CROP  P16 P16_c01.jpg scan_box=723,1814,1043,1907 size=700x203
2026-12-03 15:18:46 UTC  CROP  P17 P17_c01.jpg scan_box=245,1980,470,2067 size=700x271 on=G05
2026-12-03 15:18:46 UTC  CROP  P19 P19_c01.jpg scan_box=241,2157,372,2256 size=700x529 on=G05
2026-12-03 15:18:46 UTC  CROP  P20 P20_c01.jpg scan_box=683,2136,944,2229 size=700x249
2026-12-03 15:18:47 UTC  CROP  P21 P21_c01.jpg scan_box=255,2247,714,2354 size=700x163
2026-12-03 15:18:47 UTC  CROP  P22 P22_c01.jpg scan_box=993,2197,1144,2262 size=700x301
2026-12-03 15:20:06 UTC  READINGS  places=16 letters=16 seen_sha256=12767db97da45cec9d67958f7183c55ab0b31665b8fedb80825278e64fb31145
2026-12-03 15:20:48 UTC  CROP  P01 P01_c03.jpg scan_box=280,202,380,302 size=700x700
2026-12-03 15:20:48 UTC  CROP  P13 P13_c02.jpg scan_box=1540,1474,1645,1540 size=700x440 on=G03
2026-12-03 15:20:48 UTC  CROP  X01 X01_c01.jpg scan_box=764,1294,864,1350 size=700x392 on=G03
2026-12-03 15:21:51 UTC  APPLY  places=16 changed=14 page_sha256=1918229e2884f49721e1128885f45ef102713c853a5fdcbfb00f935cee8e34cd answers_sha256=a5857b3bb135c83a1597985923da872bb75619ed43837b5dee79efdacd625ed8 unknown_commands=0
2026-12-03 15:21:52 UTC  DONE  all conditions hold
```
