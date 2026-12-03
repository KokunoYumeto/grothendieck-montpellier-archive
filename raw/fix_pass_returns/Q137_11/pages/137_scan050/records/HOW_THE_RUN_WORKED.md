# How the run worked: Q137_11_137_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_11_137_050

Page: cote 137, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 14:13:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 12 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 29 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 19 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:04:58 UTC  PLACES  places=36 pictures=5 his=0 placed_by_map=41
2026-12-03 14:06:20 UTC  CROP  P01 P01_c01.jpg scan_box=359,50,463,115 size=700x438
2026-12-03 14:06:20 UTC  CROP  P02 P02_c01.jpg scan_box=898,60,1327,132 size=700x117
2026-12-03 14:06:20 UTC  CROP  P03 P03_c01.jpg scan_box=230,130,393,181 size=700x219
2026-12-03 14:06:20 UTC  CROP  P04 P04_c01.jpg scan_box=371,243,761,295 size=700x93
2026-12-03 14:06:20 UTC  CROP  P05 P05_c01.jpg scan_box=720,248,865,291 size=700x208
2026-12-03 14:06:20 UTC  CROP  P06 P06_c01.jpg scan_box=1027,240,1321,291 size=700x121
2026-12-03 14:06:21 UTC  CROP  P07 P07_c01.jpg scan_box=1273,241,1387,286 size=700x276
2026-12-03 14:06:21 UTC  CROP  P09 P09_c01.jpg scan_box=831,286,962,365 size=700x422
2026-12-03 14:06:21 UTC  CROP  P10 P10_c01.jpg scan_box=887,303,1037,364 size=700x285
2026-12-03 14:06:21 UTC  CROP  P11 P11_c01.jpg scan_box=457,381,554,426 size=700x325
2026-12-03 14:06:21 UTC  CROP  P12 P12_c01.jpg scan_box=972,339,1429,407 size=700x104
2026-12-03 14:06:21 UTC  CROP  P13 P13_c01.jpg scan_box=1218,362,1441,428 size=700x207
2026-12-03 14:06:22 UTC  CROP  P14 P14_c01.jpg scan_box=538,516,671,568 size=700x274
2026-12-03 14:06:22 UTC  CROP  P16 P16_c01.jpg scan_box=320,640,533,690 size=700x164
2026-12-03 14:06:22 UTC  CROP  P17 P17_c01.jpg scan_box=498,636,627,689 size=700x288
2026-12-03 14:06:22 UTC  CROP  P18 P18_c01.jpg scan_box=589,636,736,690 size=700x257
2026-12-03 14:06:59 UTC  CROP  P19 P19_c01.jpg scan_box=498,696,756,748 size=700x141 on=page.jpg
2026-12-03 14:07:00 UTC  CROP  P20 P20_c01.jpg scan_box=693,696,882,751 size=700x204 on=page.jpg
2026-12-03 14:07:00 UTC  CROP  P21 P21_c01.jpg scan_box=819,692,978,751 size=700x260 on=page.jpg
2026-12-03 14:07:00 UTC  CROP  P22 P22_c01.jpg scan_box=1054,923,1225,982 size=700x242
2026-12-03 14:07:00 UTC  CROP  P24 P24_c01.jpg scan_box=298,1075,746,1167 size=700x144
2026-12-03 14:07:00 UTC  CROP  P25 P25_c01.jpg scan_box=530,1241,1245,1313 size=700x70
2026-12-03 14:07:01 UTC  CROP  P26 P26_c01.jpg scan_box=254,1320,856,1418 size=700x114
2026-12-03 14:07:01 UTC  CROP  P29 P29_c01.jpg scan_box=926,1605,1144,1690 size=700x273 on=page.jpg
2026-12-03 14:07:01 UTC  CROP  P30 P30_c01.jpg scan_box=1121,1727,1498,1804 size=700x143 on=page.jpg
2026-12-03 14:07:01 UTC  CROP  P31 P31_c01.jpg scan_box=814,1812,976,1862 size=700x216
2026-12-03 14:07:01 UTC  CROP  P33 P33_c01.jpg scan_box=596,1877,819,1940 size=700x198
2026-12-03 14:07:01 UTC  CROP  P34 P34_c01.jpg scan_box=1262,1893,1427,1948 size=700x233
2026-12-03 14:07:02 UTC  CROP  P35 P35_c01.jpg scan_box=309,1951,631,2020 size=700x150
2026-12-03 14:07:02 UTC  CROP  P37 P37_c01.jpg scan_box=771,2020,1116,2075 size=700x112
2026-12-03 14:07:02 UTC  CROP  P38 P38_c01.jpg scan_box=395,2089,651,2143 size=700x148
2026-12-03 14:07:02 UTC  CROP  P41 P41_c01.jpg scan_box=596,2137,777,2200 size=700x244
2026-12-03 14:07:02 UTC  CROP  P42 P42_c01.jpg scan_box=55,331,332,567 size=700x596 on=page.jpg
2026-12-03 14:07:02 UTC  CROP  P43 P43_c01.jpg scan_box=40,427,291,652 size=700x627 on=page.jpg
2026-12-03 14:08:31 UTC  READINGS  places=36 letters=67 seen_sha256=8e8dbff88893305e9425678755b1b69c34a24f36a058c10f956447860e294b8c
2026-12-03 14:10:12 UTC  CROP  P12 P12_c02.jpg scan_box=1156,338,1329,389 size=700x206
2026-12-03 14:10:12 UTC  CROP  P29 P29_c02.jpg scan_box=1394,1727,1505,1786 size=700x372 on=page.jpg
2026-12-03 14:10:12 UTC  CROP  P30 P30_c02.jpg scan_box=1457,1775,1505,1841 size=509x700 on=page.jpg
2026-12-03 14:10:12 UTC  CROP  X01 X01_c01.jpg scan_box=520,121,632,184 size=700x394 on=G01
2026-12-03 14:13:33 UTC  APPLY  places=36 changed=16 page_sha256=b95bdc1d53d7abe20c448d486bbf12bd0ee70609204e58a30d800d96a508bd75 answers_sha256=8ae26c5538154d10d0068780bc720ea34b6780d410b76a3fdf58e3a9bff765d1 unknown_commands=0
2026-12-03 14:13:33 UTC  DONE  all conditions hold
```
