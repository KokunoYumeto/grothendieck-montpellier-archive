# How the run worked: Q41_01_41_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_01_41_007

Page: cote 41, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 9 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:41 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=39
2026-12-02 08:51:52 UTC  CROP  P01 P01_c01.jpg scan_box=1180,62,1657,144 size=700x120
2026-12-02 08:51:52 UTC  CROP  P01 P01_c02.jpg scan_box=240,203,755,369 size=700x226
2026-12-02 08:51:52 UTC  CROP  P02 P02_c01.jpg scan_box=945,353,1147,423 size=700x243
2026-12-02 08:51:53 UTC  CROP  P03 P03_c01.jpg scan_box=1294,358,1454,421 size=700x276
2026-12-02 08:51:53 UTC  CROP  P04 P04_c01.jpg scan_box=306,473,797,550 size=700x110
2026-12-02 08:51:54 UTC  CROP  P06 P06_c01.jpg scan_box=1137,443,1615,579 size=700x199
2026-12-02 08:51:54 UTC  CROP  P07 P07_c01.jpg scan_box=1275,608,1599,699 size=700x197
2026-12-02 08:51:54 UTC  CROP  P08 P08_c01.jpg scan_box=535,740,789,799 size=700x163
2026-12-02 08:51:55 UTC  CROP  P09 P09_c01.jpg scan_box=825,729,903,802 size=700x655
2026-12-02 08:51:55 UTC  CROP  P10 P10_c01.jpg scan_box=1201,718,1329,775 size=700x312
2026-12-02 08:51:56 UTC  CROP  P11 P11_c01.jpg scan_box=374,808,940,912 size=700x129
2026-12-02 08:51:56 UTC  CROP  P12 P12_c01.jpg scan_box=1232,835,1517,904 size=700x169
2026-12-02 08:51:57 UTC  CROP  P13 P13_c01.jpg scan_box=328,934,554,1055 size=700x375
2026-12-02 08:51:57 UTC  CROP  P14 P14_c01.jpg scan_box=647,949,893,1025 size=700x216
2026-12-02 08:51:57 UTC  CROP  P15 P15_c01.jpg scan_box=1048,903,1420,1025 size=700x230
2026-12-02 08:51:58 UTC  CROP  P16 P16_c01.jpg scan_box=1448,901,1651,984 size=700x286
2026-12-02 08:51:58 UTC  CROP  P17 P17_c01.jpg scan_box=353,1050,457,1139 size=700x599
2026-12-02 08:51:59 UTC  CROP  P19 P19_c01.jpg scan_box=956,1017,1112,1100 size=700x372
2026-12-02 08:51:59 UTC  CROP  P20 P20_c01.jpg scan_box=348,1143,554,1236 size=700x316
2026-12-02 08:51:59 UTC  CROP  P21 P21_c01.jpg scan_box=932,1114,1031,1200 size=700x608
2026-12-02 08:52:00 UTC  CROP  P22 P22_c01.jpg scan_box=1026,1103,1319,1198 size=700x227
2026-12-02 08:52:00 UTC  CROP  P23 P23_c01.jpg scan_box=1341,1099,1654,1172 size=700x163
2026-12-02 08:52:33 UTC  CROP  P26 P26_c01.jpg scan_box=642,1316,750,1409 size=700x603
2026-12-02 08:52:33 UTC  CROP  P27 P27_c01.jpg scan_box=849,1298,965,1384 size=700x519
2026-12-02 08:52:34 UTC  CROP  P28 P28_c01.jpg scan_box=1416,1274,1538,1369 size=700x545
2026-12-02 08:52:34 UTC  CROP  P31 P31_c01.jpg scan_box=1289,1373,1476,1460 size=700x326
2026-12-02 08:52:35 UTC  CROP  P32 P32_c01.jpg scan_box=408,1513,669,1607 size=700x252
2026-12-02 08:52:35 UTC  CROP  P33 P33_c01.jpg scan_box=1491,1467,1604,1528 size=700x378
2026-12-02 08:52:35 UTC  CROP  P34 P34_c01.jpg scan_box=703,1671,1105,1771 size=700x174
2026-12-02 08:52:36 UTC  CROP  P34 P34_c02.jpg scan_box=1056,1643,1275,1739 size=700x307
2026-12-02 08:52:36 UTC  CROP  P35 P35_c01.jpg scan_box=413,1761,913,1881 size=700x168
2026-12-02 08:52:37 UTC  CROP  P36 P36_c01.jpg scan_box=1071,1785,1163,1869 size=700x639
2026-12-02 08:52:37 UTC  CROP  P37 P37_c01.jpg scan_box=1182,1734,1624,1843 size=700x173
2026-12-02 08:52:37 UTC  CROP  P38 P38_c01.jpg scan_box=1013,1985,1108,2048 size=700x464
2026-12-02 08:52:38 UTC  CROP  P39 P39_c01.jpg scan_box=448,2057,561,2126 size=700x427
2026-12-02 08:52:38 UTC  CROP  P41 P41_c01.jpg scan_box=22,1073,362,1237 size=700x338
2026-12-02 08:52:39 UTC  CROP  P09 P09_c02.jpg scan_box=985,713,1192,787 size=700x250
2026-12-02 08:53:37 UTC  READINGS  places=34 letters=68 seen_sha256=1bd6983e1ba3856b911d28aca346e1b493e29a7c6865246a10393a836bd2d923
2026-12-02 08:56:16 UTC  CROP  P30 P30_c01.jpg scan_box=1152,1376,1241,1466 size=692x700 on=G04
2026-12-02 09:02:34 UTC  APPLY  places=34 changed=12 page_sha256=366931aa6180527c3b219a89381c6c716c6335ec2c5a15517167a6221ff71359 answers_sha256=cfe8c3e526e778258e04fef2995f989391a6c9d205976de01dcae1cc5a65001d unknown_commands=0
2026-12-02 09:02:34 UTC  DONE  all conditions hold
2026-12-02 09:03:55 UTC  DONE  all conditions hold
```
