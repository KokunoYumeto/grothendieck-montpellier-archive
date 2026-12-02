# How the run worked: Q93_25_93_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_25_93_086

Page: cote 93, scan 86. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 28 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 22 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:25 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=40
2026-12-02 08:58:54 UTC  CROP  P01 P01_c01.jpg scan_box=198,88,250,147 size=617x700
2026-12-02 08:58:54 UTC  CROP  P02 P02_c01.jpg scan_box=747,192,914,270 size=700x327
2026-12-02 08:58:54 UTC  CROP  P03 P03_c01.jpg scan_box=276,319,527,382 size=700x176
2026-12-02 08:58:54 UTC  CROP  P04 P04_c01.jpg scan_box=747,258,943,369 size=700x396
2026-12-02 08:58:54 UTC  CROP  P05 P05_c01.jpg scan_box=943,307,1238,356 size=700x116
2026-12-02 08:58:54 UTC  CROP  P07 P07_c01.jpg scan_box=687,475,1080,634 size=700x283
2026-12-02 08:58:55 UTC  CROP  P07 P07_c02.jpg scan_box=1074,489,1352,631 size=700x358
2026-12-02 08:58:55 UTC  CROP  P09 P09_c01.jpg scan_box=245,638,861,735 size=700x110
2026-12-02 08:58:55 UTC  CROP  P12 P12_c01.jpg scan_box=317,768,557,839 size=700x207
2026-12-02 08:58:55 UTC  CROP  P13 P13_c01.jpg scan_box=957,796,1155,857 size=700x216
2026-12-02 08:58:55 UTC  CROP  P16 P16_c01.jpg scan_box=1078,863,1250,942 size=700x322
2026-12-02 08:58:56 UTC  CROP  P17 P17_c01.jpg scan_box=1244,852,1407,937 size=700x365
2026-12-02 08:58:56 UTC  CROP  P18 P18_c01.jpg scan_box=437,929,759,1009 size=700x174
2026-12-02 08:58:56 UTC  CROP  P18 P18_c02.jpg scan_box=774,919,1108,997 size=700x163
2026-12-02 08:59:27 UTC  CROP  P19 P19_c01.jpg scan_box=474,973,915,1054 size=700x129
2026-12-02 08:59:28 UTC  CROP  P19 P19_c02.jpg scan_box=1001,973,1311,1046 size=700x165
2026-12-02 08:59:28 UTC  CROP  P20 P20_c01.jpg scan_box=694,1042,1041,1126 size=700x169
2026-12-02 08:59:28 UTC  CROP  P21 P21_c01.jpg scan_box=746,1108,1083,1204 size=700x199
2026-12-02 08:59:28 UTC  CROP  P21 P21_c02.jpg scan_box=1094,1094,1344,1210 size=700x325
2026-12-02 08:59:28 UTC  CROP  P22 P22_c01.jpg scan_box=449,1198,921,1283 size=700x126
2026-12-02 08:59:28 UTC  CROP  P24 P24_c01.jpg scan_box=1275,1260,1499,1326 size=700x206
2026-12-02 08:59:29 UTC  CROP  P26 P26_c01.jpg scan_box=992,1352,1152,1414 size=700x271
2026-12-02 08:59:29 UTC  CROP  P31 P31_c01.jpg scan_box=349,1501,634,1623 size=700x300 on=G03
2026-12-02 08:59:29 UTC  CROP  P32 P32_c01.jpg scan_box=1188,1495,1465,1590 size=700x240 on=G03
2026-12-02 08:59:29 UTC  CROP  P34 P34_c01.jpg scan_box=724,1595,952,1655 size=700x184 on=G03
2026-12-02 08:59:29 UTC  CROP  P35 P35_c01.jpg scan_box=383,1687,666,1784 size=700x240
2026-12-02 08:59:29 UTC  CROP  P37 P37_c01.jpg scan_box=849,1807,1162,1881 size=700x165
2026-12-02 08:59:29 UTC  CROP  P38 P38_c01.jpg scan_box=821,1880,1203,1962 size=700x150
2026-12-02 08:59:30 UTC  CROP  P39 P39_c01.jpg scan_box=991,1921,1257,1994 size=700x192
2026-12-02 08:59:30 UTC  CROP  P40 P40_c01.jpg scan_box=709,1950,1104,2051 size=700x179
2026-12-02 09:00:02 UTC  CROP  P41 P41_c01.jpg scan_box=1103,1989,1452,2082 size=700x187
2026-12-02 09:00:02 UTC  CROP  P42 P42_c01.jpg scan_box=599,2074,757,2146 size=700x319
2026-12-02 09:00:03 UTC  CROP  P43 P43_c01.jpg scan_box=1062,2078,1498,2170 size=700x148
2026-12-02 09:00:03 UTC  CROP  P44 P44_c01.jpg scan_box=45,516,244,668 size=700x535 on=G02
2026-12-02 09:00:03 UTC  CROP  P45 P45_c01.jpg scan_box=19,1112,336,1319 size=700x457
2026-12-02 09:00:03 UTC  CROP  P45 P45_c02.jpg scan_box=29,1487,391,1700 size=700x412
2026-12-02 09:00:03 UTC  CROP  P46 P46_c01.jpg scan_box=55,1774,401,2011 size=700x479 on=G05
2026-12-02 09:00:03 UTC  CROP  P46 P46_c02.jpg scan_box=55,2056,458,2209 size=700x266 on=G05
2026-12-02 09:00:04 UTC  CROP  P38 P38_c02.jpg scan_box=1117,1863,1454,1933 size=700x145 on=G05
2026-12-02 09:00:04 UTC  CROP  P29 P29_c01.jpg scan_box=789,1417,1240,1485 size=700x106 on=G03
2026-12-02 09:00:04 UTC  CROP  P14 P14_c01.jpg scan_box=1299,810,1383,870 size=700x500 on=G02
2026-12-02 09:00:04 UTC  CROP  P15 P15_c01.jpg scan_box=982,869,1089,928 size=700x386 on=G02
2026-12-02 09:02:35 UTC  READINGS  places=36 letters=71 seen_sha256=fad9e699fdc9c4bf5b2a30253c97cd215c6e01558fb7338cdf4037168d1542ed
2026-12-02 09:03:47 UTC  CROP  P12 P12_c02.jpg scan_box=750,781,1127,854 size=700x136
2026-12-02 09:03:47 UTC  CROP  P22 P22_c02.jpg scan_box=909,1201,1205,1277 size=700x180
2026-12-02 09:03:47 UTC  CROP  P39 P39_c02.jpg scan_box=1084,1926,1460,2001 size=700x140 on=G05
2026-12-02 09:08:06 UTC  APPLY  places=36 changed=13 page_sha256=a2ab18846cb5a82bbf9ff505f0fbadada1b65a21e73510788c461b09a07fb570 answers_sha256=869c8a66cfda149b2a2cc62c23013e689aeeb0c26b49d50f025d559d1595254f unknown_commands=0
2026-12-02 09:08:06 UTC  DONE  all conditions hold
2026-12-02 09:32:47 UTC  DONE  all conditions hold
```
