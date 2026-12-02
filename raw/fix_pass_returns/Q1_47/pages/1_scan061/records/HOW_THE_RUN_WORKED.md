# How the run worked: Q1_47_1_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_47_1_061

Page: cote 1, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 09:00:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 27 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 30 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:02:47 UTC  PLACES  places=39 pictures=4 his=0 placed_by_map=43
2026-12-02 08:04:22 UTC  CROP  P01 P01_c01.jpg scan_box=192,41,282,118 size=700x599
2026-12-02 08:04:22 UTC  CROP  P02 P02_c01.jpg scan_box=734,50,1188,134 size=700x130
2026-12-02 08:04:22 UTC  CROP  P03 P03_c01.jpg scan_box=1335,69,1515,168 size=700x385
2026-12-02 08:04:22 UTC  CROP  P04 P04_c01.jpg scan_box=1510,38,1651,155 size=700x581
2026-12-02 08:04:22 UTC  CROP  P05 P05_c01.jpg scan_box=201,99,611,164 size=700x111
2026-12-02 08:04:23 UTC  CROP  P08 P08_c01.jpg scan_box=236,210,561,291 size=700x174
2026-12-02 08:04:23 UTC  CROP  P09 P09_c01.jpg scan_box=567,223,742,300 size=700x308
2026-12-02 08:04:23 UTC  CROP  P10 P10_c01.jpg scan_box=966,252,1120,311 size=700x268
2026-12-02 08:04:23 UTC  CROP  P12 P12_c01.jpg scan_box=1501,483,1676,576 size=700x372
2026-12-02 08:04:23 UTC  CROP  P13 P13_c01.jpg scan_box=1206,585,1449,663 size=700x225
2026-12-02 08:04:23 UTC  CROP  P14 P14_c01.jpg scan_box=553,736,764,813 size=700x255
2026-12-02 08:04:24 UTC  CROP  P15 P15_c01.jpg scan_box=695,788,820,888 size=700x560
2026-12-02 08:04:24 UTC  CROP  P16 P16_c01.jpg scan_box=836,787,1212,888 size=700x188
2026-12-02 08:04:24 UTC  CROP  P17 P17_c01.jpg scan_box=1319,815,1488,904 size=700x369
2026-12-02 08:04:24 UTC  CROP  P19 P19_c01.jpg scan_box=482,954,817,1024 size=700x146
2026-12-02 08:04:24 UTC  CROP  P20 P20_c01.jpg scan_box=1197,1016,1283,1063 size=700x383
2026-12-02 08:04:24 UTC  CROP  P21 P21_c01.jpg scan_box=391,1051,534,1122 size=700x348
2026-12-02 08:04:24 UTC  CROP  P22 P22_c01.jpg scan_box=1158,1061,1324,1145 size=700x354
2026-12-02 08:04:25 UTC  CROP  P24 P24_c01.jpg scan_box=1480,1089,1643,1152 size=700x271
2026-12-02 08:04:25 UTC  CROP  P28 P28_c01.jpg scan_box=1451,1241,1545,1305 size=700x477
2026-12-02 08:04:25 UTC  CROP  P29 P29_c01.jpg scan_box=284,1294,432,1359 size=700x307
2026-12-02 08:04:25 UTC  CROP  P30 P30_c01.jpg scan_box=1484,1320,1607,1397 size=700x438
2026-12-02 08:04:25 UTC  CROP  P31 P31_c01.jpg scan_box=719,1379,852,1458 size=700x416
2026-12-02 08:04:25 UTC  CROP  P32 P32_c01.jpg scan_box=1396,1404,1483,1472 size=700x547
2026-12-02 08:04:25 UTC  CROP  P33 P33_c01.jpg scan_box=1527,1438,1622,1480 size=700x309
2026-12-02 08:04:26 UTC  CROP  P34 P34_c01.jpg scan_box=1038,1482,1206,1556 size=700x308
2026-12-02 08:04:26 UTC  CROP  P35 P35_c01.jpg scan_box=1258,1502,1375,1561 size=700x353
2026-12-02 08:04:26 UTC  CROP  P36 P36_c01.jpg scan_box=843,1543,929,1617 size=700x602
2026-12-02 08:04:26 UTC  CROP  P37 P37_c01.jpg scan_box=1484,1549,1608,1613 size=700x361
2026-12-02 08:04:26 UTC  CROP  P38 P38_c01.jpg scan_box=888,1649,1015,1711 size=700x342
2026-12-02 08:04:26 UTC  CROP  P39 P39_c01.jpg scan_box=1211,1656,1328,1712 size=700x335
2026-12-02 08:04:26 UTC  CROP  P42 P42_c01.jpg scan_box=966,1790,1245,1885 size=700x238
2026-12-02 08:04:27 UTC  CROP  P43 P43_c01.jpg scan_box=803,1872,1217,1943 size=700x120
2026-12-02 08:04:27 UTC  CROP  P43 P43_c02.jpg scan_box=382,1971,701,2049 size=700x171
2026-12-02 08:05:18 UTC  CROP  P37 P37_c02.jpg scan_box=1465,1590,1589,1635 size=700x254 on=G04
2026-12-02 08:05:18 UTC  CROP  P12 P12_c02.jpg scan_box=641,470,1017,551 size=700x151
2026-12-02 08:05:18 UTC  CROP  P42 P42_c02.jpg scan_box=403,1775,896,1853 size=700x111
2026-12-02 08:05:18 UTC  CROP  P26 P26_c01.jpg scan_box=1038,1168,1283,1240 size=700x206 on=G03
2026-12-02 08:05:18 UTC  CROP  P27 P27_c01.jpg scan_box=264,1220,466,1282 size=700x215
2026-12-02 08:05:18 UTC  CROP  P22 P22_c02.jpg scan_box=952,1052,1362,1142 size=700x154
2026-12-02 08:05:18 UTC  CROP  P07 P07_c01.jpg scan_box=1259,160,1475,230 size=700x227
2026-12-02 08:06:26 UTC  READINGS  places=39 letters=78 seen_sha256=5fe7518621beb20084c9ab95701f01675e768cf291c9ea5c9def63c1af5615b0
2026-12-02 08:08:21 UTC  CROP  X01 X01_c01.jpg scan_box=272,1450,884,1544 size=700x108 on=G03
2026-12-02 08:08:21 UTC  CROP  X02 X02_c01.jpg scan_box=962,1006,1552,1071 size=700x77 on=G02
2026-12-02 08:10:28 UTC  APPLY  places=39 changed=7 page_sha256=5885fa8f7b6fc980fa856081471eef6f173b71af1b6629f8cc61cef41f1c4d5d answers_sha256=e018ccd797f61c7f6c987c10e0dcce20212218b41a922d25414b76d5f8709826 unknown_commands=0
2026-12-02 08:10:29 UTC  DONE  all conditions hold
2026-12-02 09:00:50 UTC  DONE  all conditions hold
```
