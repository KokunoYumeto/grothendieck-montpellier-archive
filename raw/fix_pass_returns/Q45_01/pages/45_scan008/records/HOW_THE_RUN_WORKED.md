# How the run worked: Q45_01_45_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_01_45_008

Page: cote 45, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 14:38:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:27:05 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=27
2026-12-03 14:28:34 UTC  CROP  P01 P01_c01.jpg scan_box=551,49,1047,125 size=700x107
2026-12-03 14:28:34 UTC  CROP  P01 P01_c02.jpg scan_box=540,100,989,228 size=700x200
2026-12-03 14:28:34 UTC  CROP  P01 P01_c03.jpg scan_box=573,192,1046,293 size=700x149
2026-12-03 14:28:34 UTC  CROP  P04 P04_c01.jpg scan_box=765,312,867,393 size=700x556
2026-12-03 14:28:35 UTC  CROP  P05 P05_c01.jpg scan_box=1362,323,1611,403 size=700x225
2026-12-03 14:28:35 UTC  CROP  P10 P10_c01.jpg scan_box=732,510,885,601 size=700x416
2026-12-03 14:28:35 UTC  CROP  P15 P15_c01.jpg scan_box=691,842,811,915 size=700x426
2026-12-03 14:28:35 UTC  CROP  P16 P16_c01.jpg scan_box=1024,826,1152,916 size=700x492
2026-12-03 14:28:35 UTC  CROP  P17 P17_c01.jpg scan_box=1127,828,1453,933 size=700x225
2026-12-03 14:28:35 UTC  CROP  P17 P17_c02.jpg scan_box=1439,842,1688,947 size=700x295
2026-12-03 14:29:20 UTC  CROP  P18 P18_c01.jpg scan_box=1008,952,1415,1029 size=700x132
2026-12-03 14:29:20 UTC  CROP  P20 P20_c01.jpg scan_box=1382,1217,1566,1277 size=700x228
2026-12-03 14:29:20 UTC  CROP  P21 P21_c01.jpg scan_box=486,1328,559,1399 size=700x681
2026-12-03 14:29:21 UTC  CROP  P22 P22_c01.jpg scan_box=569,1317,890,1402 size=700x185
2026-12-03 14:29:21 UTC  CROP  P24 P24_c01.jpg scan_box=807,1505,1206,1570 size=700x114
2026-12-03 14:29:21 UTC  CROP  P25 P25_c01.jpg scan_box=714,1645,1356,1713 size=700x74
2026-12-03 14:29:21 UTC  CROP  P26 P26_c01.jpg scan_box=356,1848,880,1928 size=700x107
2026-12-03 14:29:21 UTC  CROP  P27 P27_c01.jpg scan_box=1146,2042,1236,2118 size=700x591
2026-12-03 14:30:33 UTC  CROP  P02 P02_c01.jpg scan_box=552,289,688,382 size=700x479
2026-12-03 14:30:33 UTC  CROP  P14 P14_c01.jpg scan_box=1147,720,1407,808 size=700x237
2026-12-03 14:30:33 UTC  CROP  P12 P12_c01.jpg scan_box=1035,601,1122,710 size=559x700
2026-12-03 14:30:33 UTC  CROP  P13 P13_c01.jpg scan_box=531,733,688,804 size=700x317
2026-12-03 14:31:19 UTC  READINGS  places=16 letters=29 seen_sha256=d803714c5cb8ef04a6d66d3734c72c14d8cb45df3fcc78563bcb496185b9671c
2026-12-03 14:33:02 UTC  CROP  X01 X01_c01.jpg scan_box=1054,513,1130,575 size=700x571 on=G02
2026-12-03 14:33:02 UTC  CROP  X02 X02_c01.jpg scan_box=1328,949,1428,1025 size=700x532 on=G03
2026-12-03 14:33:02 UTC  CROP  X03 X03_c01.jpg scan_box=327,1194,629,1295 size=700x234 on=G03
2026-12-03 14:33:03 UTC  CROP  X04 X04_c01.jpg scan_box=1233,1257,1620,1404 size=700x266 on=G03
2026-12-03 14:33:03 UTC  CROP  X05 X05_c01.jpg scan_box=655,1748,878,1823 size=700x235 on=G04
2026-12-03 14:37:43 UTC  APPLY  places=16 changed=14 page_sha256=1851f9d94a48b7c0c171cefdcd219fa63e7278331adc397c276dd46295c7740e answers_sha256=22145c1baa34297c11a1316ed042e92d7684598d7933ced6028b06a5fdd79dd3 unknown_commands=0
2026-12-03 14:37:43 UTC  DONE  all conditions hold
2026-12-03 14:38:24 UTC  DONE  all conditions hold
```
