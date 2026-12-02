# How the run worked: Q21_01_21_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_01_21_008

Page: cote 21, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 08:57:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| SKELETON | 11 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 34 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 23 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:50 UTC  PLACES  places=38 pictures=6 his=0 placed_by_map=41
2026-12-02 08:47:08 UTC  CROP  P01 P01_c01.jpg scan_box=558,177,893,244 size=700x140
2026-12-02 08:47:08 UTC  CROP  P01 P01_c02.jpg scan_box=891,178,1274,246 size=700x124
2026-12-02 08:47:08 UTC  CROP  P02 P02_c01.jpg scan_box=1209,239,1266,302 size=633x700
2026-12-02 08:47:09 UTC  CROP  P03 P03_c01.jpg scan_box=1169,288,1238,354 size=700x670
2026-12-02 08:47:09 UTC  CROP  P04 P04_c01.jpg scan_box=1409,397,1576,451 size=700x226
2026-12-02 08:47:09 UTC  CROP  P05 P05_c01.jpg scan_box=1277,450,1691,569 size=700x201
2026-12-02 08:47:09 UTC  CROP  P06 P06_c01.jpg scan_box=1598,454,1690,504 size=700x380
2026-12-02 08:47:09 UTC  CROP  P08 P08_c01.jpg scan_box=1152,545,1230,597 size=700x467
2026-12-02 08:47:09 UTC  CROP  P09 P09_c01.jpg scan_box=1235,557,1672,625 size=700x109
2026-12-02 08:47:10 UTC  CROP  P14 P14_c01.jpg scan_box=555,834,1000,888 size=700x85
2026-12-02 08:47:10 UTC  CROP  P16 P16_c01.jpg scan_box=538,938,836,1022 size=700x197
2026-12-02 08:47:10 UTC  CROP  P16 P16_c02.jpg scan_box=827,940,1186,1004 size=700x125
2026-12-02 08:47:10 UTC  CROP  P17 P17_c01.jpg scan_box=912,1077,1327,1150 size=700x123
2026-12-02 08:47:10 UTC  CROP  P20 P20_c01.jpg scan_box=1247,1130,1338,1217 size=700x669
2026-12-02 08:47:10 UTC  CROP  P21 P21_c01.jpg scan_box=326,1188,542,1256 size=700x220
2026-12-02 08:47:10 UTC  CROP  P22 P22_c01.jpg scan_box=362,1261,424,1308 size=700x531
2026-12-02 08:47:11 UTC  CROP  P23 P23_c01.jpg scan_box=423,1256,655,1316 size=700x181
2026-12-02 08:47:11 UTC  CROP  P24 P24_c01.jpg scan_box=383,1315,622,1370 size=700x161
2026-12-02 08:47:11 UTC  CROP  P25 P25_c01.jpg scan_box=1034,1319,1131,1369 size=700x361
2026-12-02 08:47:11 UTC  CROP  P26 P26_c01.jpg scan_box=228,1418,367,1483 size=700x327
2026-12-02 08:47:11 UTC  CROP  P27 P27_c01.jpg scan_box=889,1421,998,1476 size=700x353
2026-12-02 08:47:11 UTC  CROP  P28 P28_c01.jpg scan_box=229,1541,304,1592 size=700x476
2026-12-02 08:47:12 UTC  CROP  P29 P29_c01.jpg scan_box=306,1538,526,1613 size=700x239
2026-12-02 08:47:12 UTC  CROP  P30 P30_c01.jpg scan_box=994,1528,1131,1593 size=700x332
2026-12-02 08:47:12 UTC  CROP  P31 P31_c01.jpg scan_box=1343,1545,1399,1603 size=676x700
2026-12-02 08:47:12 UTC  CROP  P32 P32_c01.jpg scan_box=1456,1532,1560,1609 size=700x518
2026-12-02 08:47:12 UTC  CROP  P33 P33_c01.jpg scan_box=443,1593,555,1658 size=700x406
2026-12-02 08:47:12 UTC  CROP  P34 P34_c01.jpg scan_box=628,1556,759,1646 size=700x481
2026-12-02 08:47:13 UTC  CROP  P35 P35_c01.jpg scan_box=1363,1592,1470,1664 size=700x471
2026-12-02 08:47:13 UTC  CROP  P36 P36_c01.jpg scan_box=555,1652,721,1718 size=700x278
2026-12-02 08:47:13 UTC  CROP  P37 P37_c01.jpg scan_box=814,1651,1041,1715 size=700x197
2026-12-02 08:47:13 UTC  CROP  P38 P38_c01.jpg scan_box=227,1827,369,1880 size=700x261
2026-12-02 08:47:13 UTC  CROP  P39 P39_c01.jpg scan_box=537,1828,596,1877 size=700x581
2026-12-02 08:47:13 UTC  CROP  P40 P40_c01.jpg scan_box=1090,1885,1194,1935 size=700x337
2026-12-02 08:48:45 UTC  READINGS  places=38 letters=76 seen_sha256=780887d47976165ef56eaa8fc0f6a5f2140a422696a21b5a41d51dafa8674f86
2026-12-02 08:50:03 UTC  CROP  P08 P08_c02.jpg scan_box=982,558,1128,610 size=700x249
2026-12-02 08:50:03 UTC  CROP  P05 P05_c02.jpg scan_box=1334,504,1376,547 size=684x700
2026-12-02 08:50:03 UTC  CROP  X01 X01_c01.jpg scan_box=322,1776,425,1824 size=700x326 on=G06
2026-12-02 08:50:04 UTC  CROP  X02 X02_c01.jpg scan_box=1309,238,1594,291 size=700x130 on=G01
2026-12-02 08:50:04 UTC  CROP  X03 X03_c01.jpg scan_box=230,1090,463,1140 size=700x150 on=G04
2026-12-02 08:53:19 UTC  APPLY  places=38 changed=9 page_sha256=6ebf7c2f322a766e799293e086698e02df88051ba528a4d0d32308e7d33cce88 answers_sha256=786dacf97e8521a1ae576589552b090c16746ddfde338ba8814a675acccb64c0 unknown_commands=0
2026-12-02 08:53:19 UTC  DONE  all conditions hold
2026-12-02 08:55:38 UTC  APPLY  places=38 changed=9 page_sha256=6ebf7c2f322a766e799293e086698e02df88051ba528a4d0d32308e7d33cce88 answers_sha256=6e241b6e9bb6c7a2fb6c0116b01d05818057180868ac21d4ba30a0d4676cd7aa unknown_commands=0
2026-12-02 08:55:38 UTC  DONE  all conditions hold
2026-12-02 08:57:16 UTC  DONE  all conditions hold
```
