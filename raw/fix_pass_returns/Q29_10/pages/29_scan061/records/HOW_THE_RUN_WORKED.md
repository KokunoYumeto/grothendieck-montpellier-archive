# How the run worked: Q29_10_29_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_10_29_061

Page: cote 29, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 12:07:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 28 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 19 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:54:16 UTC  PLACES  places=37 pictures=5 his=8 placed_by_map=41
2026-12-03 11:55:55 UTC  CROP  P01 P01_c01.jpg scan_box=249,160,378,238 size=700x423
2026-12-03 11:55:55 UTC  CROP  P01 P01_c02.jpg scan_box=1382,181,1521,248 size=700x337
2026-12-03 11:55:55 UTC  CROP  P04 P04_c01.jpg scan_box=1356,402,1572,487 size=700x275
2026-12-03 11:55:56 UTC  CROP  P06 P06_c01.jpg scan_box=1071,518,1372,592 size=700x172
2026-12-03 11:55:56 UTC  CROP  P08 P08_c01.jpg scan_box=635,583,789,655 size=700x327
2026-12-03 11:55:56 UTC  CROP  P09 P09_c01.jpg scan_box=949,586,1022,646 size=700x575
2026-12-03 11:55:56 UTC  CROP  P10 P10_c01.jpg scan_box=1476,585,1720,658 size=700x209
2026-12-03 11:55:56 UTC  CROP  P12 P12_c01.jpg scan_box=1519,661,1599,718 size=700x499
2026-12-03 11:55:56 UTC  CROP  P13 P13_c01.jpg scan_box=266,728,406,790 size=700x310
2026-12-03 11:55:57 UTC  CROP  P14 P14_c01.jpg scan_box=401,703,797,754 size=700x90
2026-12-03 11:55:57 UTC  CROP  P15 P15_c01.jpg scan_box=406,742,804,797 size=700x97
2026-12-03 11:55:57 UTC  CROP  P16 P16_c01.jpg scan_box=1376,725,1590,791 size=700x216
2026-12-03 11:55:57 UTC  CROP  P17 P17_c01.jpg scan_box=1084,939,1427,994 size=700x112
2026-12-03 11:55:57 UTC  CROP  P18 P18_c01.jpg scan_box=383,995,777,1082 size=700x155
2026-12-03 11:55:57 UTC  CROP  P19 P19_c01.jpg scan_box=611,1169,881,1253 size=700x218
2026-12-03 11:55:57 UTC  CROP  P21 P21_c01.jpg scan_box=759,1230,1063,1343 size=700x260
2026-12-03 11:55:58 UTC  CROP  P21 P21_c02.jpg scan_box=1001,1188,1269,1321 size=700x347
2026-12-03 11:57:08 UTC  CROP  P23 P23_c01.jpg scan_box=969,1344,1191,1408 size=700x202
2026-12-03 11:57:08 UTC  CROP  P24 P24_c01.jpg scan_box=631,1413,1068,1516 size=700x165
2026-12-03 11:57:09 UTC  CROP  P24 P24_c02.jpg scan_box=930,1414,1067,1485 size=700x363
2026-12-03 11:57:09 UTC  CROP  P26 P26_c01.jpg scan_box=1056,1506,1396,1577 size=700x146
2026-12-03 11:57:09 UTC  CROP  P27 P27_c01.jpg scan_box=333,1593,430,1663 size=700x505
2026-12-03 11:57:09 UTC  CROP  P28 P28_c01.jpg scan_box=625,1667,1057,1741 size=700x120
2026-12-03 11:57:09 UTC  CROP  P29 P29_c01.jpg scan_box=770,1729,929,1821 size=700x405
2026-12-03 11:57:09 UTC  CROP  P30 P30_c01.jpg scan_box=1152,1729,1519,1806 size=700x147
2026-12-03 11:57:09 UTC  CROP  P32 P32_c01.jpg scan_box=672,1937,1047,2017 size=700x149
2026-12-03 11:57:10 UTC  CROP  P33 P33_c01.jpg scan_box=1204,1930,1539,2009 size=700x165
2026-12-03 11:57:10 UTC  CROP  P35 P35_c01.jpg scan_box=717,2030,835,2094 size=700x380
2026-12-03 11:57:10 UTC  CROP  P36 P36_c01.jpg scan_box=924,2022,1121,2097 size=700x266
2026-12-03 11:57:10 UTC  CROP  P37 P37_c01.jpg scan_box=1124,2000,1509,2081 size=700x147
2026-12-03 11:57:10 UTC  CROP  P38 P38_c01.jpg scan_box=352,2105,441,2162 size=700x448
2026-12-03 11:57:10 UTC  CROP  P39 P39_c01.jpg scan_box=925,2069,1224,2155 size=700x201
2026-12-03 11:57:10 UTC  CROP  P40 P40_c01.jpg scan_box=1560,2059,1716,2134 size=700x337
2026-12-03 11:57:10 UTC  CROP  P41 P41_c01.jpg scan_box=731,2144,1027,2215 size=700x168
2026-12-03 11:58:31 UTC  CROP  P03 P03_c01.jpg scan_box=265,421,382,502 size=700x485
2026-12-03 11:58:31 UTC  CROP  P14 P14_c02.jpg scan_box=636,701,800,750 size=700x209
2026-12-03 11:58:31 UTC  CROP  P15 P15_c02.jpg scan_box=787,730,1381,791 size=700x72
2026-12-03 11:58:32 UTC  CROP  P19 P19_c02.jpg scan_box=663,1197,734,1245 size=700x473
2026-12-03 11:58:32 UTC  CROP  P24 P24_c03.jpg scan_box=790,1428,936,1515 size=700x417
2026-12-03 11:58:32 UTC  CROP  P20 P20_c01.jpg scan_box=290,1274,361,1336 size=700x611
2026-12-03 11:58:32 UTC  CROP  P16 P16_c02.jpg scan_box=1331,729,1572,788 size=700x171
2026-12-03 12:00:07 UTC  READINGS  places=37 letters=74 seen_sha256=9f75da75ecb921ae5c06b45afc5786b3799bbf59a78f482acbda1ba7dcf4c234
2026-12-03 12:04:08 UTC  CROP  X01 X01_c01.jpg scan_box=817,728,1149,803 size=700x158 on=G02
2026-12-03 12:07:00 UTC  APPLY  places=37 changed=15 page_sha256=b168a3e74d2824019743f58f7fe166115826e0541a75c6fd0101de22e8d27a6c answers_sha256=9b298203494eb42cc107059f95b6e10f6f24e80dbbc68741fc2065ce2fe6591a unknown_commands=0
2026-12-03 12:07:00 UTC  DONE  all conditions hold
```
