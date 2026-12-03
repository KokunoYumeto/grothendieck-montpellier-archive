# How the run worked: Q161x5_02_161-5_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_02_161-5_023

Page: cote 161-5, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 08:26:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 12 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 6 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 16 |
| low | 7 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:17:34 UTC  PLACES  places=31 pictures=7 his=0 placed_by_map=34
2026-12-03 08:19:11 UTC  CROP  P01 P01_c01.jpg scan_box=154,86,252,148 size=700x443
2026-12-03 08:19:11 UTC  CROP  P02 P02_c01.jpg scan_box=911,234,1010,292 size=700x410
2026-12-03 08:19:11 UTC  CROP  P03 P03_c01.jpg scan_box=1312,246,1559,307 size=700x173
2026-12-03 08:19:11 UTC  CROP  P06 P06_c01.jpg scan_box=806,390,917,493 size=700x650
2026-12-03 08:19:12 UTC  CROP  P08 P08_c01.jpg scan_box=990,477,1394,526 size=700x85
2026-12-03 08:19:12 UTC  CROP  P09 P09_c01.jpg scan_box=482,487,811,565 size=700x166
2026-12-03 08:19:12 UTC  CROP  P10 P10_c01.jpg scan_box=870,549,1140,607 size=700x150
2026-12-03 08:19:12 UTC  CROP  P12 P12_c01.jpg scan_box=484,584,717,662 size=700x234
2026-12-03 08:19:12 UTC  CROP  P13 P13_c01.jpg scan_box=484,677,592,764 size=700x564
2026-12-03 08:19:12 UTC  CROP  P15 P15_c01.jpg scan_box=953,761,1315,874 size=700x219
2026-12-03 08:19:13 UTC  CROP  P16 P16_c01.jpg scan_box=510,864,750,960 size=700x280
2026-12-03 08:19:13 UTC  CROP  P17 P17_c01.jpg scan_box=812,898,935,946 size=700x273
2026-12-03 08:19:13 UTC  CROP  P19 P19_c01.jpg scan_box=143,972,317,1068 size=700x386
2026-12-03 08:19:13 UTC  CROP  P20 P20_c01.jpg scan_box=504,973,738,1065 size=700x275
2026-12-03 08:19:36 UTC  CROP  P22 P22_c01.jpg scan_box=268,1063,442,1148 size=700x342
2026-12-03 08:19:36 UTC  CROP  P23 P23_c01.jpg scan_box=248,1178,579,1264 size=700x182
2026-12-03 08:19:37 UTC  CROP  P24 P24_c01.jpg scan_box=808,1236,988,1301 size=700x253
2026-12-03 08:19:37 UTC  CROP  P25 P25_c01.jpg scan_box=966,1236,1307,1302 size=700x135
2026-12-03 08:19:37 UTC  CROP  P27 P27_c01.jpg scan_box=367,1416,766,1512 size=700x168
2026-12-03 08:19:37 UTC  CROP  P28 P28_c01.jpg scan_box=463,1516,1088,1698 size=700x204
2026-12-03 08:19:37 UTC  CROP  P28 P28_c02.jpg scan_box=467,1708,1155,1970 size=700x267
2026-12-03 08:19:37 UTC  CROP  P29 P29_c01.jpg scan_box=1181,1839,1664,1946 size=700x155
2026-12-03 08:19:38 UTC  CROP  P31 P31_c01.jpg scan_box=821,1963,1176,2066 size=700x203 on=G07
2026-12-03 08:19:38 UTC  CROP  P32 P32_c01.jpg scan_box=474,2042,551,2108 size=700x600
2026-12-03 08:19:38 UTC  CROP  P33 P33_c01.jpg scan_box=676,2078,820,2152 size=700x360
2026-12-03 08:19:38 UTC  CROP  P34 P34_c01.jpg scan_box=854,2082,1039,2159 size=700x291
2026-12-03 08:19:38 UTC  CROP  P35 P35_c01.jpg scan_box=700,2136,1265,2224 size=700x109
2026-12-03 08:19:38 UTC  CROP  P36 P36_c01.jpg scan_box=18,269,391,446 size=700x332 on=G02
2026-12-03 08:19:38 UTC  CROP  P37 P37_c01.jpg scan_box=1438,760,1715,884 size=700x313 on=G03
2026-12-03 08:19:38 UTC  CROP  P38 P38_c01.jpg scan_box=1377,1588,1701,1842 size=700x549 on=G06
2026-12-03 08:20:27 UTC  CROP  P28 P28_c03.jpg scan_box=726,1531,897,1698 size=700x684
2026-12-03 08:20:27 UTC  CROP  P28 P28_c04.jpg scan_box=472,1521,671,1682 size=700x566
2026-12-03 08:20:27 UTC  CROP  P37 P37_c02.jpg scan_box=1438,823,1716,904 size=700x204 on=G03
2026-12-03 08:21:31 UTC  READINGS  places=31 letters=60 seen_sha256=ab6b8da34b74a309dae22d787a856b0de0c7948e3edc0a0c1d312d53705a83fa
2026-12-03 08:23:32 UTC  CROP  P12 P12_c02.jpg scan_box=1030,637,1251,702 size=700x206
2026-12-03 08:23:33 UTC  CROP  P31 P31_c02.jpg scan_box=359,2056,432,2122 size=700x633 on=G07
2026-12-03 08:23:33 UTC  CROP  X01 X01_c01.jpg scan_box=690,1327,777,1415 size=692x700 on=G05
2026-12-03 08:23:33 UTC  CROP  P28 P28_c05.jpg scan_box=872,1527,1086,1636 size=700x357
2026-12-03 08:23:33 UTC  CROP  P28 P28_c06.jpg scan_box=943,1842,1067,1958 size=700x655
2026-12-03 08:23:33 UTC  CROP  P38 P38_c02.jpg scan_box=1415,1584,1582,1729 size=700x608 on=G06
2026-12-03 08:26:34 UTC  APPLY  places=31 changed=22 page_sha256=cd78ffda78537aab8a95a2edee6584a9f17707c8296c4ff73c8dc08b96f19e7b answers_sha256=2de61b9aaead37ec7700a9365f1004280005cc5486cef3b8afe462b3ba78780f unknown_commands=0
2026-12-03 08:26:34 UTC  DONE  all conditions hold
```
