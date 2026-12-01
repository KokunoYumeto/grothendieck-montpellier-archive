# How the run worked: FIXA83_77_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA83_77_101

Page: cote 77, scan 101. Written by tools/done.py from out/progress.log, 2026-12-01 15:25:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 5.

## The log

```
2026-12-01 15:21:48 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=14
2026-12-01 15:21:59 UTC  CROP  P01 P01_c01.jpg scan_box=370,47,850,142 size=700x139
2026-12-01 15:22:00 UTC  CROP  P01 P01_c02.jpg scan_box=543,143,870,233 size=700x193
2026-12-01 15:22:00 UTC  CROP  P01 P01_c03.jpg scan_box=930,147,1166,225 size=700x231
2026-12-01 15:22:00 UTC  CROP  P01 P01_c04.jpg scan_box=1156,146,1501,231 size=700x172
2026-12-01 15:22:00 UTC  CROP  P01 P01_c05.jpg scan_box=579,248,890,341 size=700x209
2026-12-01 15:22:00 UTC  CROP  P02 P02_c01.jpg scan_box=216,322,736,410 size=700x118
2026-12-01 15:22:00 UTC  CROP  P02 P02_c02.jpg scan_box=251,430,693,512 size=700x130
2026-12-01 15:22:00 UTC  CROP  P04 P04_c01.jpg scan_box=438,527,838,625 size=700x172
2026-12-01 15:22:00 UTC  CROP  P04 P04_c02.jpg scan_box=880,436,1209,624 size=700x400
2026-12-01 15:22:00 UTC  CROP  P04 P04_c03.jpg scan_box=1255,502,1488,625 size=700x370
2026-12-01 15:22:15 UTC  CROP  P06 P06_c01.jpg scan_box=443,705,874,804 size=700x161
2026-12-01 15:22:15 UTC  CROP  P07 P07_c01.jpg scan_box=385,829,637,899 size=700x194
2026-12-01 15:22:15 UTC  CROP  P07 P07_c02.jpg scan_box=634,790,1101,904 size=700x171
2026-12-01 15:22:15 UTC  CROP  P08 P08_c01.jpg scan_box=486,957,996,1078 size=700x166
2026-12-01 15:22:15 UTC  CROP  P08 P08_c02.jpg scan_box=905,907,1433,1062 size=700x205
2026-12-01 15:22:15 UTC  CROP  P08 P08_c03.jpg scan_box=717,1060,1198,1186 size=700x183
2026-12-01 15:22:15 UTC  CROP  P09 P09_c01.jpg scan_box=313,1224,901,1364 size=700x167
2026-12-01 15:22:15 UTC  CROP  P09 P09_c02.jpg scan_box=1155,1202,1498,1305 size=700x210
2026-12-01 15:22:15 UTC  CROP  P09 P09_c03.jpg scan_box=1385,1334,1654,1427 size=700x242
2026-12-01 15:22:15 UTC  CROP  P10 P10_c01.jpg scan_box=1124,1420,1500,1513 size=700x173
2026-12-01 15:22:15 UTC  CROP  P11 P11_c01.jpg scan_box=393,1531,716,1649 size=700x256
2026-12-01 15:22:37 UTC  CROP  P13 P13_c01.jpg scan_box=250,1624,650,1754 size=700x228
2026-12-01 15:22:37 UTC  CROP  P13 P13_c02.jpg scan_box=735,1587,1494,1727 size=700x129
2026-12-01 15:22:37 UTC  CROP  P15 P15_c01.jpg scan_box=1321,1706,1635,1800 size=700x210
2026-12-01 15:22:37 UTC  CROP  P16 P16_c01.jpg scan_box=611,1839,999,1942 size=700x186
2026-12-01 15:22:37 UTC  CROP  P16 P16_c02.jpg scan_box=1048,1857,1351,1959 size=700x236
2026-12-01 15:22:37 UTC  CROP  P16 P16_c03.jpg scan_box=1343,1818,1659,1925 size=700x237
2026-12-01 15:22:37 UTC  CROP  P17 P17_c01.jpg scan_box=1265,1926,1528,2014 size=700x234
2026-12-01 15:22:37 UTC  CROP  P17 P17_c02.jpg scan_box=1509,1932,1661,2027 size=700x438
2026-12-01 15:22:37 UTC  CROP  P18 P18_c01.jpg scan_box=498,1934,874,2032 size=700x182
2026-12-01 15:22:38 UTC  CROP  P18 P18_c02.jpg scan_box=873,1927,1220,2018 size=700x184
2026-12-01 15:22:38 UTC  CROP  P18 P18_c03.jpg scan_box=516,2003,1163,2092 size=700x96
2026-12-01 15:23:02 UTC  CROP  P18 P18_c04.jpg scan_box=539,2084,1054,2181 size=700x132
2026-12-01 15:23:02 UTC  CROP  P18 P18_c05.jpg scan_box=1029,2077,1316,2175 size=700x239
2026-12-01 15:23:02 UTC  CROP  P18 P18_c06.jpg scan_box=852,2152,1197,2256 size=700x211
2026-12-01 15:23:02 UTC  CROP  P18 P18_c07.jpg scan_box=1182,2134,1493,2233 size=700x223
2026-12-01 15:23:02 UTC  CROP  P09 P09_c04.jpg scan_box=1298,1209,1669,1317 size=700x204 on=G04
2026-12-01 15:23:02 UTC  CROP  P09 P09_c05.jpg scan_box=1141,1317,1400,1427 size=700x297 on=G04
2026-12-01 15:23:03 UTC  CROP  P08 P08_c04.jpg scan_box=607,960,786,1067 size=700x418
2026-12-01 15:23:03 UTC  CROP  P08 P08_c05.jpg scan_box=940,1045,1198,1181 size=700x369
2026-12-01 15:23:03 UTC  CROP  P01 P01_c06.jpg scan_box=773,251,875,313 size=700x425
2026-12-01 15:23:03 UTC  CROP  P16 P16_c04.jpg scan_box=1456,1830,1658,1939 size=700x378
2026-12-01 15:23:33 UTC  READINGS  places=14 letters=25 seen_sha256=594316947baec7bee86cba672878c367e0e38fd688317eecb2712bce7b94ae24
2026-12-01 15:24:55 UTC  APPLY  places=14 changed=5 page_sha256=8cbb9dbd8e208bee231b3f0b94b3d97991b0919cfe7e31f41f73cdde68e6d33c answers_sha256=3d7f9e550c9772d31a506f99dde7cadf36de52f4512b6cd3f3ce793d7832c259 unknown_commands=0
2026-12-01 15:25:06 UTC  DONE  all conditions hold
```
