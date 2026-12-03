# How the run worked: Q156x8_06_156-8_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_06_156-8_032

Page: cote 156-8, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 28 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 13 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:58:41 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=36
2026-12-03 08:59:47 UTC  CROP  P01 P01_c01.jpg scan_box=484,108,764,185 size=700x192
2026-12-03 08:59:47 UTC  CROP  P02 P02_c01.jpg scan_box=556,188,932,274 size=700x160
2026-12-03 08:59:48 UTC  CROP  P04 P04_c01.jpg scan_box=1054,323,1193,400 size=700x388
2026-12-03 08:59:48 UTC  CROP  P05 P05_c01.jpg scan_box=1571,320,1647,403 size=641x700
2026-12-03 08:59:48 UTC  CROP  P08 P08_c01.jpg scan_box=261,562,578,679 size=700x258
2026-12-03 08:59:48 UTC  CROP  P10 P10_c01.jpg scan_box=358,646,970,736 size=700x103
2026-12-03 08:59:48 UTC  CROP  P11 P11_c01.jpg scan_box=282,724,549,845 size=700x317
2026-12-03 08:59:48 UTC  CROP  P12 P12_c01.jpg scan_box=499,812,705,915 size=700x350
2026-12-03 08:59:48 UTC  CROP  P13 P13_c01.jpg scan_box=260,923,583,1016 size=700x202
2026-12-03 08:59:49 UTC  CROP  P14 P14_c01.jpg scan_box=1185,899,1441,972 size=700x200
2026-12-03 08:59:49 UTC  CROP  P15 P15_c01.jpg scan_box=1519,894,1624,985 size=700x607
2026-12-03 08:59:49 UTC  CROP  P16 P16_c01.jpg scan_box=1195,975,1560,1072 size=700x186
2026-12-03 08:59:49 UTC  CROP  P18 P18_c01.jpg scan_box=1278,1176,1335,1261 size=469x700
2026-12-03 08:59:49 UTC  CROP  P19 P19_c01.jpg scan_box=598,1290,890,1377 size=700x209
2026-12-03 08:59:49 UTC  CROP  P21 P21_c01.jpg scan_box=942,1376,1050,1450 size=700x480
2026-12-03 08:59:50 UTC  CROP  P22 P22_c01.jpg scan_box=622,1472,862,1546 size=700x216
2026-12-03 08:59:50 UTC  CROP  P23 P23_c01.jpg scan_box=629,1554,870,1666 size=700x325
2026-12-03 08:59:50 UTC  CROP  P23 P23_c02.jpg scan_box=1337,1515,1624,1617 size=700x249
2026-12-03 08:59:50 UTC  CROP  P24 P24_c01.jpg scan_box=315,1697,464,1760 size=700x296
2026-12-03 08:59:50 UTC  CROP  P25 P25_c01.jpg scan_box=519,1728,959,1833 size=700x167
2026-12-03 08:59:50 UTC  CROP  P26 P26_c01.jpg scan_box=678,1821,872,1909 size=700x318
2026-12-03 08:59:51 UTC  CROP  P27 P27_c01.jpg scan_box=783,1914,836,1983 size=538x700
2026-12-03 08:59:51 UTC  CROP  P28 P28_c01.jpg scan_box=735,1978,1090,2055 size=700x152
2026-12-03 08:59:51 UTC  CROP  P29 P29_c01.jpg scan_box=1101,1955,1469,2048 size=700x177
2026-12-03 08:59:51 UTC  CROP  P30 P30_c01.jpg scan_box=1443,1925,1624,2007 size=700x317
2026-12-03 08:59:51 UTC  CROP  P31 P31_c01.jpg scan_box=944,2031,1047,2101 size=700x476
2026-12-03 08:59:51 UTC  CROP  P32 P32_c01.jpg scan_box=923,2109,1096,2206 size=700x392
2026-12-03 08:59:51 UTC  CROP  P33 P33_c01.jpg scan_box=1056,2215,1230,2292 size=700x310
2026-12-03 08:59:52 UTC  CROP  P34 P34_c01.jpg scan_box=1237,2193,1396,2291 size=700x431
2026-12-03 08:59:52 UTC  CROP  P35 P35_c01.jpg scan_box=805,2265,952,2346 size=700x386
2026-12-03 08:59:52 UTC  CROP  P36 P36_c01.jpg scan_box=992,2265,1317,2338 size=700x157
2026-12-03 08:59:52 UTC  CROP  P37 P37_c01.jpg scan_box=15,1172,297,1413 size=700x598
2026-12-03 08:59:52 UTC  CROP  P38 P38_c01.jpg scan_box=14,1959,235,2200 size=642x700 on=G05
2026-12-03 08:59:52 UTC  CROP  P38 P38_c02.jpg scan_box=74,1793,297,1997 size=700x640 on=G05
2026-12-03 09:00:40 UTC  CROP  P11 P11_c02.jpg scan_box=371,856,509,972 size=700x588
2026-12-03 09:00:40 UTC  CROP  P37 P37_c02.jpg scan_box=0,952,499,1379 size=700x599 on=page.jpg
2026-12-03 09:00:41 UTC  CROP  P38 P38_c03.jpg scan_box=154,1590,330,1879 size=426x700 on=G04
2026-12-03 09:00:41 UTC  CROP  P28 P28_c02.jpg scan_box=1080,1965,1187,2044 size=700x517 on=G05
2026-12-03 09:01:34 UTC  READINGS  places=36 letters=68 seen_sha256=bf20f2ea3f0dd8f96ac07e6e5f6042a7b0737f84d97d43acc7382df7eb28a1fe
2026-12-03 09:03:19 UTC  CROP  P37 P37_c03.jpg scan_box=0,816,542,1431 size=617x700 on=page.jpg
2026-12-03 09:03:19 UTC  CROP  P08 P08_c02.jpg scan_box=1349,470,1548,549 size=700x278 on=G02
2026-12-03 09:04:01 UTC  CROP  P22 P22_c02.jpg scan_box=702,1470,758,1541 size=552x700 on=G04
2026-12-03 09:06:12 UTC  APPLY  places=36 changed=19 page_sha256=9341a0308d0954a123e0db26870e0df3b0379ebbcfc90c6d561e4bce8c8b2569 answers_sha256=7e8296bc4adc48dbd19a3a590b74e82af42f75ea49e17c96d908b8257a2fdbd4 unknown_commands=0
2026-12-03 09:06:13 UTC  DONE  all conditions hold
```
