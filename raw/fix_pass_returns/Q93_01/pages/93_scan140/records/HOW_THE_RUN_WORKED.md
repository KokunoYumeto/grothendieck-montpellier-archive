# How the run worked: Q93_01_93_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_01_93_140

Page: cote 93, scan 140. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 8 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 25 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:23:23 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=39
2026-12-02 09:24:51 UTC  CROP  P01 P01_c01.jpg scan_box=268,52,336,126 size=643x700
2026-12-02 09:24:51 UTC  CROP  P02 P02_c01.jpg scan_box=411,119,942,198 size=700x104
2026-12-02 09:24:52 UTC  CROP  P02 P02_c02.jpg scan_box=727,186,1002,249 size=700x160
2026-12-02 09:24:52 UTC  CROP  P04 P04_c01.jpg scan_box=495,262,971,322 size=700x88
2026-12-02 09:24:52 UTC  CROP  P06 P06_c01.jpg scan_box=1041,244,1258,314 size=700x226
2026-12-02 09:24:52 UTC  CROP  P08 P08_c01.jpg scan_box=656,332,1040,398 size=700x120
2026-12-02 09:24:52 UTC  CROP  P09 P09_c01.jpg scan_box=273,373,667,445 size=700x128
2026-12-02 09:24:52 UTC  CROP  P10 P10_c01.jpg scan_box=269,467,453,519 size=700x198
2026-12-02 09:24:52 UTC  CROP  P11 P11_c01.jpg scan_box=421,492,818,583 size=700x160
2026-12-02 09:24:53 UTC  CROP  P12 P12_c01.jpg scan_box=739,518,1252,597 size=700x108
2026-12-02 09:24:53 UTC  CROP  P13 P13_c01.jpg scan_box=249,586,429,664 size=700x303
2026-12-02 09:24:53 UTC  CROP  P17 P17_c01.jpg scan_box=1229,690,1498,790 size=700x260
2026-12-02 09:24:53 UTC  CROP  P18 P18_c01.jpg scan_box=710,854,1154,924 size=700x110
2026-12-02 09:24:53 UTC  CROP  P20 P20_c01.jpg scan_box=618,916,781,992 size=700x326
2026-12-02 09:24:53 UTC  CROP  P21 P21_c01.jpg scan_box=1301,913,1493,1004 size=700x332
2026-12-02 09:24:54 UTC  CROP  P22 P22_c01.jpg scan_box=868,1026,1316,1115 size=700x139
2026-12-02 09:24:54 UTC  CROP  P23 P23_c01.jpg scan_box=444,1087,598,1164 size=700x350
2026-12-02 09:24:54 UTC  CROP  P24 P24_c01.jpg scan_box=747,1089,1034,1176 size=700x212
2026-12-02 09:24:54 UTC  CROP  P25 P25_c01.jpg scan_box=1367,1104,1493,1161 size=700x317
2026-12-02 09:24:54 UTC  CROP  P26 P26_c01.jpg scan_box=381,1147,789,1251 size=700x178
2026-12-02 09:24:54 UTC  CROP  P27 P27_c01.jpg scan_box=881,1169,1305,1263 size=700x155
2026-12-02 09:24:55 UTC  CROP  P28 P28_c01.jpg scan_box=1251,1261,1457,1324 size=700x214
2026-12-02 09:26:20 UTC  CROP  P29 P29_c01.jpg scan_box=285,1466,465,1538 size=700x280
2026-12-02 09:26:21 UTC  CROP  P30 P30_c01.jpg scan_box=474,1457,685,1521 size=700x212
2026-12-02 09:26:21 UTC  CROP  P31 P31_c01.jpg scan_box=912,1455,1445,1528 size=700x96
2026-12-02 09:26:21 UTC  CROP  P32 P32_c01.jpg scan_box=1200,1536,1447,1591 size=700x156
2026-12-02 09:26:21 UTC  CROP  P33 P33_c01.jpg scan_box=913,1669,1094,1722 size=700x205
2026-12-02 09:26:21 UTC  CROP  P34 P34_c01.jpg scan_box=287,1768,418,1854 size=700x460
2026-12-02 09:26:21 UTC  CROP  P35 P35_c01.jpg scan_box=411,1847,571,1901 size=700x236
2026-12-02 09:26:22 UTC  CROP  P36 P36_c01.jpg scan_box=289,1904,422,1978 size=700x389
2026-12-02 09:26:22 UTC  CROP  P37 P37_c01.jpg scan_box=453,1977,593,2025 size=700x240
2026-12-02 09:26:22 UTC  CROP  P38 P38_c01.jpg scan_box=529,2031,652,2084 size=700x302
2026-12-02 09:26:22 UTC  CROP  P39 P39_c01.jpg scan_box=1236,2028,1347,2096 size=700x429
2026-12-02 09:26:22 UTC  CROP  P40 P40_c01.jpg scan_box=99,792,287,1348 size=237x700 on=page.jpg
2026-12-02 09:26:22 UTC  CROP  P40 P40_c02.jpg scan_box=99,423,291,858 size=309x700 on=page.jpg
2026-12-02 09:26:22 UTC  CROP  P40 P40_c03.jpg scan_box=106,139,287,475 size=377x700 on=page.jpg
2026-12-02 09:26:23 UTC  CROP  P41 P41_c01.jpg scan_box=117,696,284,1142 size=262x700 on=page.jpg
2026-12-02 09:26:23 UTC  CROP  P02 P02_c03.jpg scan_box=500,124,573,194 size=700x671 on=G01
2026-12-02 09:26:23 UTC  CROP  P06 P06_c02.jpg scan_box=480,197,582,250 size=700x364 on=G01
2026-12-02 09:27:10 UTC  CROP  P39 P39_c02.jpg scan_box=265,2081,877,2173 size=700x105 on=page.jpg
2026-12-02 09:34:56 UTC  READINGS  places=36 letters=71 seen_sha256=f7c794e6eb4881dd823b57c8b25b703b506b713f697f2b8b2823d68c876c01fe
2026-12-02 09:38:39 UTC  CROP  X01 X01_c01.jpg scan_box=855,852,1163,910 size=700x132 on=G03
2026-12-02 09:38:40 UTC  CROP  X02 X02_c01.jpg scan_box=396,1474,643,1529 size=700x156 on=G05
2026-12-02 09:38:40 UTC  CROP  X03 X03_c01.jpg scan_box=290,1046,822,1109 size=700x83 on=G03
2026-12-02 09:40:24 UTC  CROP  X04 X04_c01.jpg scan_box=842,976,1454,1056 size=700x92 on=G03
2026-12-02 09:40:24 UTC  CROP  X05 X05_c01.jpg scan_box=273,1607,453,1684 size=700x299 on=G05
2026-12-02 09:42:02 UTC  CROP  P16 P16_c01.jpg scan_box=1277,682,1425,764 size=700x388 on=G03
2026-12-02 09:45:11 UTC  APPLY  places=36 changed=24 page_sha256=ca1a38633dd58ed61dccf33bb76c1b74a8414fc64bc9a1c69250c133f4849ecc answers_sha256=d459698806a8ee8fdb2f28c771bff25002d889d24f9259beab5a005d2ef990fb unknown_commands=0
2026-12-02 09:45:11 UTC  DONE  all conditions hold
2026-12-02 09:48:50 UTC  APPLY  places=36 changed=24 page_sha256=ca1a38633dd58ed61dccf33bb76c1b74a8414fc64bc9a1c69250c133f4849ecc answers_sha256=118b43adcb701cdf7563b12d65fd7ee9533b6613bd02d625c2ddb8d127f024fd unknown_commands=0
2026-12-02 09:48:50 UTC  DONE  all conditions hold
2026-12-02 09:49:50 UTC  APPLY  places=36 changed=24 page_sha256=ca1a38633dd58ed61dccf33bb76c1b74a8414fc64bc9a1c69250c133f4849ecc answers_sha256=118b43adcb701cdf7563b12d65fd7ee9533b6613bd02d625c2ddb8d127f024fd unknown_commands=0
2026-12-02 09:49:50 UTC  DONE  all conditions hold
2026-12-02 09:51:47 UTC  DONE  all conditions hold
```
