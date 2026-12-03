# How the run worked: Q156x6_02_156-6_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_02_156-6_041

Page: cote 156-6, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 12:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 22 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:59:44 UTC  PLACES  places=22 pictures=5 his=22 placed_by_map=37
2026-12-03 12:01:41 UTC  CROP  P03 P03_c01.jpg scan_box=1586,112,1653,183 size=661x700
2026-12-03 12:01:41 UTC  CROP  P05 P05_c01.jpg scan_box=858,415,1008,487 size=700x336
2026-12-03 12:01:41 UTC  CROP  P05 P05_c02.jpg scan_box=1483,426,1619,498 size=700x371
2026-12-03 12:01:42 UTC  CROP  P13 P13_c01.jpg scan_box=1203,802,1624,910 size=700x180
2026-12-03 12:01:42 UTC  CROP  P14 P14_c01.jpg scan_box=374,920,636,1042 size=700x326
2026-12-03 12:01:42 UTC  CROP  P15 P15_c01.jpg scan_box=658,925,1001,1030 size=700x214
2026-12-03 12:01:42 UTC  CROP  P18 P18_c01.jpg scan_box=739,1179,1000,1282 size=700x276
2026-12-03 12:01:42 UTC  CROP  P19 P19_c01.jpg scan_box=295,1324,526,1409 size=700x258
2026-12-03 12:01:42 UTC  CROP  P20 P20_c01.jpg scan_box=774,1377,893,1440 size=700x371
2026-12-03 12:01:42 UTC  CROP  P21 P21_c01.jpg scan_box=386,1477,723,1537 size=700x125 on=G03
2026-12-03 12:01:43 UTC  CROP  P22 P22_c01.jpg scan_box=236,1496,698,1566 size=700x106
2026-12-03 12:01:43 UTC  CROP  P23 P23_c01.jpg scan_box=781,1439,858,1506 size=700x609
2026-12-03 12:01:43 UTC  CROP  P25 P25_c01.jpg scan_box=1217,1365,1521,1513 size=700x341
2026-12-03 12:01:43 UTC  CROP  P26 P26_c01.jpg scan_box=295,1604,573,1705 size=700x254
2026-12-03 12:01:43 UTC  CROP  P27 P27_c01.jpg scan_box=1162,1541,1411,1615 size=700x208
2026-12-03 12:01:43 UTC  CROP  P29 P29_c01.jpg scan_box=1121,1731,1374,1836 size=700x291
2026-12-03 12:01:43 UTC  CROP  P31 P31_c01.jpg scan_box=773,1818,1057,1909 size=700x224
2026-12-03 12:01:44 UTC  CROP  P32 P32_c01.jpg scan_box=295,1928,438,2019 size=700x445
2026-12-03 12:01:44 UTC  CROP  P33 P33_c01.jpg scan_box=941,1966,1036,2045 size=700x582
2026-12-03 12:01:44 UTC  CROP  P35 P35_c01.jpg scan_box=1174,2039,1342,2110 size=700x296
2026-12-03 12:01:44 UTC  CROP  P36 P36_c01.jpg scan_box=1400,2016,1642,2112 size=700x278
2026-12-03 12:01:44 UTC  CROP  P38 P38_c01.jpg scan_box=20,966,322,1444 size=442x700 on=G02
2026-12-03 12:01:44 UTC  CROP  P39 P39_c01.jpg scan_box=11,1330,417,1615 size=700x491 on=G02
2026-12-03 12:01:45 UTC  CROP  P39 P39_c02.jpg scan_box=9,1376,404,1958 size=475x700 on=G03
2026-12-03 12:04:02 UTC  CROP  P21 P21_c02.jpg scan_box=253,1475,517,1539 size=700x170 on=G03
2026-12-03 12:04:40 UTC  READINGS  places=22 letters=41 seen_sha256=3c54e2d0db05d0008ab43a9384dfd81ca968f8a1199fc0fa2c6770db7dfad5fd
2026-12-03 12:07:12 UTC  CROP  X01 X01_c01.jpg scan_box=1539,1433,1645,1486 size=700x350 on=G03
2026-12-03 12:08:34 UTC  APPLY  places=22 changed=11 page_sha256=34522482f929c9338ab6776facfe97dc18bd635b1bf00e8a55804e3bffb31e3f answers_sha256=be8099267dd923635bd977ffe96efc971fa4c5a24dcfe5379fd823090fa27aee unknown_commands=0
2026-12-03 12:08:34 UTC  DONE  all conditions hold
```
