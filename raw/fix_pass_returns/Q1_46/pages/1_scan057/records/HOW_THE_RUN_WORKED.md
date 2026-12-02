# How the run worked: Q1_46_1_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_46_1_057

Page: cote 1, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 28 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 12 |
| PAGE | 3 |
| SKELETON | 8 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 28 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 28 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:12:16 UTC  PLACES  places=38 pictures=5 his=3 placed_by_map=42
2026-12-02 08:13:05 UTC  CROP  P01 P01_c01.jpg scan_box=801,45,1019,134 size=700x286
2026-12-02 08:13:05 UTC  CROP  P02 P02_c01.jpg scan_box=336,144,423,230 size=700x692
2026-12-02 08:13:05 UTC  CROP  P02 P02_c02.jpg scan_box=836,136,1131,222 size=700x204
2026-12-02 08:13:05 UTC  CROP  P03 P03_c01.jpg scan_box=1192,324,1642,406 size=700x128
2026-12-02 08:13:06 UTC  CROP  P05 P05_c01.jpg scan_box=439,432,690,507 size=700x209
2026-12-02 08:13:06 UTC  CROP  P07 P07_c01.jpg scan_box=1364,525,1587,598 size=700x229
2026-12-02 08:13:06 UTC  CROP  P08 P08_c01.jpg scan_box=621,604,820,670 size=700x232
2026-12-02 08:13:06 UTC  CROP  P09 P09_c01.jpg scan_box=1093,600,1306,679 size=700x260
2026-12-02 08:13:06 UTC  CROP  P11 P11_c01.jpg scan_box=1075,695,1173,762 size=700x479
2026-12-02 08:13:06 UTC  CROP  P12 P12_c01.jpg scan_box=731,788,828,860 size=700x520
2026-12-02 08:13:07 UTC  CROP  P13 P13_c01.jpg scan_box=1353,791,1620,864 size=700x191
2026-12-02 08:13:07 UTC  CROP  P15 P15_c01.jpg scan_box=273,932,585,1013 size=700x182
2026-12-02 08:13:07 UTC  CROP  P16 P16_c01.jpg scan_box=562,1033,787,1094 size=700x190
2026-12-02 08:13:07 UTC  CROP  P17 P17_c01.jpg scan_box=1292,1061,1527,1108 size=700x140
2026-12-02 08:13:07 UTC  CROP  P18 P18_c01.jpg scan_box=888,1085,1311,1183 size=700x162
2026-12-02 08:13:07 UTC  CROP  P23 P23_c01.jpg scan_box=296,1358,415,1434 size=700x447
2026-12-02 08:13:08 UTC  CROP  P24 P24_c01.jpg scan_box=581,1445,752,1514 size=700x282
2026-12-02 08:13:08 UTC  CROP  P25 P25_c01.jpg scan_box=412,1523,553,1605 size=700x407
2026-12-02 08:13:08 UTC  CROP  P26 P26_c01.jpg scan_box=695,1516,859,1589 size=700x312
2026-12-02 08:13:08 UTC  CROP  P27 P27_c01.jpg scan_box=1055,1508,1319,1597 size=700x236
2026-12-02 08:13:08 UTC  CROP  P28 P28_c01.jpg scan_box=463,1604,620,1697 size=700x415
2026-12-02 08:13:08 UTC  CROP  P29 P29_c01.jpg scan_box=834,1607,1265,1693 size=700x140
2026-12-02 08:13:08 UTC  CROP  P30 P30_c01.jpg scan_box=311,1702,405,1772 size=700x521
2026-12-02 08:13:09 UTC  CROP  P31 P31_c01.jpg scan_box=604,1693,905,1784 size=700x212
2026-12-02 08:13:09 UTC  CROP  P31 P31_c02.jpg scan_box=943,1674,1132,1775 size=700x374
2026-12-02 08:13:09 UTC  CROP  P32 P32_c01.jpg scan_box=1285,1706,1653,1794 size=700x167
2026-12-02 08:13:09 UTC  CROP  P34 P34_c01.jpg scan_box=1003,1772,1242,1841 size=700x202
2026-12-02 08:13:09 UTC  CROP  P35 P35_c01.jpg scan_box=1345,1799,1578,1877 size=700x234
2026-12-02 08:13:09 UTC  CROP  P36 P36_c01.jpg scan_box=1395,1880,1555,1959 size=700x346
2026-12-02 08:13:10 UTC  CROP  P39 P39_c01.jpg scan_box=948,2046,1056,2104 size=700x376
2026-12-02 08:13:10 UTC  CROP  P40 P40_c01.jpg scan_box=1070,2031,1298,2111 size=700x246
2026-12-02 08:13:10 UTC  CROP  P41 P41_c01.jpg scan_box=1307,2034,1537,2117 size=700x253
2026-12-02 08:14:10 UTC  READINGS  places=38 letters=76 seen_sha256=e3889a4dc908bdab0133de35c5915ffc68c856abb5f5a5b07b06bf558d827656
2026-12-02 08:15:07 UTC  CROP  P17 P17_c02.jpg scan_box=1391,1065,1548,1142 size=700x343
2026-12-02 08:15:07 UTC  CROP  P37 P37_c01.jpg scan_box=1089,1965,1317,2033 size=700x209
2026-12-02 08:15:07 UTC  CROP  P03 P03_c02.jpg scan_box=864,280,957,365 size=700x640 on=G01
2026-12-02 08:15:07 UTC  CROP  P09 P09_c02.jpg scan_box=1429,688,1550,762 size=700x428
2026-12-02 08:15:07 UTC  CROP  X01 X01_c01.jpg scan_box=869,272,954,365 size=640x700 on=G01
2026-12-02 08:15:08 UTC  CROP  X02 X02_c01.jpg scan_box=1098,607,1213,672 size=700x396 on=G02
2026-12-02 08:16:53 UTC  APPLY  places=38 changed=4 page_sha256=5c94427a4513745779be287a4cfe69a8d203057764f8649922dab65a584a84fd answers_sha256=0d89ff1dabff1c5c4d0dc64558f86a09057e91707159c5be2ed7b85218809914 unknown_commands=0
2026-12-02 08:16:53 UTC  DONE  all conditions hold
2026-12-02 08:47:20 UTC  DONE  all conditions hold
```
