# How the run worked: Q29_05_29_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_05_29_197

Page: cote 29, scan 197. Written by tools/done.py from out/progress.log, 2026-12-03 08:59:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 27 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 24 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:53:19 UTC  PLACES  places=33 pictures=5 his=6 placed_by_map=48
2026-12-03 08:54:29 UTC  CROP  P07 P07_c01.jpg scan_box=1266,160,1394,239 size=700x432
2026-12-03 08:54:29 UTC  CROP  P08 P08_c01.jpg scan_box=997,223,1255,313 size=700x244
2026-12-03 08:54:29 UTC  CROP  P10 P10_c01.jpg scan_box=723,287,1092,406 size=700x226
2026-12-03 08:54:29 UTC  CROP  P13 P13_c01.jpg scan_box=815,567,1135,639 size=700x158
2026-12-03 08:54:29 UTC  CROP  P14 P14_c01.jpg scan_box=506,748,705,811 size=700x222
2026-12-03 08:54:29 UTC  CROP  P15 P15_c01.jpg scan_box=722,740,926,820 size=700x275
2026-12-03 08:54:30 UTC  CROP  P16 P16_c01.jpg scan_box=1068,718,1147,787 size=700x611
2026-12-03 08:54:30 UTC  CROP  P18 P18_c01.jpg scan_box=400,810,739,887 size=700x159
2026-12-03 08:54:30 UTC  CROP  P19 P19_c01.jpg scan_box=809,805,1041,877 size=700x217
2026-12-03 08:54:30 UTC  CROP  P20 P20_c01.jpg scan_box=1117,797,1243,857 size=700x333
2026-12-03 08:54:30 UTC  CROP  P21 P21_c01.jpg scan_box=655,888,871,951 size=700x204
2026-12-03 08:54:30 UTC  CROP  P23 P23_c01.jpg scan_box=1304,844,1525,926 size=700x260
2026-12-03 08:54:30 UTC  CROP  P23 P23_c02.jpg scan_box=1429,850,1526,923 size=700x527
2026-12-03 08:54:30 UTC  CROP  P24 P24_c01.jpg scan_box=1146,923,1341,1025 size=700x366
2026-12-03 08:54:31 UTC  CROP  P26 P26_c01.jpg scan_box=1153,1008,1327,1094 size=700x346
2026-12-03 08:54:31 UTC  CROP  P27 P27_c01.jpg scan_box=964,1116,1231,1191 size=700x197
2026-12-03 08:54:31 UTC  CROP  P28 P28_c01.jpg scan_box=987,1194,1082,1277 size=700x612
2026-12-03 08:54:31 UTC  CROP  P35 P35_c01.jpg scan_box=1066,1659,1138,1743 size=600x700
2026-12-03 08:54:31 UTC  CROP  P40 P40_c01.jpg scan_box=1116,1833,1298,1911 size=700x300
2026-12-03 08:54:31 UTC  CROP  P41 P41_c01.jpg scan_box=1342,1812,1532,1895 size=700x306
2026-12-03 08:54:31 UTC  CROP  P42 P42_c01.jpg scan_box=303,1920,450,1957 size=700x176
2026-12-03 08:54:32 UTC  CROP  P43 P43_c01.jpg scan_box=490,1898,785,1973 size=700x178
2026-12-03 08:54:32 UTC  CROP  P44 P44_c01.jpg scan_box=787,1915,879,1963 size=700x365
2026-12-03 08:54:32 UTC  CROP  P45 P45_c01.jpg scan_box=267,1945,504,1999 size=700x159
2026-12-03 08:54:32 UTC  CROP  P46 P46_c01.jpg scan_box=1359,1960,1631,2027 size=700x172
2026-12-03 08:54:32 UTC  CROP  P47 P47_c01.jpg scan_box=297,2027,558,2116 size=700x239
2026-12-03 08:54:32 UTC  CROP  P48 P48_c01.jpg scan_box=694,2029,1242,2103 size=700x95
2026-12-03 08:55:37 UTC  CROP  P10 P10_c02.jpg scan_box=1006,302,1089,405 size=564x700
2026-12-03 08:55:37 UTC  CROP  P25 P25_c01.jpg scan_box=1322,948,1543,1018 size=700x222
2026-12-03 08:55:38 UTC  CROP  X01 X01_c01.jpg scan_box=1164,1202,1422,1298 size=700x260 on=G03
2026-12-03 08:56:54 UTC  READINGS  places=33 letters=65 seen_sha256=b948a4d2f4be3581175f985051ecf8ef976f3ade334807990d87abec1af3cbda
2026-12-03 08:57:46 UTC  CROP  P39 P39_c01.jpg scan_box=320,1821,638,1906 size=700x187
2026-12-03 08:57:46 UTC  CROP  P12 P12_c01.jpg scan_box=1421,486,1597,566 size=700x318
2026-12-03 08:57:46 UTC  CROP  P33 P33_c01.jpg scan_box=280,1577,480,1640 size=700x220
2026-12-03 08:59:39 UTC  APPLY  places=33 changed=6 page_sha256=8756532ccff81b5384fbde242ae2e5dbc8c2332798c5d17e03535a020f298742 answers_sha256=6ed23b01369a77f3f70ec0064645562cb5862c98b16ca39fa7202957e0626a20 unknown_commands=0
2026-12-03 08:59:40 UTC  DONE  all conditions hold
```
