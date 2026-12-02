# How the run worked: Q131_01_131_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_01_131_009

Page: cote 131, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 10 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:35 UTC  PLACES  places=29 pictures=7 his=0 placed_by_map=40
2026-12-02 08:47:11 UTC  CROP  P01 P01_c01.jpg scan_box=418,79,596,152 size=700x287
2026-12-02 08:47:11 UTC  CROP  P03 P03_c01.jpg scan_box=808,126,1337,247 size=700x160
2026-12-02 08:47:11 UTC  CROP  P04 P04_c01.jpg scan_box=881,198,1299,266 size=700x114
2026-12-02 08:47:11 UTC  CROP  P05 P05_c01.jpg scan_box=350,276,583,361 size=700x255
2026-12-02 08:47:11 UTC  CROP  P07 P07_c01.jpg scan_box=1311,261,1403,338 size=700x586
2026-12-02 08:47:11 UTC  CROP  P09 P09_c01.jpg scan_box=591,366,659,437 size=670x700
2026-12-02 08:47:12 UTC  CROP  P12 P12_c01.jpg scan_box=344,424,612,508 size=700x219
2026-12-02 08:47:12 UTC  CROP  P14 P14_c01.jpg scan_box=1062,426,1165,496 size=700x476
2026-12-02 08:47:12 UTC  CROP  P15 P15_c01.jpg scan_box=1055,427,1310,502 size=700x206
2026-12-02 08:47:12 UTC  CROP  P16 P16_c01.jpg scan_box=1349,426,1617,512 size=700x225
2026-12-02 08:47:12 UTC  CROP  P17 P17_c01.jpg scan_box=980,505,1057,596 size=592x700
2026-12-02 08:47:12 UTC  CROP  P18 P18_c01.jpg scan_box=1064,490,1377,573 size=700x186
2026-12-02 08:47:12 UTC  CROP  P19 P19_c01.jpg scan_box=1330,568,1631,647 size=700x184
2026-12-02 08:47:13 UTC  CROP  P20 P20_c01.jpg scan_box=1315,648,1399,714 size=700x550
2026-12-02 08:47:13 UTC  CROP  P21 P21_c01.jpg scan_box=504,717,701,793 size=700x270
2026-12-02 08:47:13 UTC  CROP  P21 P21_c02.jpg scan_box=699,712,887,792 size=700x298
2026-12-02 08:48:16 UTC  CROP  P22 P22_c01.jpg scan_box=125,900,666,989 size=700x115
2026-12-02 08:48:16 UTC  CROP  P23 P23_c01.jpg scan_box=1040,982,1399,1146 size=700x320
2026-12-02 08:48:16 UTC  CROP  P24 P24_c01.jpg scan_box=362,1336,558,1410 size=700x264
2026-12-02 08:48:16 UTC  CROP  P25 P25_c01.jpg scan_box=289,1404,479,1478 size=700x273 on=G05
2026-12-02 08:48:17 UTC  CROP  P27 P27_c01.jpg scan_box=1009,1415,1446,1592 size=700x284
2026-12-02 08:48:17 UTC  CROP  P27 P27_c02.jpg scan_box=1392,1404,1658,1511 size=700x282
2026-12-02 08:48:17 UTC  CROP  P29 P29_c01.jpg scan_box=1418,1494,1647,1584 size=700x275
2026-12-02 08:48:17 UTC  CROP  P30 P30_c01.jpg scan_box=425,1577,528,1675 size=700x666
2026-12-02 08:48:17 UTC  CROP  P31 P31_c01.jpg scan_box=1117,1595,1197,1682 size=644x700
2026-12-02 08:48:17 UTC  CROP  P32 P32_c01.jpg scan_box=1283,1569,1462,1681 size=700x438
2026-12-02 08:48:17 UTC  CROP  P34 P34_c01.jpg scan_box=1216,1746,1300,1824 size=700x650
2026-12-02 08:48:18 UTC  CROP  P35 P35_c01.jpg scan_box=1431,1718,1599,1818 size=700x417
2026-12-02 08:48:18 UTC  CROP  P37 P37_c01.jpg scan_box=972,1842,1146,1921 size=700x318
2026-12-02 08:48:18 UTC  CROP  P40 P40_c01.jpg scan_box=1330,2028,1447,2105 size=700x461
2026-12-02 08:48:18 UTC  CROP  P42 P42_c01.jpg scan_box=45,1262,269,1454 size=700x600
2026-12-02 08:48:18 UTC  CROP  P41 P41_c01.jpg scan_box=980,1266,1514,1320 size=700x71 on=G04
2026-12-02 08:49:52 UTC  READINGS  places=29 letters=57 seen_sha256=b99773e016c13402cd35badb8505ec5414c5b5380101161faa7d38696c1fd302
2026-12-02 08:52:46 UTC  CROP  P20 P20_c02.jpg scan_box=1223,652,1383,728 size=700x332
2026-12-02 08:52:46 UTC  CROP  P40 P40_c02.jpg scan_box=400,1772,531,1865 size=700x497 on=G05
2026-12-02 08:52:46 UTC  CROP  X01 X01_c01.jpg scan_box=1205,1263,1516,1326 size=700x142 on=G04
2026-12-02 08:55:11 UTC  CROP  X02 X02_c01.jpg scan_box=714,1217,913,1320 size=700x362 on=G04
2026-12-02 08:58:00 UTC  APPLY  places=29 changed=19 page_sha256=eadc625049e1f04a6eea94db8477016f02779a88d00ab5c2b020cee04621f6a5 answers_sha256=7f9c1cdb703557efe3c5ff184017db089c772b85cee2c55ae5eba7a7bcf74d83 unknown_commands=0
2026-12-02 08:58:00 UTC  DONE  all conditions hold
2026-12-02 09:00:20 UTC  APPLY  places=29 changed=19 page_sha256=eadc625049e1f04a6eea94db8477016f02779a88d00ab5c2b020cee04621f6a5 answers_sha256=cd4443864158c85c373a92ef5ef70383fd9214fb3901c5f11a3394279784bfb1 unknown_commands=0
2026-12-02 09:00:20 UTC  DONE  all conditions hold
2026-12-02 09:02:35 UTC  DONE  all conditions hold
2026-12-02 09:05:02 UTC  DONE  all conditions hold
```
