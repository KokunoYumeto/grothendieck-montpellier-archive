# How the run worked: Q57_41_57_310

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_41_57_310

Page: cote 57, scan 310. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 41 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

41 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 13 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| SKELETON | 8 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 26 |
| low | 10 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| changed, without a close-up | 1 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: P43 (none (G08 x1.00)).

## The log

```
2026-12-03 12:17:02 UTC  PLACES  places=41 pictures=9 his=0 placed_by_map=44
2026-12-03 12:19:39 UTC  CROP  P02 P02_c01.jpg scan_box=1004,52,1366,126 size=700x143
2026-12-03 12:19:39 UTC  CROP  P04 P04_c01.jpg scan_box=643,148,1203,209 size=700x76
2026-12-03 12:19:40 UTC  CROP  P06 P06_c01.jpg scan_box=329,214,478,284 size=700x329
2026-12-03 12:19:40 UTC  CROP  P07 P07_c01.jpg scan_box=232,282,297,332 size=700x538
2026-12-03 12:19:40 UTC  CROP  P08 P08_c01.jpg scan_box=219,312,662,368 size=700x88
2026-12-03 12:19:40 UTC  CROP  P09 P09_c01.jpg scan_box=212,352,426,408 size=700x183
2026-12-03 12:19:40 UTC  CROP  P10 P10_c01.jpg scan_box=636,316,974,410 size=700x195
2026-12-03 12:19:40 UTC  CROP  P11 P11_c01.jpg scan_box=956,292,1227,361 size=700x178
2026-12-03 12:19:41 UTC  CROP  P12 P12_c01.jpg scan_box=373,538,571,610 size=700x255
2026-12-03 12:19:41 UTC  CROP  P14 P14_c01.jpg scan_box=801,544,918,603 size=700x353
2026-12-03 12:19:41 UTC  CROP  P15 P15_c01.jpg scan_box=485,599,663,663 size=700x252
2026-12-03 12:19:41 UTC  CROP  P19 P19_c01.jpg scan_box=402,793,597,868 size=700x269
2026-12-03 12:19:41 UTC  CROP  P20 P20_c01.jpg scan_box=590,786,887,848 size=700x146
2026-12-03 12:19:41 UTC  CROP  P22 P22_c01.jpg scan_box=660,842,833,910 size=700x275
2026-12-03 12:19:42 UTC  CROP  P23 P23_c01.jpg scan_box=410,978,485,1029 size=700x476
2026-12-03 12:19:42 UTC  CROP  P24 P24_c01.jpg scan_box=603,956,990,1029 size=700x132
2026-12-03 12:19:42 UTC  CROP  P25 P25_c01.jpg scan_box=169,1067,241,1135 size=700x661
2026-12-03 12:19:42 UTC  CROP  P26 P26_c01.jpg scan_box=904,1024,1036,1087 size=700x334
2026-12-03 12:19:42 UTC  CROP  P27 P27_c01.jpg scan_box=831,1084,1123,1158 size=700x177
2026-12-03 12:19:43 UTC  CROP  P28 P28_c01.jpg scan_box=650,1253,878,1346 size=700x286
2026-12-03 12:19:43 UTC  CROP  P30 P30_c01.jpg scan_box=392,1379,572,1426 size=700x183
2026-12-03 12:19:43 UTC  CROP  P31 P31_c01.jpg scan_box=1332,1336,1676,1401 size=700x132
2026-12-03 12:19:43 UTC  CROP  P31 P31_c02.jpg scan_box=442,1419,848,1482 size=700x109
2026-12-03 12:19:43 UTC  CROP  P32 P32_c01.jpg scan_box=839,1399,953,1460 size=700x375
2026-12-03 12:19:43 UTC  CROP  P33 P33_c01.jpg scan_box=388,1485,544,1566 size=700x363 on=G05
2026-12-03 12:19:43 UTC  CROP  P33 P33_c02.jpg scan_box=772,1454,1040,1531 size=700x201 on=G05
2026-12-03 12:19:44 UTC  CROP  P33 P33_c03.jpg scan_box=1012,1498,1637,1637 size=700x156 on=G05
2026-12-03 12:19:44 UTC  CROP  P34 P34_c01.jpg scan_box=198,1556,368,1623 size=700x276
2026-12-03 12:19:44 UTC  CROP  P36 P36_c01.jpg scan_box=240,1641,678,1723 size=700x131
2026-12-03 12:19:44 UTC  CROP  P38 P38_c01.jpg scan_box=1003,1722,1599,1851 size=700x152
2026-12-03 12:19:44 UTC  CROP  P40 P40_c01.jpg scan_box=393,1907,528,1978 size=700x368
2026-12-03 12:19:44 UTC  CROP  P44 P44_c01.jpg scan_box=371,1979,965,2060 size=700x95
2026-12-03 12:19:45 UTC  CROP  P44 P44_c02.jpg scan_box=839,2032,1235,2117 size=700x150
2026-12-03 12:19:45 UTC  CROP  P45 P45_c01.jpg scan_box=621,115,1273,172 size=700x61 on=G01
2026-12-03 12:19:45 UTC  CROP  P46 P46_c01.jpg scan_box=1281,132,1653,375 size=700x457
2026-12-03 12:19:45 UTC  CROP  P47 P47_c01.jpg scan_box=238,384,411,475 size=700x368 on=G02
2026-12-03 12:19:45 UTC  CROP  P48 P48_c01.jpg scan_box=935,360,1504,680 size=700x394
2026-12-03 12:19:45 UTC  CROP  P48 P48_c02.jpg scan_box=956,662,1551,950 size=700x339
2026-12-03 12:19:46 UTC  CROP  P49 P49_c01.jpg scan_box=156,587,407,719 size=700x368 on=G02
2026-12-03 12:19:46 UTC  CROP  P51 P51_c01.jpg scan_box=1297,1062,1669,1336 size=700x516 on=G04
2026-12-03 12:19:46 UTC  CROP  P52 P52_c01.jpg scan_box=1287,1297,1677,1413 size=700x208 on=G04
2026-12-03 12:19:46 UTC  CROP  P55 P55_c01.jpg scan_box=1024,1731,1615,1844 size=700x134 on=G07
2026-12-03 12:19:46 UTC  CROP  P56 P56_c01.jpg scan_box=1282,1962,1610,2045 size=700x177 on=G08
2026-12-03 12:19:46 UTC  CROP  P57 P57_c01.jpg scan_box=1320,2033,1675,2125 size=700x181 on=G08
2026-12-03 12:21:23 UTC  CROP  X01 X01_c01.jpg scan_box=978,275,1138,344 size=700x302 on=G01
2026-12-03 12:22:21 UTC  READINGS  places=41 letters=81 seen_sha256=ec9606eedd7737381af723d5e3a67f12ebf2c476e69448fb5c30231516d48950
2026-12-03 12:24:42 UTC  CROP  X02 X02_c01.jpg scan_box=1028,1806,1583,1870 size=700x81 on=G07
2026-12-03 12:32:08 UTC  APPLY  places=41 changed=26 page_sha256=5192497088ab083c1df8404f566add3706e7ee697d84485238da16386fe90d47 answers_sha256=79b09c396332e21824ee4048f4473b5b9c7c285ac142e3dbf22f6de0b9996e05 unknown_commands=0
2026-12-03 12:32:08 UTC  DONE  all conditions hold
2026-12-03 12:32:36 UTC  DONE  all conditions hold
```
