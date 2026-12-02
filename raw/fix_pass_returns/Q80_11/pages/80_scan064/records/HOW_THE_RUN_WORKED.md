# How the run worked: Q80_11_80_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_11_80_064

Page: cote 80, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 12:38:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: P37 (none (G04 x0.93)).

## The log

```
2026-12-02 12:12:00 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=40
2026-12-02 12:13:57 UTC  CROP  P01 P01_c01.jpg scan_box=286,70,515,153 size=700x254
2026-12-02 12:13:57 UTC  CROP  P03 P03_c01.jpg scan_box=472,75,598,157 size=700x456
2026-12-02 12:13:57 UTC  CROP  P07 P07_c01.jpg scan_box=279,262,437,373 size=700x492
2026-12-02 12:13:58 UTC  CROP  P09 P09_c01.jpg scan_box=354,601,622,715 size=700x298
2026-12-02 12:13:58 UTC  CROP  P13 P13_c01.jpg scan_box=943,944,1066,1039 size=700x541
2026-12-02 12:13:58 UTC  CROP  P14 P14_c01.jpg scan_box=685,1032,779,1112 size=700x596
2026-12-02 12:13:58 UTC  CROP  P17 P17_c01.jpg scan_box=449,1227,631,1371 size=700x554
2026-12-02 12:13:59 UTC  CROP  P18 P18_c01.jpg scan_box=743,1217,880,1328 size=700x567
2026-12-02 12:13:59 UTC  CROP  P19 P19_c01.jpg scan_box=1004,1196,1103,1286 size=700x636
2026-12-02 12:13:59 UTC  CROP  P21 P21_c01.jpg scan_box=513,1349,584,1419 size=700x690
2026-12-02 12:14:00 UTC  CROP  P22 P22_c01.jpg scan_box=706,1552,785,1620 size=700x603
2026-12-02 12:14:01 UTC  CROP  P23 P23_c01.jpg scan_box=602,1491,670,1560 size=690x700
2026-12-02 12:14:01 UTC  CROP  P24 P24_c01.jpg scan_box=298,1713,360,1764 size=700x576 on=G04
2026-12-02 12:14:02 UTC  CROP  P25 P25_c01.jpg scan_box=433,1462,491,1519 size=700x688 on=G02
2026-12-02 12:14:02 UTC  CROP  P26 P26_c01.jpg scan_box=470,1555,515,1592 size=700x576 on=G04
2026-12-02 12:14:02 UTC  CROP  P27 P27_c01.jpg scan_box=805,1313,981,1373 size=700x239
2026-12-02 12:14:03 UTC  CROP  P28 P28_c01.jpg scan_box=1138,1288,1236,1358 size=700x500
2026-12-02 12:14:03 UTC  CROP  P28 P28_c02.jpg scan_box=1169,1371,1267,1441 size=700x500
2026-12-02 12:14:03 UTC  CROP  P30 P30_c01.jpg scan_box=708,1865,787,1920 size=700x487
2026-12-02 12:14:03 UTC  CROP  P32 P32_c01.jpg scan_box=729,1700,887,1764 size=700x284 on=G04
2026-12-02 12:14:04 UTC  CROP  P34 P34_c01.jpg scan_box=1348,1758,1410,1833 size=579x700
2026-12-02 12:14:04 UTC  CROP  P35 P35_c01.jpg scan_box=1600,1779,1662,1848 size=629x700
2026-12-02 12:14:04 UTC  CROP  P36 P36_c01.jpg scan_box=696,1952,781,2014 size=700x511
2026-12-02 12:14:04 UTC  CROP  P42 P42_c01.jpg scan_box=388,2155,526,2224 size=700x350
2026-12-02 12:14:05 UTC  CROP  P43 P43_c01.jpg scan_box=653,2164,735,2218 size=700x461
2026-12-02 12:14:05 UTC  CROP  P44 P44_c01.jpg scan_box=1118,2119,1324,2219 size=700x340
2026-12-02 12:14:48 UTC  CROP  P30 P30_c02.jpg scan_box=884,1589,954,1642 size=700x530 on=G03
2026-12-02 12:14:48 UTC  CROP  P17 P17_c02.jpg scan_box=251,1228,520,1355 size=700x330 on=G02
2026-12-02 12:14:49 UTC  CROP  P28 P28_c03.jpg scan_box=1382,1290,1485,1357 size=700x455 on=G03
2026-12-02 12:15:47 UTC  READINGS  places=29 letters=56 seen_sha256=268ac8cf8285583b8ebec333356390c0308641942916bde5a3f2d69f37e15ba7
2026-12-02 12:16:49 UTC  CROP  P25 P25_c02.jpg scan_box=469,1458,506,1492 size=700x643 on=G02
2026-12-02 12:16:49 UTC  CROP  P41 P41_c01.jpg scan_box=1151,2021,1486,2130 size=700x228
2026-12-02 12:16:49 UTC  CROP  X01 X01_c01.jpg scan_box=1382,2223,1677,2351 size=700x304 on=page.jpg
2026-12-02 12:19:19 UTC  APPLY  places=29 changed=11 page_sha256=672bc518f6ef878294e8f28da3dcecc0ff185f69a6ffd1474092384da975d94a answers_sha256=12c65f0c2a686d210705727c635a5e442528ee4feef0e8335374da8c9783bc23 unknown_commands=0
2026-12-02 12:19:20 UTC  DONE  all conditions hold
2026-12-02 12:38:16 UTC  DONE  all conditions hold
```
