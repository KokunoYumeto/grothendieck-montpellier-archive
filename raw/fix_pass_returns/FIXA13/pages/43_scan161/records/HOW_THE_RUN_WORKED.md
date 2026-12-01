# How the run worked: FIXA13_43_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA13_43_161

Page: cote 43, scan 161. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:09:06 UTC  PLACES  places=22 pictures=3 his=0 placed_by_map=22
2026-12-01 11:09:17 UTC  CROP  P01 P01_c01.jpg scan_box=944,207,1206,297 size=700x240
2026-12-01 11:09:17 UTC  CROP  P05 P05_c01.jpg scan_box=890,404,1281,481 size=700x138
2026-12-01 11:09:17 UTC  CROP  P11 P11_c01.jpg scan_box=1191,667,1430,783 size=700x340
2026-12-01 11:09:18 UTC  CROP  P12 P12_c01.jpg scan_box=305,852,607,967 size=700x267
2026-12-01 11:09:18 UTC  CROP  P12 P12_c02.jpg scan_box=937,843,1302,959 size=700x222
2026-12-01 11:09:19 UTC  CROP  P12 P12_c03.jpg scan_box=319,1016,587,1100 size=700x219 on=G02
2026-12-01 11:09:19 UTC  CROP  P12 P12_c04.jpg scan_box=953,1015,1350,1110 size=700x168 on=G02
2026-12-01 11:09:34 UTC  CROP  P02 P02_c01.jpg scan_box=279,307,571,383 size=700x182
2026-12-01 11:09:34 UTC  CROP  P03 P03_c01.jpg scan_box=690,311,883,382 size=700x258
2026-12-01 11:09:35 UTC  CROP  P04 P04_c01.jpg scan_box=1055,311,1142,386 size=700x603
2026-12-01 11:09:35 UTC  CROP  P06 P06_c01.jpg scan_box=506,500,756,569 size=700x193
2026-12-01 11:09:35 UTC  CROP  P07 P07_c01.jpg scan_box=1176,499,1379,585 size=700x297
2026-12-01 11:09:36 UTC  CROP  P08 P08_c01.jpg scan_box=1487,501,1659,574 size=700x297
2026-12-01 11:09:36 UTC  CROP  P09 P09_c01.jpg scan_box=669,688,842,778 size=700x364
2026-12-01 11:09:37 UTC  CROP  P10 P10_c01.jpg scan_box=875,692,1151,781 size=700x226
2026-12-01 11:09:48 UTC  CROP  P13 P13_c01.jpg scan_box=409,1118,995,1207 size=700x106
2026-12-01 11:09:48 UTC  CROP  P14 P14_c01.jpg scan_box=1307,1164,1646,1227 size=700x130
2026-12-01 11:09:49 UTC  CROP  P15 P15_c01.jpg scan_box=696,1451,842,1508 size=700x273
2026-12-01 11:09:49 UTC  CROP  P16 P16_c01.jpg scan_box=1050,1439,1318,1498 size=700x154
2026-12-01 11:09:49 UTC  CROP  P17 P17_c01.jpg scan_box=644,1626,873,1689 size=700x193
2026-12-01 11:09:50 UTC  CROP  P17 P17_c02.jpg scan_box=863,1630,1046,1699 size=700x264
2026-12-01 11:09:50 UTC  CROP  P17 P17_c03.jpg scan_box=1201,1621,1504,1710 size=700x206
2026-12-01 11:09:51 UTC  CROP  P18 P18_c01.jpg scan_box=950,1725,1068,1798 size=700x433
2026-12-01 11:10:04 UTC  CROP  P19 P19_c01.jpg scan_box=330,1939,789,2003 size=700x98
2026-12-01 11:10:04 UTC  CROP  P20 P20_c01.jpg scan_box=1090,1998,1375,2065 size=700x165
2026-12-01 11:10:05 UTC  CROP  P21 P21_c01.jpg scan_box=799,2066,966,2130 size=700x268
2026-12-01 11:10:05 UTC  CROP  P21 P21_c02.jpg scan_box=968,2062,1117,2128 size=700x310
2026-12-01 11:10:06 UTC  CROP  P22 P22_c01.jpg scan_box=1275,2072,1374,2127 size=700x389
2026-12-01 11:10:06 UTC  CROP  P05 P05_c02.jpg scan_box=1023,404,1167,476 size=700x350
2026-12-01 11:10:07 UTC  CROP  P12 P12_c05.jpg scan_box=972,853,1044,917 size=700x622
2026-12-01 11:10:07 UTC  CROP  P12 P12_c06.jpg scan_box=758,853,898,955 size=700x510
2026-12-01 11:10:07 UTC  CROP  P17 P17_c04.jpg scan_box=794,1633,881,1696 size=700x507
2026-12-01 11:10:08 UTC  CROP  P17 P17_c05.jpg scan_box=1051,1641,1169,1692 size=700x303
2026-12-01 11:10:25 UTC  CROP  P12 P12_c07.jpg scan_box=1131,844,1296,932 size=700x373
2026-12-01 11:10:25 UTC  CROP  P12 P12_c08.jpg scan_box=1127,1019,1239,1092 size=700x456 on=G02
2026-12-01 11:10:25 UTC  CROP  P12 P12_c09.jpg scan_box=102,819,274,1124 size=395x700 on=page.jpg
2026-12-01 11:10:26 UTC  CROP  P17 P17_c06.jpg scan_box=1246,1625,1318,1713 size=573x700
2026-12-01 11:10:26 UTC  CROP  P14 P14_c02.jpg scan_box=1385,1168,1642,1224 size=700x153
2026-12-01 11:10:26 UTC  CROP  P14 P14_c03.jpg scan_box=266,1266,1626,1349 size=700x43
2026-12-01 11:10:27 UTC  CROP  P01 P01_c02.jpg scan_box=1018,213,1197,292 size=700x309
2026-12-01 11:10:27 UTC  CROP  P20 P20_c02.jpg scan_box=1355,2003,1588,2071 size=700x204
2026-12-01 11:10:59 UTC  READINGS  places=22 letters=39 seen_sha256=6b1e193f1508ea6022916a0c3aefa98f4daedff2d5060584917fcd2a0a2bbf09
2026-12-01 11:11:36 UTC  CROP  P02 P02_c02.jpg scan_box=1340,233,1639,311 size=700x183
2026-12-01 11:11:37 UTC  CROP  P15 P15_c02.jpg scan_box=705,1448,842,1499 size=700x261
2026-12-01 11:11:37 UTC  CROP  P17 P17_c07.jpg scan_box=1263,1626,1322,1665 size=700x463
2026-12-01 11:11:38 UTC  CROP  P21 P21_c03.jpg scan_box=968,2062,1044,2124 size=700x571
2026-12-01 11:11:38 UTC  CROP  P12 P12_c10.jpg scan_box=302,858,429,959 size=700x557
2026-12-01 11:11:39 UTC  CROP  P11 P11_c02.jpg scan_box=1224,676,1298,756 size=648x700
2026-12-01 11:12:20 UTC  APPLY  places=22 changed=14 page_sha256=98ed6205a2d658197c87881f71ad7553c00af0097058a9d5db36cdc57d86af14 answers_sha256=e60050b5ba4e65750dbc9f8384c5ebd0501cb1bb8b0cab8caa58d4a529cfa1cf unknown_commands=0
2026-12-01 11:12:30 UTC  APPLY  places=22 changed=14 page_sha256=9aaa18673bfefeaaa0c3c3228a45e286337b9c54daa8e5670f36a77f662d738f answers_sha256=4237ec6467b5afc2edb2187231204f57b3001e5ba9f8eaa337363d11dd6b19d2 unknown_commands=0
2026-12-01 11:12:46 UTC  DONE  all conditions hold
2026-12-01 11:25:42 UTC  DONE  all conditions hold
```
