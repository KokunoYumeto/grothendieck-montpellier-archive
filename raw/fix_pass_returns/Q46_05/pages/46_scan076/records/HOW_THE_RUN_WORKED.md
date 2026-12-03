# How the run worked: Q46_05_46_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_05_46_076

Page: cote 46, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 14:21:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:14:33 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=35
2026-12-03 14:15:51 UTC  CROP  P06 P06_c01.jpg scan_box=913,343,982,397 size=700x548
2026-12-03 14:15:52 UTC  CROP  P07 P07_c01.jpg scan_box=1153,302,1442,417 size=700x279
2026-12-03 14:15:52 UTC  CROP  P09 P09_c01.jpg scan_box=276,410,518,492 size=700x237
2026-12-03 14:15:52 UTC  CROP  P12 P12_c01.jpg scan_box=491,502,718,587 size=700x262
2026-12-03 14:15:52 UTC  CROP  P12 P12_c02.jpg scan_box=743,498,940,584 size=700x306
2026-12-03 14:15:52 UTC  CROP  P13 P13_c01.jpg scan_box=417,584,804,685 size=700x183
2026-12-03 14:15:52 UTC  CROP  P14 P14_c01.jpg scan_box=1153,572,1503,673 size=700x202
2026-12-03 14:15:53 UTC  CROP  P15 P15_c01.jpg scan_box=486,713,908,792 size=700x131
2026-12-03 14:15:53 UTC  CROP  P17 P17_c01.jpg scan_box=1124,777,1360,856 size=700x234
2026-12-03 14:15:53 UTC  CROP  P18 P18_c01.jpg scan_box=823,905,884,981 size=562x700
2026-12-03 14:15:53 UTC  CROP  P20 P20_c01.jpg scan_box=1424,847,1608,942 size=700x361
2026-12-03 14:15:53 UTC  CROP  P21 P21_c01.jpg scan_box=654,980,966,1061 size=700x182
2026-12-03 14:15:53 UTC  CROP  P23 P23_c01.jpg scan_box=670,1052,1251,1148 size=700x116
2026-12-03 14:15:53 UTC  CROP  P24 P24_c01.jpg scan_box=1260,1055,1572,1121 size=700x148
2026-12-03 14:15:54 UTC  CROP  P25 P25_c01.jpg scan_box=642,1164,905,1251 size=700x232
2026-12-03 14:16:56 UTC  CROP  P26 P26_c01.jpg scan_box=501,1211,865,1290 size=700x152
2026-12-03 14:16:56 UTC  CROP  P26 P26_c02.jpg scan_box=849,1184,1227,1283 size=700x183
2026-12-03 14:16:57 UTC  CROP  P27 P27_c01.jpg scan_box=1286,1186,1648,1272 size=700x166
2026-12-03 14:16:57 UTC  CROP  P28 P28_c01.jpg scan_box=662,1276,910,1370 size=700x265
2026-12-03 14:16:57 UTC  CROP  P29 P29_c01.jpg scan_box=889,1266,1256,1369 size=700x196
2026-12-03 14:16:57 UTC  CROP  P29 P29_c02.jpg scan_box=530,1380,676,1465 size=700x408
2026-12-03 14:16:57 UTC  CROP  P30 P30_c01.jpg scan_box=824,1404,1056,1488 size=700x253
2026-12-03 14:16:57 UTC  CROP  P30 P30_c02.jpg scan_box=1076,1383,1365,1484 size=700x245
2026-12-03 14:16:57 UTC  CROP  P31 P31_c01.jpg scan_box=710,1561,982,1645 size=700x216
2026-12-03 14:16:58 UTC  CROP  P31 P31_c02.jpg scan_box=1227,1548,1406,1625 size=700x301
2026-12-03 14:16:58 UTC  CROP  P32 P32_c01.jpg scan_box=718,1656,1010,1740 size=700x201
2026-12-03 14:16:58 UTC  CROP  P32 P32_c02.jpg scan_box=1057,1627,1399,1728 size=700x207
2026-12-03 14:16:58 UTC  CROP  P33 P33_c01.jpg scan_box=722,1786,959,1886 size=700x295
2026-12-03 14:16:58 UTC  CROP  P33 P33_c02.jpg scan_box=1004,1774,1355,1875 size=700x201
2026-12-03 14:16:58 UTC  CROP  P34 P34_c01.jpg scan_box=1236,1859,1393,1949 size=700x401
2026-12-03 14:16:58 UTC  CROP  P01 P01_c01.jpg scan_box=456,55,631,135 size=700x320 on=G01
2026-12-03 14:16:59 UTC  CROP  P02 P02_c01.jpg scan_box=549,151,687,223 size=700x365 on=G01
2026-12-03 14:18:20 UTC  READINGS  places=23 letters=43 seen_sha256=724afbb1deb0194094a85fde63d1c0ffba15573b37b09a11fa487767449b66cd
2026-12-03 14:21:30 UTC  APPLY  places=23 changed=17 page_sha256=25701fec15421e3c928f1380e7516facd898a74ecd3d524d42c6276257bdd4a3 answers_sha256=517f3071d210f3f71baeaef1ca987d88f0a0a4a30ecfca0c388307c84998dd5f unknown_commands=0
2026-12-03 14:21:30 UTC  DONE  all conditions hold
```
