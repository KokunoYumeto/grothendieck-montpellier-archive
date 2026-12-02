# How the run worked: Q161x2_04_161-2_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_04_161-2_072

Page: cote 161-2, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 25 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:41 UTC  PLACES  places=34 pictures=8 his=0 placed_by_map=44
2026-12-02 08:23:44 UTC  CROP  P01 P01_c01.jpg scan_box=1259,180,1605,245 size=700x132
2026-12-02 08:23:44 UTC  CROP  P03 P03_c01.jpg scan_box=169,305,335,369 size=700x270
2026-12-02 08:23:44 UTC  CROP  P04 P04_c01.jpg scan_box=362,310,831,380 size=700x104
2026-12-02 08:23:44 UTC  CROP  P05 P05_c01.jpg scan_box=845,285,946,372 size=700x603
2026-12-02 08:23:45 UTC  CROP  P06 P06_c01.jpg scan_box=175,360,337,448 size=700x380
2026-12-02 08:23:45 UTC  CROP  P07 P07_c01.jpg scan_box=827,363,988,439 size=700x330
2026-12-02 08:23:45 UTC  CROP  P08 P08_c01.jpg scan_box=597,531,884,582 size=700x124
2026-12-02 08:23:45 UTC  CROP  P10 P10_c01.jpg scan_box=700,563,1107,618 size=700x95
2026-12-02 08:23:45 UTC  CROP  P10 P10_c02.jpg scan_box=1055,559,1383,617 size=700x124
2026-12-02 08:23:45 UTC  CROP  P12 P12_c01.jpg scan_box=1136,607,1361,673 size=700x205
2026-12-02 08:23:45 UTC  CROP  P13 P13_c01.jpg scan_box=180,658,311,720 size=700x331
2026-12-02 08:23:46 UTC  CROP  P17 P17_c01.jpg scan_box=765,725,1007,791 size=700x191
2026-12-02 08:23:46 UTC  CROP  P18 P18_c01.jpg scan_box=1316,696,1704,774 size=700x141
2026-12-02 08:23:46 UTC  CROP  P20 P20_c01.jpg scan_box=765,791,1018,862 size=700x196
2026-12-02 08:23:46 UTC  CROP  P21 P21_c01.jpg scan_box=1379,792,1510,861 size=700x369
2026-12-02 08:23:46 UTC  CROP  P22 P22_c01.jpg scan_box=186,851,318,926 size=700x398
2026-12-02 08:23:46 UTC  CROP  P23 P23_c01.jpg scan_box=515,991,667,1062 size=700x327
2026-12-02 08:23:47 UTC  CROP  P24 P24_c01.jpg scan_box=669,1008,797,1060 size=700x284
2026-12-02 08:24:30 UTC  CROP  P25 P25_c01.jpg scan_box=396,1067,636,1120 size=700x155
2026-12-02 08:24:30 UTC  CROP  P26 P26_c01.jpg scan_box=721,1064,823,1122 size=700x398
2026-12-02 08:24:31 UTC  CROP  P27 P27_c01.jpg scan_box=672,1113,842,1187 size=700x305
2026-12-02 08:24:31 UTC  CROP  P29 P29_c01.jpg scan_box=464,1203,855,1289 size=700x154
2026-12-02 08:24:31 UTC  CROP  P30 P30_c01.jpg scan_box=222,1339,278,1403 size=612x700
2026-12-02 08:24:31 UTC  CROP  P31 P31_c01.jpg scan_box=301,1336,472,1412 size=700x311
2026-12-02 08:24:31 UTC  CROP  P32 P32_c01.jpg scan_box=1048,1339,1232,1410 size=700x270
2026-12-02 08:24:31 UTC  CROP  P33 P33_c01.jpg scan_box=1480,1407,1634,1479 size=700x327
2026-12-02 08:24:31 UTC  CROP  P34 P34_c01.jpg scan_box=409,1480,911,1549 size=700x96
2026-12-02 08:24:32 UTC  CROP  P35 P35_c01.jpg scan_box=1047,1464,1297,1540 size=700x213
2026-12-02 08:24:32 UTC  CROP  P36 P36_c01.jpg scan_box=240,1615,419,1676 size=700x239
2026-12-02 08:24:32 UTC  CROP  P38 P38_c01.jpg scan_box=308,1749,539,1822 size=700x221
2026-12-02 08:24:32 UTC  CROP  P39 P39_c01.jpg scan_box=1072,1743,1650,1832 size=700x108
2026-12-02 08:24:32 UTC  CROP  P40 P40_c01.jpg scan_box=248,1805,361,1879 size=700x458
2026-12-02 08:24:32 UTC  CROP  P41 P41_c01.jpg scan_box=640,1805,693,1876 size=523x700
2026-12-02 08:24:32 UTC  CROP  P43 P43_c01.jpg scan_box=467,2093,551,2155 size=700x517
2026-12-02 08:24:33 UTC  CROP  P45 P45_c01.jpg scan_box=1396,27,1713,195 size=700x371
2026-12-02 08:26:08 UTC  READINGS  places=34 letters=68 seen_sha256=48d139d776747ebea99d538c4ae3ab82bcefb5876bab428703544d9cc199ac01
2026-12-02 08:28:07 UTC  CROP  P32 P32_c02.jpg scan_box=1048,1336,1390,1415 size=700x162
2026-12-02 08:28:07 UTC  CROP  P45 P45_c02.jpg scan_box=1500,117,1709,194 size=700x258
2026-12-02 08:29:41 UTC  CROP  X01 X01_c01.jpg scan_box=1174,1342,1383,1409 size=700x224 on=G05
2026-12-02 08:29:41 UTC  CROP  X02 X02_c01.jpg scan_box=1064,644,1298,726 size=700x245 on=G02
2026-12-02 08:32:04 UTC  APPLY  places=34 changed=11 page_sha256=2540650e42858ed0926e893ff80b3a0ca0893569df7f2c8016c4e80986b77862 answers_sha256=8ad151fb9ebd4bbcd867c88c2f33bdf1d09cad4dd97b2fb874189454e6131b0d unknown_commands=0
2026-12-02 08:32:04 UTC  DONE  all conditions hold
2026-12-02 08:55:05 UTC  DONE  all conditions hold
```
