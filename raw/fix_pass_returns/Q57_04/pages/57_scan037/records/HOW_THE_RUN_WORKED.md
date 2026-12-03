# How the run worked: Q57_04_57_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_04_57_037

Page: cote 57, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 12:03:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 9 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 11 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 16 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:55:06 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=33
2026-12-03 11:56:54 UTC  CROP  P01 P01_c01.jpg scan_box=356,56,423,126 size=670x700
2026-12-03 11:56:54 UTC  CROP  P02 P02_c01.jpg scan_box=1453,40,1660,132 size=700x311
2026-12-03 11:56:54 UTC  CROP  P02 P02_c02.jpg scan_box=224,126,566,196 size=700x143
2026-12-03 11:56:55 UTC  CROP  P04 P04_c01.jpg scan_box=1337,121,1673,244 size=700x256
2026-12-03 11:56:55 UTC  CROP  P04 P04_c02.jpg scan_box=273,194,815,284 size=700x116
2026-12-03 11:56:55 UTC  CROP  P04 P04_c03.jpg scan_box=760,198,1552,279 size=700x72
2026-12-03 11:56:55 UTC  CROP  P05 P05_c01.jpg scan_box=256,302,552,381 size=700x187
2026-12-03 11:56:55 UTC  CROP  P06 P06_c01.jpg scan_box=1345,319,1407,370 size=700x576
2026-12-03 11:56:55 UTC  CROP  P07 P07_c01.jpg scan_box=708,380,1074,441 size=700x117
2026-12-03 11:56:55 UTC  CROP  P08 P08_c01.jpg scan_box=835,538,939,615 size=700x518
2026-12-03 11:56:56 UTC  CROP  P09 P09_c01.jpg scan_box=298,586,906,683 size=700x112
2026-12-03 11:56:56 UTC  CROP  P09 P09_c02.jpg scan_box=905,608,1261,680 size=700x142
2026-12-03 11:56:56 UTC  CROP  P10 P10_c01.jpg scan_box=987,705,1091,759 size=700x363
2026-12-03 11:56:56 UTC  CROP  P11 P11_c01.jpg scan_box=308,817,604,885 size=700x161
2026-12-03 11:56:56 UTC  CROP  P12 P12_c01.jpg scan_box=590,905,729,965 size=700x302
2026-12-03 11:56:56 UTC  CROP  P13 P13_c01.jpg scan_box=1266,888,1315,973 size=404x700
2026-12-03 11:56:56 UTC  CROP  P14 P14_c01.jpg scan_box=272,1001,500,1070 size=700x212
2026-12-03 11:56:57 UTC  CROP  P17 P17_c01.jpg scan_box=274,1089,385,1145 size=700x353
2026-12-03 11:57:06 UTC  CROP  P18 P18_c01.jpg scan_box=659,1075,847,1152 size=700x287
2026-12-03 11:57:06 UTC  CROP  P18 P18_c02.jpg scan_box=967,1063,1434,1184 size=700x181
2026-12-03 11:57:06 UTC  CROP  P19 P19_c01.jpg scan_box=805,1213,1149,1325 size=700x228
2026-12-03 11:57:06 UTC  CROP  P20 P20_c01.jpg scan_box=316,1419,374,1513 size=432x700
2026-12-03 11:57:06 UTC  CROP  P24 P24_c01.jpg scan_box=788,1487,1053,1558 size=700x188
2026-12-03 11:57:07 UTC  CROP  P25 P25_c01.jpg scan_box=1442,1508,1655,1575 size=700x220
2026-12-03 11:57:07 UTC  CROP  P27 P27_c01.jpg scan_box=317,1711,572,1792 size=700x222
2026-12-03 11:57:07 UTC  CROP  P28 P28_c01.jpg scan_box=732,1715,922,1789 size=700x273
2026-12-03 11:57:07 UTC  CROP  P29 P29_c01.jpg scan_box=1416,1883,1653,1964 size=700x239
2026-12-03 11:57:07 UTC  CROP  P30 P30_c01.jpg scan_box=536,1968,808,2050 size=700x211
2026-12-03 11:57:07 UTC  CROP  P31 P31_c01.jpg scan_box=1320,1974,1572,2044 size=700x194
2026-12-03 11:57:08 UTC  CROP  P32 P32_c01.jpg scan_box=1174,2041,1457,2099 size=700x143
2026-12-03 11:57:08 UTC  CROP  P32 P32_c02.jpg scan_box=1452,2032,1659,2106 size=700x250
2026-12-03 11:57:08 UTC  CROP  P33 P33_c01.jpg scan_box=1073,2098,1323,2133 size=700x98
2026-12-03 11:57:08 UTC  CROP  P33 P33_c02.jpg scan_box=1324,2098,1572,2133 size=700x99
2026-12-03 11:57:08 UTC  CROP  P35 P35_c01.jpg scan_box=80,2011,345,2098 size=700x230 on=G06
2026-12-03 11:58:19 UTC  CROP  P04 P04_c04.jpg scan_box=629,185,795,241 size=700x236
2026-12-03 11:58:19 UTC  CROP  P33 P33_c03.jpg scan_box=1292,2081,1586,2138 size=700x136
2026-12-03 11:58:20 UTC  CROP  P18 P18_c03.jpg scan_box=1073,1057,1177,1185 size=569x700
2026-12-03 11:59:33 UTC  READINGS  places=30 letters=60 seen_sha256=606926f99bb2a1c33ad86ba928dafa0e450fac00ecf93478a087fdc62f6c7ce7
2026-12-03 12:03:31 UTC  APPLY  places=30 changed=10 page_sha256=791860f6fba80b74e9a4a702afd65f9b277e73e7c2201a0672121c0614162e25 answers_sha256=513cede06807652c3b863f8699c5cdb5fc717fed073084bb834b17971257f16e unknown_commands=0
2026-12-03 12:03:32 UTC  DONE  all conditions hold
```
