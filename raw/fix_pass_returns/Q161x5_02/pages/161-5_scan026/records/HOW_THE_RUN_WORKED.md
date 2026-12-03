# How the run worked: Q161x5_02_161-5_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_02_161-5_026

Page: cote 161-5, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 08:45:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 41 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

41 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 7 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 7 |
| SKELETON | 4 |
| STROKE | 24 |

| confidence | places |
|---|---|
| high | 25 |
| low | 7 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 22 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:36:56 UTC  PLACES  places=41 pictures=6 his=0 placed_by_map=49
2026-12-03 08:37:59 UTC  CROP  P05 P05_c01.jpg scan_box=1423,282,1704,347 size=700x162
2026-12-03 08:37:59 UTC  CROP  P06 P06_c01.jpg scan_box=221,374,281,432 size=700x677
2026-12-03 08:37:59 UTC  CROP  P09 P09_c01.jpg scan_box=652,496,1115,612 size=700x175
2026-12-03 08:37:59 UTC  CROP  P10 P10_c01.jpg scan_box=538,581,701,713 size=700x567
2026-12-03 08:38:00 UTC  CROP  P11 P11_c01.jpg scan_box=753,634,857,726 size=700x619
2026-12-03 08:38:00 UTC  CROP  P12 P12_c01.jpg scan_box=1389,596,1662,726 size=700x333
2026-12-03 08:38:00 UTC  CROP  P13 P13_c01.jpg scan_box=860,678,1047,751 size=700x273
2026-12-03 08:38:00 UTC  CROP  P14 P14_c01.jpg scan_box=1166,667,1273,755 size=700x576
2026-12-03 08:38:00 UTC  CROP  P15 P15_c01.jpg scan_box=1346,688,1468,765 size=700x442
2026-12-03 08:38:01 UTC  CROP  P16 P16_c01.jpg scan_box=635,754,867,866 size=700x338
2026-12-03 08:38:01 UTC  CROP  P16 P16_c02.jpg scan_box=864,707,1216,853 size=700x290
2026-12-03 08:38:01 UTC  CROP  P17 P17_c01.jpg scan_box=1235,735,1500,816 size=700x214
2026-12-03 08:38:01 UTC  CROP  P18 P18_c01.jpg scan_box=1545,732,1690,817 size=700x410
2026-12-03 08:38:01 UTC  CROP  P19 P19_c01.jpg scan_box=822,716,1212,835 size=700x214
2026-12-03 08:38:01 UTC  CROP  P20 P20_c01.jpg scan_box=946,890,1264,972 size=700x181 on=G03
2026-12-03 08:38:01 UTC  CROP  P21 P21_c01.jpg scan_box=165,927,440,1062 size=700x344
2026-12-03 08:38:02 UTC  CROP  P22 P22_c01.jpg scan_box=652,969,1326,1066 size=700x101
2026-12-03 08:38:02 UTC  CROP  P22 P22_c02.jpg scan_box=1371,965,1600,1074 size=700x333
2026-12-03 08:38:02 UTC  CROP  P23 P23_c01.jpg scan_box=354,1079,581,1156 size=700x237
2026-12-03 08:38:02 UTC  CROP  P24 P24_c01.jpg scan_box=686,1045,1005,1161 size=700x255
2026-12-03 08:38:02 UTC  CROP  P26 P26_c01.jpg scan_box=1168,1076,1284,1141 size=700x392
2026-12-03 08:38:02 UTC  CROP  P29 P29_c01.jpg scan_box=657,1236,812,1356 size=700x542
2026-12-03 08:38:03 UTC  CROP  P30 P30_c01.jpg scan_box=820,1228,964,1354 size=700x612
2026-12-03 08:38:49 UTC  CROP  P18 P18_c02.jpg scan_box=1556,770,1678,862 size=700x528
2026-12-03 08:38:49 UTC  CROP  P19 P19_c02.jpg scan_box=813,842,1366,901 size=700x75
2026-12-03 08:38:49 UTC  CROP  P19 P19_c03.jpg scan_box=1313,822,1692,962 size=700x259
2026-12-03 08:38:49 UTC  CROP  P22 P22_c03.jpg scan_box=878,983,990,1068 size=700x531
2026-12-03 08:38:49 UTC  CROP  P31 P31_c01.jpg scan_box=277,1405,485,1465 size=700x202
2026-12-03 08:38:49 UTC  CROP  P34 P34_c01.jpg scan_box=715,1457,1053,1576 size=700x246
2026-12-03 08:38:49 UTC  CROP  P36 P36_c01.jpg scan_box=833,1566,969,1639 size=700x376 on=G05
2026-12-03 08:38:50 UTC  CROP  P37 P37_c01.jpg scan_box=1228,1571,1360,1654 size=700x440 on=G05
2026-12-03 08:38:50 UTC  CROP  P38 P38_c01.jpg scan_box=158,1682,216,1750 size=597x700
2026-12-03 08:38:50 UTC  CROP  P39 P39_c01.jpg scan_box=375,1723,636,1859 size=700x365
2026-12-03 08:38:50 UTC  CROP  P42 P42_c01.jpg scan_box=289,1876,854,1940 size=700x79
2026-12-03 08:38:50 UTC  CROP  P43 P43_c01.jpg scan_box=997,1871,1119,1919 size=700x275
2026-12-03 08:38:50 UTC  CROP  P45 P45_c01.jpg scan_box=1477,1856,1669,1935 size=700x288
2026-12-03 08:38:50 UTC  CROP  P48 P48_c01.jpg scan_box=953,1931,1050,2000 size=700x498
2026-12-03 08:38:50 UTC  CROP  P49 P49_c01.jpg scan_box=284,1990,694,2066 size=700x130
2026-12-03 08:38:51 UTC  CROP  P49 P49_c02.jpg scan_box=658,1982,961,2067 size=700x196
2026-12-03 08:38:51 UTC  CROP  P51 P51_c01.jpg scan_box=1387,1989,1650,2100 size=700x295
2026-12-03 08:38:51 UTC  CROP  P53 P53_c01.jpg scan_box=282,2053,512,2127 size=700x225
2026-12-03 08:38:51 UTC  CROP  P55 P55_c01.jpg scan_box=68,559,218,661 size=700x476 on=G02
2026-12-03 08:38:51 UTC  CROP  P56 P56_c01.jpg scan_box=1062,843,1690,941 size=700x109 on=G02
2026-12-03 08:38:51 UTC  CROP  P57 P57_c01.jpg scan_box=1209,1156,1693,1345 size=700x273 on=G03
2026-12-03 08:38:51 UTC  CROP  P58 P58_c01.jpg scan_box=1209,1320,1694,1507 size=700x270 on=G03
2026-12-03 08:40:24 UTC  READINGS  places=41 letters=79 seen_sha256=b0879a553bbc5feca2e3341e53f9d161b4cccd8aebb782fcdcd94aec45711e75
2026-12-03 08:42:25 UTC  CROP  P39 P39_c02.jpg scan_box=868,1744,1471,1807 size=700x73
2026-12-03 08:42:25 UTC  CROP  P56 P56_c02.jpg scan_box=251,1069,334,1128 size=700x498 on=G03
2026-12-03 08:42:25 UTC  CROP  P58 P58_c02.jpg scan_box=155,1692,220,1745 size=700x571 on=G05
2026-12-03 08:42:26 UTC  CROP  X01 X01_c01.jpg scan_box=1192,1971,1420,2060 size=700x273 on=G06
2026-12-03 08:42:26 UTC  CROP  X02 X02_c01.jpg scan_box=1195,1974,1496,2065 size=700x212 on=G06
2026-12-03 08:45:08 UTC  APPLY  places=41 changed=18 page_sha256=fb3da6b4d6047dd409175aac7397380cd6b50006293e4bc9959a204ba3cd32f3 answers_sha256=3313aba1afdb8ffaa3cf6453f2db610ace9dbd7fd05d1156bc07a4c0c6a54a95 unknown_commands=0
2026-12-03 08:45:09 UTC  DONE  all conditions hold
```
