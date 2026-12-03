# How the run worked: Q137_12_137_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_12_137_058

Page: cote 137, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 14:41:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 14 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 7 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 25 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 30 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:26:31 UTC  PLACES  places=37 pictures=6 his=0 placed_by_map=39
2026-12-03 14:27:57 UTC  CROP  P01 P01_c01.jpg scan_box=579,44,885,142 size=700x224
2026-12-03 14:27:57 UTC  CROP  P02 P02_c01.jpg scan_box=947,37,1033,113 size=700x619
2026-12-03 14:27:57 UTC  CROP  P03 P03_c01.jpg scan_box=247,123,324,202 size=682x700
2026-12-03 14:27:57 UTC  CROP  P04 P04_c01.jpg scan_box=479,128,548,187 size=700x599
2026-12-03 14:27:58 UTC  CROP  P06 P06_c01.jpg scan_box=1254,236,1393,333 size=700x488
2026-12-03 14:27:58 UTC  CROP  P08 P08_c01.jpg scan_box=232,358,378,432 size=700x355
2026-12-03 14:27:58 UTC  CROP  P09 P09_c01.jpg scan_box=624,349,904,423 size=700x185
2026-12-03 14:27:58 UTC  CROP  P10 P10_c01.jpg scan_box=539,411,810,583 size=700x444
2026-12-03 14:27:58 UTC  CROP  P10 P10_c02.jpg scan_box=951,396,1517,505 size=700x135
2026-12-03 14:27:58 UTC  CROP  P11 P11_c01.jpg scan_box=916,608,1090,680 size=700x290 on=G02
2026-12-03 14:27:58 UTC  CROP  P11 P11_c02.jpg scan_box=1158,608,1481,676 size=700x147 on=G02
2026-12-03 14:27:59 UTC  CROP  P13 P13_c01.jpg scan_box=668,752,965,821 size=700x163
2026-12-03 14:27:59 UTC  CROP  P15 P15_c01.jpg scan_box=904,811,1241,876 size=700x135
2026-12-03 14:27:59 UTC  CROP  P16 P16_c01.jpg scan_box=1236,783,1410,831 size=700x193
2026-12-03 14:27:59 UTC  CROP  P20 P20_c01.jpg scan_box=1121,865,1361,929 size=700x187
2026-12-03 14:27:59 UTC  CROP  P21 P21_c01.jpg scan_box=598,960,1076,1047 size=700x127 on=G03
2026-12-03 14:27:59 UTC  CROP  P22 P22_c01.jpg scan_box=247,1046,512,1118 size=700x190 on=G03
2026-12-03 14:28:00 UTC  CROP  P23 P23_c01.jpg scan_box=534,1102,930,1174 size=700x127 on=G03
2026-12-03 14:28:00 UTC  CROP  P26 P26_c01.jpg scan_box=389,1227,492,1283 size=700x381 on=G03
2026-12-03 14:28:00 UTC  CROP  P27 P27_c01.jpg scan_box=281,1244,778,1315 size=700x100
2026-12-03 14:28:00 UTC  CROP  P28 P28_c01.jpg scan_box=916,1499,1131,1578 size=700x257 on=G04
2026-12-03 14:28:00 UTC  CROP  P29 P29_c01.jpg scan_box=326,1313,411,1387 size=700x609 on=G03
2026-12-03 14:28:00 UTC  CROP  P30 P30_c01.jpg scan_box=844,1758,1189,1823 size=700x132 on=G05
2026-12-03 14:28:01 UTC  CROP  P31 P31_c01.jpg scan_box=1023,1728,1338,1840 size=700x249
2026-12-03 14:28:01 UTC  CROP  P32 P32_c01.jpg scan_box=792,1846,970,1910 size=700x252 on=G05
2026-12-03 14:28:01 UTC  CROP  P33 P33_c01.jpg scan_box=996,1844,1361,1906 size=700x119 on=G05
2026-12-03 14:28:40 UTC  CROP  P28 P28_c02.jpg scan_box=590,1624,1390,1713 size=700x78 on=G04
2026-12-03 14:28:40 UTC  CROP  P29 P29_c02.jpg scan_box=355,1751,434,1837 size=643x700 on=G05
2026-12-03 14:28:40 UTC  CROP  P31 P31_c02.jpg scan_box=858,1793,1480,1858 size=700x73 on=G05
2026-12-03 14:28:40 UTC  CROP  P34 P34_c01.jpg scan_box=875,1888,1277,1948 size=700x104
2026-12-03 14:28:40 UTC  CROP  P35 P35_c01.jpg scan_box=316,1938,662,1989 size=700x103
2026-12-03 14:28:40 UTC  CROP  P36 P36_c01.jpg scan_box=627,1982,699,2053 size=700x690
2026-12-03 14:28:40 UTC  CROP  P37 P37_c01.jpg scan_box=365,2015,492,2135 size=700x661
2026-12-03 14:28:41 UTC  CROP  P38 P38_c01.jpg scan_box=1048,2057,1263,2130 size=700x238
2026-12-03 14:28:41 UTC  CROP  P39 P39_c01.jpg scan_box=999,2125,1108,2189 size=700x411
2026-12-03 14:28:41 UTC  CROP  P40 P40_c01.jpg scan_box=22,1076,450,1328 size=700x412 on=page.jpg
2026-12-03 14:28:41 UTC  CROP  P41 P41_c01.jpg scan_box=84,1696,406,1866 size=700x370 on=page.jpg
2026-12-03 14:28:41 UTC  CROP  P42 P42_c01.jpg scan_box=47,1807,402,2047 size=700x473 on=page.jpg
2026-12-03 14:28:41 UTC  CROP  P43 P43_c01.jpg scan_box=92,1884,461,2047 size=700x309 on=page.jpg
2026-12-03 14:28:42 UTC  CROP  P44 P44_c01.jpg scan_box=29,1962,406,2220 size=700x479 on=page.jpg
2026-12-03 14:30:26 UTC  CROP  P17 P17_c01.jpg scan_box=1239,813,1467,871 size=700x178 on=G02
2026-12-03 14:30:26 UTC  CROP  P28 P28_c03.jpg scan_box=681,1261,1439,1343 size=700x76 on=G03
2026-12-03 14:30:26 UTC  CROP  P40 P40_c02.jpg scan_box=199,1135,424,1295 size=700x498 on=page.jpg
2026-12-03 14:32:18 UTC  READINGS  places=37 letters=67 seen_sha256=94f7bdd0b30e483a32c2cdca90642915ca78910ba6d5715009dab809258e5053
2026-12-03 14:34:13 UTC  CROP  P41 P41_c02.jpg scan_box=29,1047,468,1339 size=700x466 on=page.jpg
2026-12-03 14:34:13 UTC  CROP  X01 X01_c01.jpg scan_box=720,284,797,344 size=700x545 on=G01
2026-12-03 14:34:14 UTC  CROP  X02 X02_c01.jpg scan_box=230,762,520,983 size=700x533 on=G02
2026-12-03 14:34:14 UTC  CROP  X03 X03_c01.jpg scan_box=892,1166,1004,1230 size=700x400 on=G03
2026-12-03 14:34:14 UTC  CROP  X04 X04_c01.jpg scan_box=930,926,1019,982 size=700x440 on=G03
2026-12-03 14:41:48 UTC  APPLY  places=37 changed=30 page_sha256=5757110cc5ed56349a20fb00bf36a6003833f67ca969ab7331a2107ca3c79f8b answers_sha256=6b9089b11ef5a44d6753f5ea7a0cdc427e9f8ba33bd9a3a795844a631a42317c unknown_commands=0
2026-12-03 14:41:48 UTC  DONE  all conditions hold
```
