# How the run worked: Q57_23_57_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_23_57_123

Page: cote 57, scan 123. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 20 |
| low | 4 |
| medium | 13 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 19 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:36:22 UTC  PLACES  places=37 pictures=7 his=0 placed_by_map=37
2026-12-03 14:39:03 UTC  CROP  P01 P01_c01.jpg scan_box=819,202,1017,305 size=700x364
2026-12-03 14:39:03 UTC  CROP  P02 P02_c01.jpg scan_box=1181,218,1279,287 size=700x493
2026-12-03 14:39:04 UTC  CROP  P03 P03_c01.jpg scan_box=1357,289,1516,368 size=700x348
2026-12-03 14:39:04 UTC  CROP  P04 P04_c01.jpg scan_box=357,433,641,510 size=700x190
2026-12-03 14:39:04 UTC  CROP  P05 P05_c01.jpg scan_box=690,426,848,525 size=700x439
2026-12-03 14:39:04 UTC  CROP  P06 P06_c01.jpg scan_box=1314,386,1663,522 size=700x273
2026-12-03 14:39:04 UTC  CROP  P08 P08_c01.jpg scan_box=595,564,1121,641 size=700x102
2026-12-03 14:39:04 UTC  CROP  P10 P10_c01.jpg scan_box=609,627,827,684 size=700x183
2026-12-03 14:39:05 UTC  CROP  P12 P12_c01.jpg scan_box=1337,602,1439,680 size=700x535
2026-12-03 14:39:05 UTC  CROP  P13 P13_c01.jpg scan_box=313,669,561,776 size=700x302
2026-12-03 14:39:05 UTC  CROP  P14 P14_c01.jpg scan_box=1222,617,1675,796 size=700x277 on=page.jpg
2026-12-03 14:39:05 UTC  CROP  P15 P15_c01.jpg scan_box=354,790,538,886 size=700x365
2026-12-03 14:39:05 UTC  CROP  P16 P16_c01.jpg scan_box=666,809,792,878 size=700x383
2026-12-03 14:39:05 UTC  CROP  P18 P18_c01.jpg scan_box=439,910,579,1013 size=700x515
2026-12-03 14:39:05 UTC  CROP  P19 P19_c01.jpg scan_box=876,899,1153,1020 size=700x306
2026-12-03 14:39:06 UTC  CROP  P21 P21_c01.jpg scan_box=1439,887,1631,1014 size=700x463
2026-12-03 14:39:06 UTC  CROP  P22 P22_c01.jpg scan_box=33,601,378,925 size=700x657 on=G02
2026-12-03 14:39:06 UTC  CROP  P28 P28_c01.jpg scan_box=596,1001,1000,1154 size=700x265
2026-12-03 14:39:06 UTC  CROP  P28 P28_c02.jpg scan_box=1180,1035,1634,1151 size=700x179
2026-12-03 14:39:18 UTC  CROP  P28 P28_c03.jpg scan_box=386,1268,981,1395 size=700x149
2026-12-03 14:39:18 UTC  CROP  P28 P28_c04.jpg scan_box=935,1394,1320,1497 size=700x187
2026-12-03 14:39:18 UTC  CROP  P31 P31_c01.jpg scan_box=897,1529,1219,1662 size=700x289
2026-12-03 14:39:19 UTC  CROP  P33 P33_c01.jpg scan_box=396,1774,696,1874 size=700x233
2026-12-03 14:39:19 UTC  CROP  P37 P37_c01.jpg scan_box=1102,1867,1333,1983 size=700x352
2026-12-03 14:39:19 UTC  CROP  P38 P38_c01.jpg scan_box=1281,1859,1463,1949 size=700x346
2026-12-03 14:39:19 UTC  CROP  P39 P39_c01.jpg scan_box=1437,1866,1639,1982 size=700x402
2026-12-03 14:39:19 UTC  CROP  P40 P40_c01.jpg scan_box=621,1990,987,2086 size=700x184
2026-12-03 14:39:20 UTC  CROP  P41 P41_c01.jpg scan_box=1001,1951,1365,2082 size=700x252
2026-12-03 14:39:20 UTC  CROP  P42 P42_c01.jpg scan_box=1387,1977,1639,2107 size=700x361
2026-12-03 14:39:20 UTC  CROP  P43 P43_c01.jpg scan_box=944,2060,1118,2133 size=700x294
2026-12-03 14:39:20 UTC  CROP  P44 P44_c01.jpg scan_box=50,1612,375,1797 size=700x398
2026-12-03 14:39:20 UTC  CROP  P44 P44_c02.jpg scan_box=11,1725,426,2091 size=700x617 on=page.jpg
2026-12-03 14:42:15 UTC  CROP  P39 P39_c02.jpg scan_box=1227,1876,1648,2041 size=700x274
2026-12-03 14:42:15 UTC  CROP  P28 P28_c05.jpg scan_box=934,1271,1628,1389 size=700x119
2026-12-03 14:43:21 UTC  READINGS  places=37 letters=74 seen_sha256=049f42bfbe4b8a4de851b2afc7b57f5bd909e34d871b97a39a897746333faf9a
2026-12-03 14:45:20 UTC  CROP  P22 P22_c02.jpg scan_box=114,767,184,827 size=700x600 on=G02
2026-12-03 14:45:20 UTC  CROP  P23 P23_c01.jpg scan_box=37,611,107,690 size=620x700 on=G02
2026-12-03 14:45:21 UTC  CROP  P24 P24_c01.jpg scan_box=217,624,283,715 size=508x700 on=G02
2026-12-03 14:45:21 UTC  CROP  P25 P25_c01.jpg scan_box=86,713,148,785 size=603x700 on=G02
2026-12-03 14:45:21 UTC  CROP  P26 P26_c01.jpg scan_box=215,711,289,794 size=624x700 on=G02
2026-12-03 14:45:21 UTC  CROP  P27 P27_c01.jpg scan_box=302,724,371,807 size=582x700 on=G02
2026-12-03 14:45:21 UTC  CROP  X01 X01_c01.jpg scan_box=1377,1871,1519,1938 size=700x330 on=G05
2026-12-03 14:50:15 UTC  APPLY  places=37 changed=15 page_sha256=9b330177e306b6dc08c0be632a0b86ae91061675a74b24f5e943ed62487449c0 answers_sha256=650d1492047fd56c13962f683dded1d38f80045604c73601795c22d88514ee4b unknown_commands=0
2026-12-03 14:50:15 UTC  DONE  all conditions hold
2026-12-03 14:50:51 UTC  DONE  all conditions hold
```
