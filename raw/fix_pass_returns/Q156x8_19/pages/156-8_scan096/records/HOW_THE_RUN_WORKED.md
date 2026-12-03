# How the run worked: Q156x8_19_156-8_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_19_156-8_096

Page: cote 156-8, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 14:18:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| PLAIN | 2 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:13:05 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=35
2026-12-03 14:13:43 UTC  CROP  P01 P01_c01.jpg scan_box=645,151,960,229 size=700x173
2026-12-03 14:13:44 UTC  CROP  P01 P01_c02.jpg scan_box=679,223,1171,304 size=700x115
2026-12-03 14:13:44 UTC  CROP  P02 P02_c01.jpg scan_box=961,407,1072,468 size=700x385
2026-12-03 14:13:44 UTC  CROP  P05 P05_c01.jpg scan_box=825,630,906,691 size=700x527
2026-12-03 14:13:44 UTC  CROP  P06 P06_c01.jpg scan_box=1145,707,1510,769 size=700x119
2026-12-03 14:13:44 UTC  CROP  P07 P07_c01.jpg scan_box=1152,748,1651,832 size=700x118
2026-12-03 14:13:44 UTC  CROP  P08 P08_c01.jpg scan_box=290,865,419,926 size=700x331
2026-12-03 14:13:45 UTC  CROP  P09 P09_c01.jpg scan_box=776,854,1027,917 size=700x176
2026-12-03 14:13:45 UTC  CROP  P12 P12_c01.jpg scan_box=946,1009,1130,1086 size=700x293
2026-12-03 14:13:45 UTC  CROP  P13 P13_c01.jpg scan_box=404,1104,616,1184 size=700x264
2026-12-03 14:13:45 UTC  CROP  P14 P14_c01.jpg scan_box=752,1097,954,1162 size=700x225
2026-12-03 14:13:45 UTC  CROP  P15 P15_c01.jpg scan_box=305,1192,545,1269 size=700x225
2026-12-03 14:13:46 UTC  CROP  P16 P16_c01.jpg scan_box=298,1278,595,1351 size=700x172
2026-12-03 14:13:46 UTC  CROP  P17 P17_c01.jpg scan_box=1096,1254,1237,1327 size=700x362
2026-12-03 14:13:46 UTC  CROP  P18 P18_c01.jpg scan_box=1300,1251,1431,1329 size=700x417
2026-12-03 14:13:46 UTC  CROP  P19 P19_c01.jpg scan_box=1452,1238,1623,1325 size=700x356
2026-12-03 14:13:46 UTC  CROP  P20 P20_c01.jpg scan_box=664,1360,796,1418 size=700x308
2026-12-03 14:13:47 UTC  CROP  P22 P22_c01.jpg scan_box=1474,1336,1624,1394 size=700x271
2026-12-03 14:13:47 UTC  CROP  P23 P23_c01.jpg scan_box=610,1416,966,1494 size=700x153
2026-12-03 14:13:47 UTC  CROP  P25 P25_c01.jpg scan_box=1005,1484,1249,1552 size=700x195
2026-12-03 14:13:47 UTC  CROP  P26 P26_c01.jpg scan_box=874,1566,1200,1624 size=700x125
2026-12-03 14:13:47 UTC  CROP  P27 P27_c01.jpg scan_box=555,1642,728,1710 size=700x275
2026-12-03 14:13:47 UTC  CROP  P28 P28_c01.jpg scan_box=464,1909,956,1992 size=700x118
2026-12-03 14:13:48 UTC  CROP  P29 P29_c01.jpg scan_box=380,2023,592,2090 size=700x221
2026-12-03 14:13:48 UTC  CROP  P30 P30_c01.jpg scan_box=1321,1973,1483,2057 size=700x363
2026-12-03 14:13:48 UTC  CROP  P31 P31_c01.jpg scan_box=418,2104,626,2168 size=700x215
2026-12-03 14:13:48 UTC  CROP  P32 P32_c01.jpg scan_box=666,2082,817,2164 size=700x380
2026-12-03 14:13:48 UTC  CROP  P32 P32_c02.jpg scan_box=1133,2078,1322,2155 size=700x285
2026-12-03 14:13:48 UTC  CROP  P33 P33_c01.jpg scan_box=1343,2071,1520,2150 size=700x312
2026-12-03 14:13:48 UTC  CROP  P36 P36_c01.jpg scan_box=47,1991,469,2338 size=700x576 on=G05
2026-12-03 14:13:49 UTC  CROP  P37 P37_c01.jpg scan_box=77,1930,459,2297 size=700x673 on=G05
2026-12-03 14:14:42 UTC  CROP  P20 P20_c02.jpg scan_box=453,1368,572,1436 size=700x400
2026-12-03 14:14:42 UTC  CROP  P36 P36_c02.jpg scan_box=47,1933,508,2328 size=700x600 on=G05
2026-12-03 14:15:23 UTC  READINGS  places=29 letters=55 seen_sha256=8f62bdc397b7abf872622c7ac0336e81e50b158b7190bcee67f2ac970d011ea2
2026-12-03 14:17:22 UTC  CROP  P37 P37_c02.jpg scan_box=1120,631,1660,829 size=700x257 on=G02
2026-12-03 14:18:51 UTC  APPLY  places=29 changed=10 page_sha256=a52b4b088e3ad0590d032ba1d3e83825240dcf283dd567dd09e3c7e6ce1b8540 answers_sha256=7ff0a6ac7606af4d253bb2c9563746f0cae5f887dbfae8517c2b697e18ca84f0 unknown_commands=0
2026-12-03 14:18:51 UTC  DONE  all conditions hold
```
