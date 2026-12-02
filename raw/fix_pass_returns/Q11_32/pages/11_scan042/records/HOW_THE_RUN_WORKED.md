# How the run worked: Q11_32_11_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_32_11_042

Page: cote 11, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 24 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 28 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:10 UTC  PLACES  places=35 pictures=7 his=0 placed_by_map=52
2026-12-02 08:50:15 UTC  CROP  P02 P02_c01.jpg scan_box=1053,64,1460,157 size=700x160
2026-12-02 08:50:15 UTC  CROP  P04 P04_c01.jpg scan_box=813,171,888,229 size=700x541
2026-12-02 08:50:16 UTC  CROP  P05 P05_c01.jpg scan_box=1228,174,1443,244 size=700x228
2026-12-02 08:50:16 UTC  CROP  P10 P10_c01.jpg scan_box=771,656,1145,757 size=700x189
2026-12-02 08:50:16 UTC  CROP  P12 P12_c01.jpg scan_box=310,745,815,828 size=700x115
2026-12-02 08:50:16 UTC  CROP  P13 P13_c01.jpg scan_box=1214,767,1393,822 size=700x215
2026-12-02 08:50:16 UTC  CROP  P15 P15_c01.jpg scan_box=303,849,382,904 size=700x487
2026-12-02 08:50:17 UTC  CROP  P16 P16_c01.jpg scan_box=433,841,888,903 size=700x95
2026-12-02 08:50:17 UTC  CROP  P17 P17_c01.jpg scan_box=1239,829,1721,896 size=700x97
2026-12-02 08:50:17 UTC  CROP  P20 P20_c01.jpg scan_box=829,965,1116,1033 size=700x166
2026-12-02 08:50:17 UTC  CROP  P21 P21_c01.jpg scan_box=1154,951,1474,1019 size=700x149
2026-12-02 08:50:17 UTC  CROP  P22 P22_c01.jpg scan_box=305,1062,407,1128 size=700x453
2026-12-02 08:50:17 UTC  CROP  P23 P23_c01.jpg scan_box=417,1052,710,1119 size=700x160
2026-12-02 08:50:18 UTC  CROP  P24 P24_c01.jpg scan_box=440,1109,799,1193 size=700x164
2026-12-02 08:50:18 UTC  CROP  P25 P25_c01.jpg scan_box=1337,1253,1457,1327 size=700x432
2026-12-02 08:50:18 UTC  CROP  P26 P26_c01.jpg scan_box=1076,1324,1394,1408 size=700x185
2026-12-02 08:50:18 UTC  CROP  P27 P27_c01.jpg scan_box=204,1597,281,1677 size=674x700
2026-12-02 08:50:18 UTC  CROP  P28 P28_c01.jpg scan_box=783,1588,1073,1644 size=700x135
2026-12-02 08:50:18 UTC  CROP  P29 P29_c01.jpg scan_box=561,1651,635,1719 size=700x643
2026-12-02 08:50:18 UTC  CROP  P30 P30_c01.jpg scan_box=448,1719,837,1803 size=700x151
2026-12-02 08:50:19 UTC  CROP  P31 P31_c01.jpg scan_box=1238,1698,1321,1775 size=700x649
2026-12-02 08:50:19 UTC  CROP  P32 P32_c01.jpg scan_box=1449,1730,1530,1801 size=700x614
2026-12-02 08:50:19 UTC  CROP  P36 P36_c01.jpg scan_box=261,1869,629,1942 size=700x139
2026-12-02 08:50:19 UTC  CROP  P38 P38_c01.jpg scan_box=786,1930,913,1996 size=700x364
2026-12-02 08:50:19 UTC  CROP  P40 P40_c01.jpg scan_box=263,2046,507,2109 size=700x181
2026-12-02 08:50:19 UTC  CROP  P41 P41_c01.jpg scan_box=1107,2029,1402,2085 size=700x133
2026-12-02 08:50:19 UTC  CROP  P43 P43_c01.jpg scan_box=141,2101,257,2205 size=700x628
2026-12-02 08:50:20 UTC  CROP  P48 P48_c01.jpg scan_box=237,2163,321,2212 size=700x408
2026-12-02 08:50:20 UTC  CROP  P49 P49_c01.jpg scan_box=470,2160,636,2212 size=700x219
2026-12-02 08:50:20 UTC  CROP  P53 P53_c01.jpg scan_box=1241,2150,1495,2211 size=700x168
2026-12-02 08:50:20 UTC  CROP  P54 P54_c01.jpg scan_box=772,20,1068,103 size=700x196 on=G01
2026-12-02 08:50:20 UTC  CROP  P55 P55_c01.jpg scan_box=7,1382,194,1466 size=700x314
2026-12-02 08:50:20 UTC  CROP  P56 P56_c01.jpg scan_box=9,1427,313,1619 size=700x442
2026-12-02 08:52:03 UTC  READINGS  places=35 letters=66 seen_sha256=4623e4dc06a594216c1cfaecbc681ee315f77180543ded94873f8b9f0d637898
2026-12-02 08:53:43 UTC  CROP  P26 P26_c02.jpg scan_box=1354,1360,1384,1388 size=700x653
2026-12-02 08:53:43 UTC  CROP  P21 P21_c02.jpg scan_box=1347,1202,1615,1273 size=700x185 on=G03
2026-12-02 08:53:44 UTC  CROP  P23 P23_c02.jpg scan_box=306,1034,1010,1118 size=700x84 on=G03
2026-12-02 08:53:44 UTC  CROP  P55 P55_c02.jpg scan_box=708,7,1245,185 size=700x232 on=page.jpg
2026-12-02 08:53:44 UTC  CROP  P56 P56_c02.jpg scan_box=94,1387,312,1496 size=700x350 on=M01
2026-12-02 08:53:44 UTC  CROP  P54 P54_c02.jpg scan_box=3,680,792,1605 size=597x700 on=page.jpg
2026-12-02 08:55:21 UTC  CROP  P21 P21_c03.jpg scan_box=1184,954,1624,1023 size=700x110 on=G02
2026-12-02 08:55:21 UTC  CROP  X01 X01_c01.jpg scan_box=388,338,562,411 size=700x294 on=G01
2026-12-02 08:55:21 UTC  CROP  X02 X02_c01.jpg scan_box=192,456,356,524 size=700x290 on=G01
2026-12-02 08:55:21 UTC  CROP  X03 X03_c01.jpg scan_box=699,527,885,594 size=700x252 on=G01
2026-12-02 08:55:22 UTC  CROP  X04 X04_c01.jpg scan_box=375,688,558,754 size=700x252 on=G02
2026-12-02 08:55:22 UTC  CROP  X05 X05_c01.jpg scan_box=821,1190,1013,1266 size=700x277 on=G03
2026-12-02 09:00:52 UTC  APPLY  places=35 changed=28 page_sha256=b99a865fb0686baa1df5b0ff85c71398233c59af4ed42a41e81d808c6fc46ab2 answers_sha256=899baa14e412761d3f95d387f82ed601c8896a679006941b9e41e41a2b26e294 unknown_commands=0
2026-12-02 09:00:52 UTC  DONE  all conditions hold
2026-12-02 09:03:30 UTC  DONE  all conditions hold
```
