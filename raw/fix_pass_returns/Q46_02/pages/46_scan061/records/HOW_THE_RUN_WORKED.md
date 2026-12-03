# How the run worked: Q46_02_46_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_02_46_061

Page: cote 46, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 12:10:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:02:02 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=35
2026-12-03 12:03:32 UTC  CROP  P01 P01_c01.jpg scan_box=584,82,1068,163 size=700x117
2026-12-03 12:03:32 UTC  CROP  P03 P03_c01.jpg scan_box=510,158,590,246 size=636x700
2026-12-03 12:03:32 UTC  CROP  P04 P04_c01.jpg scan_box=601,166,765,240 size=700x316
2026-12-03 12:03:32 UTC  CROP  P06 P06_c01.jpg scan_box=257,257,419,341 size=700x363
2026-12-03 12:03:32 UTC  CROP  P07 P07_c01.jpg scan_box=679,259,962,333 size=700x183
2026-12-03 12:03:32 UTC  CROP  P08 P08_c01.jpg scan_box=1069,227,1656,322 size=700x113
2026-12-03 12:03:32 UTC  CROP  P09 P09_c01.jpg scan_box=828,417,911,497 size=700x675
2026-12-03 12:03:33 UTC  CROP  P11 P11_c01.jpg scan_box=1342,528,1514,596 size=700x277
2026-12-03 12:03:33 UTC  CROP  P12 P12_c01.jpg scan_box=1130,593,1211,686 size=610x700
2026-12-03 12:03:33 UTC  CROP  P13 P13_c01.jpg scan_box=276,752,343,831 size=594x700
2026-12-03 12:03:33 UTC  CROP  P14 P14_c01.jpg scan_box=782,732,1026,816 size=700x241
2026-12-03 12:03:33 UTC  CROP  P15 P15_c01.jpg scan_box=1021,843,1111,934 size=692x700
2026-12-03 12:03:33 UTC  CROP  P17 P17_c01.jpg scan_box=277,966,342,1049 size=548x700
2026-12-03 12:03:34 UTC  CROP  P21 P21_c01.jpg scan_box=1201,1247,1587,1316 size=700x125
2026-12-03 12:03:34 UTC  CROP  P23 P23_c01.jpg scan_box=795,1350,1421,1441 size=700x102
2026-12-03 12:03:34 UTC  CROP  P23 P23_c02.jpg scan_box=1396,1342,1610,1417 size=700x245
2026-12-03 12:03:34 UTC  CROP  P24 P24_c01.jpg scan_box=1561,1366,1717,1458 size=700x413
2026-12-03 12:03:34 UTC  CROP  P25 P25_c01.jpg scan_box=1062,1463,1440,1532 size=700x128
2026-12-03 12:04:15 UTC  CROP  P27 P27_c01.jpg scan_box=488,1618,835,1707 size=700x180
2026-12-03 12:04:16 UTC  CROP  P28 P28_c01.jpg scan_box=1042,1597,1172,1663 size=700x355
2026-12-03 12:04:16 UTC  CROP  P29 P29_c01.jpg scan_box=303,1826,648,1919 size=700x189
2026-12-03 12:04:16 UTC  CROP  P31 P31_c01.jpg scan_box=1066,1762,1632,1855 size=700x115
2026-12-03 12:04:16 UTC  CROP  P32 P32_c01.jpg scan_box=1331,1890,1455,1952 size=700x350
2026-12-03 12:04:16 UTC  CROP  P33 P33_c01.jpg scan_box=837,1959,1224,2029 size=700x127
2026-12-03 12:04:16 UTC  CROP  P34 P34_c01.jpg scan_box=608,2053,884,2134 size=700x205
2026-12-03 12:04:17 UTC  CROP  P34 P34_c02.jpg scan_box=880,2053,1299,2138 size=700x142
2026-12-03 12:04:17 UTC  CROP  P35 P35_c01.jpg scan_box=1344,2010,1676,2106 size=700x202
2026-12-03 12:04:17 UTC  CROP  P35 P35_c02.jpg scan_box=344,2139,812,2204 size=700x97
2026-12-03 12:04:17 UTC  CROP  P36 P36_c01.jpg scan_box=827,2118,1105,2191 size=700x184
2026-12-03 12:04:17 UTC  CROP  P36 P36_c02.jpg scan_box=1106,2111,1376,2192 size=700x210
2026-12-03 12:04:17 UTC  CROP  P36 P36_c03.jpg scan_box=1369,2113,1715,2205 size=700x186
2026-12-03 12:06:17 UTC  READINGS  places=26 letters=49 seen_sha256=66e0c238907e6f9084bed5b65081279b85562657f234cc9a425a8eb72df03856
2026-12-03 12:08:38 UTC  CROP  X01 X01_c01.jpg scan_box=1265,1935,1628,2016 size=700x156 on=G05
2026-12-03 12:10:20 UTC  APPLY  places=26 changed=18 page_sha256=76014c928535311bfebb9d82a3adf60f64b38175de820d7db7993e678b733ef6 answers_sha256=e80015e8558794fa75565a9ea8e951b637431d410610f2ba2ae6b3e69d0a82af unknown_commands=0
2026-12-03 12:10:20 UTC  DONE  all conditions hold
```
