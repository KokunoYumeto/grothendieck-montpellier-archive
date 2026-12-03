# How the run worked: Q57_19_57_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_19_57_097

Page: cote 57, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 12:09:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 45 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 51 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 1 |

## Places

45 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 26 |

| confidence | places |
|---|---|
| high | 32 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 36 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:59:29 UTC  PLACES  places=45 pictures=7 his=0 placed_by_map=45
2026-12-03 12:00:55 UTC  CROP  P01 P01_c01.jpg scan_box=727,63,1080,150 size=700x173
2026-12-03 12:00:55 UTC  CROP  P02 P02_c01.jpg scan_box=822,170,1001,224 size=700x211
2026-12-03 12:00:55 UTC  CROP  P04 P04_c01.jpg scan_box=1274,242,1364,316 size=700x576
2026-12-03 12:00:56 UTC  CROP  P05 P05_c01.jpg scan_box=622,348,1138,443 size=700x129
2026-12-03 12:00:56 UTC  CROP  P05 P05_c02.jpg scan_box=1127,385,1680,445 size=700x76
2026-12-03 12:00:56 UTC  CROP  P05 P05_c03.jpg scan_box=606,436,1164,497 size=700x77
2026-12-03 12:00:56 UTC  CROP  P05 P05_c04.jpg scan_box=1160,433,1685,501 size=700x91
2026-12-03 12:00:56 UTC  CROP  P06 P06_c01.jpg scan_box=321,476,424,528 size=700x353
2026-12-03 12:00:56 UTC  CROP  P07 P07_c01.jpg scan_box=811,487,905,526 size=700x290
2026-12-03 12:00:56 UTC  CROP  P08 P08_c01.jpg scan_box=1072,490,1163,526 size=700x277
2026-12-03 12:00:57 UTC  CROP  P09 P09_c01.jpg scan_box=1305,488,1406,527 size=700x270
2026-12-03 12:00:57 UTC  CROP  P10 P10_c01.jpg scan_box=671,514,1185,568 size=700x74
2026-12-03 12:00:57 UTC  CROP  P11 P11_c01.jpg scan_box=969,531,1163,575 size=700x159
2026-12-03 12:00:57 UTC  CROP  P12 P12_c01.jpg scan_box=137,562,289,644 size=700x378
2026-12-03 12:00:57 UTC  CROP  P13 P13_c01.jpg scan_box=328,589,411,636 size=700x396
2026-12-03 12:00:57 UTC  CROP  P14 P14_c01.jpg scan_box=831,588,927,629 size=700x299
2026-12-03 12:00:58 UTC  CROP  P15 P15_c01.jpg scan_box=1105,588,1193,631 size=700x342
2026-12-03 12:00:58 UTC  CROP  P16 P16_c01.jpg scan_box=1397,589,1500,631 size=700x285
2026-12-03 12:00:58 UTC  CROP  P17 P17_c01.jpg scan_box=1548,560,1669,633 size=700x422
2026-12-03 12:00:58 UTC  CROP  P18 P18_c01.jpg scan_box=823,556,925,591 size=700x240
2026-12-03 12:00:58 UTC  CROP  P19 P19_c01.jpg scan_box=915,557,965,594 size=700x518
2026-12-03 12:00:58 UTC  CROP  P20 P20_c01.jpg scan_box=981,557,1160,589 size=700x125
2026-12-03 12:00:59 UTC  CROP  P21 P21_c01.jpg scan_box=167,692,604,757 size=700x104
2026-12-03 12:00:59 UTC  CROP  P21 P21_c02.jpg scan_box=964,658,1314,774 size=700x232
2026-12-03 12:01:35 UTC  CROP  P23 P23_c01.jpg scan_box=1446,716,1568,762 size=700x264
2026-12-03 12:01:35 UTC  CROP  P24 P24_c01.jpg scan_box=1559,718,1649,769 size=700x397
2026-12-03 12:01:35 UTC  CROP  P25 P25_c01.jpg scan_box=1496,756,1611,809 size=700x323
2026-12-03 12:01:36 UTC  CROP  P26 P26_c01.jpg scan_box=177,760,279,825 size=700x446
2026-12-03 12:01:36 UTC  CROP  P27 P27_c01.jpg scan_box=366,769,460,828 size=700x439
2026-12-03 12:01:36 UTC  CROP  P28 P28_c01.jpg scan_box=875,764,977,817 size=700x364
2026-12-03 12:01:36 UTC  CROP  P29 P29_c01.jpg scan_box=228,842,300,913 size=700x690
2026-12-03 12:01:36 UTC  CROP  P30 P30_c01.jpg scan_box=398,855,484,909 size=700x440
2026-12-03 12:01:36 UTC  CROP  P31 P31_c01.jpg scan_box=645,854,1132,918 size=700x92
2026-12-03 12:01:36 UTC  CROP  P31 P31_c02.jpg scan_box=1135,823,1484,1003 size=700x361
2026-12-03 12:01:37 UTC  CROP  P32 P32_c01.jpg scan_box=1492,859,1663,922 size=700x258
2026-12-03 12:01:37 UTC  CROP  P33 P33_c01.jpg scan_box=777,1025,870,1075 size=700x376
2026-12-03 12:01:37 UTC  CROP  P34 P34_c01.jpg scan_box=1046,1021,1159,1074 size=700x328
2026-12-03 12:01:37 UTC  CROP  P36 P36_c01.jpg scan_box=1235,1182,1333,1244 size=700x443
2026-12-03 12:01:37 UTC  CROP  P37 P37_c01.jpg scan_box=260,1254,963,1358 size=700x104
2026-12-03 12:01:37 UTC  CROP  P39 P39_c01.jpg scan_box=266,1343,622,1431 size=700x173
2026-12-03 12:01:37 UTC  CROP  P42 P42_c01.jpg scan_box=730,1544,1165,1641 size=700x156
2026-12-03 12:01:38 UTC  CROP  P42 P42_c02.jpg scan_box=1153,1535,1613,1621 size=700x131
2026-12-03 12:01:38 UTC  CROP  P43 P43_c01.jpg scan_box=749,1609,1039,1698 size=700x215
2026-12-03 12:01:38 UTC  CROP  P44 P44_c01.jpg scan_box=277,1722,769,1815 size=700x132
2026-12-03 12:01:38 UTC  CROP  P45 P45_c01.jpg scan_box=937,1697,1063,1766 size=700x383
2026-12-03 12:01:38 UTC  CROP  P46 P46_c01.jpg scan_box=280,1824,565,1906 size=700x201
2026-12-03 12:01:38 UTC  CROP  P47 P47_c01.jpg scan_box=281,1910,537,2003 size=700x254
2026-12-03 12:01:39 UTC  CROP  P48 P48_c01.jpg scan_box=566,1901,874,1990 size=700x202
2026-12-03 12:01:39 UTC  CROP  P50 P50_c01.jpg scan_box=11,1708,263,1911 size=700x564 on=page.jpg
2026-12-03 12:01:39 UTC  CROP  P51 P51_c01.jpg scan_box=7,1834,305,2083 size=700x585 on=page.jpg
2026-12-03 12:01:39 UTC  CROP  P52 P52_c01.jpg scan_box=3,1891,332,2136 size=700x521 on=page.jpg
2026-12-03 12:03:25 UTC  READINGS  places=45 letters=85 seen_sha256=5f14e2d088dfad0008fb315ef896a6de887fd2690dde2d8fbc1aeb42309829a9
2026-12-03 12:05:41 UTC  CROP-REFUSED  P50 used=51 cap=51
2026-12-03 12:06:06 UTC  CROP  X01 X01_c01.jpg scan_box=1463,836,1670,918 size=700x277 on=G04
2026-12-03 12:06:06 UTC  CROP  X02 X02_c01.jpg scan_box=279,2005,639,2085 size=700x156 on=G06
2026-12-03 12:09:21 UTC  APPLY  places=45 changed=11 page_sha256=d8e052d8079d15f27c546f133110bc5116a00017e6db8c0468adec563bb5ca3c answers_sha256=0fd9753b926f56d25ed4833831cbaf0391d891addf0879613cc6fb7ddc8256dc unknown_commands=0
2026-12-03 12:09:21 UTC  DONE-NOT-YET  1 missing
2026-12-03 12:09:55 UTC  CROP  P49 P49_c01.jpg scan_box=280,2003,639,2088 size=700x166
2026-12-03 12:09:56 UTC  APPLY  places=45 changed=11 page_sha256=d8e052d8079d15f27c546f133110bc5116a00017e6db8c0468adec563bb5ca3c answers_sha256=0fd9753b926f56d25ed4833831cbaf0391d891addf0879613cc6fb7ddc8256dc unknown_commands=0
2026-12-03 12:09:57 UTC  DONE  all conditions hold
```
