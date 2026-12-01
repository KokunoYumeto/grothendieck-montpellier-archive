# How the run worked: FIXA66_83_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_091

Page: cote 83, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:13:05 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=15
2026-12-01 15:13:26 UTC  CROP  P01 P01_c01.jpg scan_box=410,74,492,151 size=700x657
2026-12-01 15:13:26 UTC  CROP  P01 P01_c02.jpg scan_box=523,66,679,169 size=700x462
2026-12-01 15:13:26 UTC  CROP  P01 P01_c03.jpg scan_box=1174,44,1442,113 size=700x180
2026-12-01 15:13:26 UTC  CROP  P01 P01_c04.jpg scan_box=1164,111,1577,175 size=700x108
2026-12-01 15:13:26 UTC  CROP  P02 P02_c01.jpg scan_box=501,197,742,275 size=700x227
2026-12-01 15:13:26 UTC  CROP  P02 P02_c02.jpg scan_box=789,201,1085,281 size=700x189
2026-12-01 15:13:27 UTC  CROP  P02 P02_c03.jpg scan_box=1167,194,1373,273 size=700x268
2026-12-01 15:13:27 UTC  CROP  P02 P02_c04.jpg scan_box=1136,262,1489,338 size=700x151
2026-12-01 15:13:27 UTC  CROP  P03 P03_c01.jpg scan_box=550,348,754,434 size=700x295
2026-12-01 15:13:27 UTC  CROP  P04 P04_c01.jpg scan_box=226,683,360,773 size=700x470
2026-12-01 15:13:27 UTC  CROP  P04 P04_c02.jpg scan_box=582,681,1119,769 size=700x115
2026-12-01 15:13:27 UTC  CROP  P04 P04_c03.jpg scan_box=1144,672,1319,764 size=700x368
2026-12-01 15:13:27 UTC  CROP  P06 P06_c01.jpg scan_box=405,779,786,857 size=700x143
2026-12-01 15:13:27 UTC  CROP  P08 P08_c01.jpg scan_box=243,904,393,979 size=700x350
2026-12-01 15:13:27 UTC  CROP  P08 P08_c02.jpg scan_box=629,849,869,916 size=700x195
2026-12-01 15:13:27 UTC  CROP  P08 P08_c03.jpg scan_box=938,840,1303,918 size=700x150
2026-12-01 15:13:27 UTC  CROP  P08 P08_c04.jpg scan_box=875,935,1243,1008 size=700x139
2026-12-01 15:13:27 UTC  CROP  P08 P08_c05.jpg scan_box=1306,845,1475,924 size=700x327
2026-12-01 15:13:27 UTC  CROP  P09 P09_c01.jpg scan_box=1003,998,1409,1080 size=700x141
2026-12-01 15:13:27 UTC  CROP  P11 P11_c01.jpg scan_box=617,1276,925,1363 size=700x198
2026-12-01 15:13:27 UTC  CROP  P12 P12_c01.jpg scan_box=1047,1270,1359,1354 size=700x188
2026-12-01 15:13:27 UTC  CROP  P16 P16_c01.jpg scan_box=1144,1626,1216,1730 size=485x700
2026-12-01 15:13:27 UTC  CROP  P17 P17_c01.jpg scan_box=621,1753,757,1823 size=700x360
2026-12-01 15:13:27 UTC  CROP  P18 P18_c01.jpg scan_box=1147,1731,1276,1815 size=700x456
2026-12-01 15:13:27 UTC  CROP  P19 P19_c01.jpg scan_box=520,1966,885,2094 size=700x245
2026-12-01 15:13:27 UTC  CROP  P19 P19_c02.jpg scan_box=950,1943,1294,2060 size=700x238
2026-12-01 15:13:27 UTC  CROP  P20 P20_c01.jpg scan_box=640,2061,878,2144 size=700x244
2026-12-01 15:13:27 UTC  CROP  P22 P22_c01.jpg scan_box=1417,2043,1599,2129 size=700x331
2026-12-01 15:14:06 UTC  READINGS  places=15 letters=21 seen_sha256=e109b4dffa8e11a1b7fab3a9dde7dc0d36088e25b1b8d355f0b413d1ab7c962f
2026-12-01 15:14:31 UTC  CROP  P01 P01_c05.jpg scan_box=1344,123,1452,174 size=700x331
2026-12-01 15:14:31 UTC  CROP  P02 P02_c05.jpg scan_box=1230,201,1373,275 size=700x362
2026-12-01 15:14:31 UTC  CROP  P02 P02_c06.jpg scan_box=1368,265,1488,335 size=700x408
2026-12-01 15:14:31 UTC  CROP  P03 P03_c02.jpg scan_box=669,346,873,429 size=700x285
2026-12-01 15:14:31 UTC  CROP  P08 P08_c06.jpg scan_box=1174,934,1247,1000 size=700x633
2026-12-01 15:14:31 UTC  CROP  P09 P09_c02.jpg scan_box=255,1157,955,1274 size=700x117
2026-12-01 15:14:31 UTC  CROP  P09 P09_c03.jpg scan_box=1474,1006,1663,1095 size=700x330
2026-12-01 15:14:31 UTC  CROP  P20 P20_c02.jpg scan_box=812,2066,878,2128 size=700x658
2026-12-01 15:15:43 UTC  APPLY  places=15 changed=5 page_sha256=c6693733f172992b017d0c8df8c9a31af4f269923ae85bd27bc6036d90ddb42d answers_sha256=26b3018384a170a6128fe9f1c2fbd88f7a2816de14918c52121998b882243ab1 unknown_commands=0
2026-12-01 15:15:47 UTC  DONE  all conditions hold
2026-12-01 15:43:54 UTC  DONE  all conditions hold
```
