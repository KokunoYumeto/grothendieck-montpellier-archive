# How the run worked: Q46_07_46_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_07_46_087

Page: cote 46, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 14:26:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:19:23 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=30
2026-12-03 14:21:01 UTC  CROP  P01 P01_c01.jpg scan_box=837,78,968,131 size=700x283
2026-12-03 14:21:01 UTC  CROP  P04 P04_c01.jpg scan_box=608,162,801,225 size=700x228
2026-12-03 14:21:01 UTC  CROP  P05 P05_c01.jpg scan_box=1410,124,1566,216 size=700x413
2026-12-03 14:21:01 UTC  CROP  P07 P07_c01.jpg scan_box=1295,255,1469,322 size=700x270
2026-12-03 14:21:01 UTC  CROP  P08 P08_c01.jpg scan_box=1021,339,1274,410 size=700x196
2026-12-03 14:21:01 UTC  CROP  P10 P10_c01.jpg scan_box=1426,348,1580,418 size=700x318
2026-12-03 14:21:02 UTC  CROP  P11 P11_c01.jpg scan_box=328,457,397,521 size=700x649
2026-12-03 14:21:02 UTC  CROP  P12 P12_c01.jpg scan_box=687,461,885,514 size=700x187
2026-12-03 14:21:02 UTC  CROP  P13 P13_c01.jpg scan_box=940,435,1017,509 size=700x673
2026-12-03 14:21:02 UTC  CROP  P14 P14_c01.jpg scan_box=999,422,1186,512 size=700x337
2026-12-03 14:21:02 UTC  CROP  P18 P18_c01.jpg scan_box=677,916,1447,1031 size=700x105
2026-12-03 14:21:02 UTC  CROP  P19 P19_c01.jpg scan_box=569,1043,801,1118 size=700x226
2026-12-03 14:21:02 UTC  CROP  P20 P20_c01.jpg scan_box=587,1159,685,1218 size=700x421
2026-12-03 14:21:03 UTC  CROP  P21 P21_c01.jpg scan_box=706,1212,1157,1303 size=700x141
2026-12-03 14:21:03 UTC  CROP  P22 P22_c01.jpg scan_box=1098,1342,1386,1442 size=700x243
2026-12-03 14:21:03 UTC  CROP  P23 P23_c01.jpg scan_box=700,1453,996,1527 size=700x175
2026-12-03 14:21:03 UTC  CROP  P25 P25_c01.jpg scan_box=1369,1584,1621,1648 size=700x178
2026-12-03 14:21:03 UTC  CROP  P27 P27_c01.jpg scan_box=1124,1626,1673,1735 size=700x139
2026-12-03 14:21:03 UTC  CROP  P28 P28_c01.jpg scan_box=1128,1645,1648,1717 size=700x97
2026-12-03 14:21:04 UTC  CROP  P29 P29_c01.jpg scan_box=650,1770,1250,1940 size=700x198
2026-12-03 14:21:04 UTC  CROP  P29 P29_c02.jpg scan_box=642,1945,1315,2039 size=700x98
2026-12-03 14:21:04 UTC  CROP  P30 P30_c01.jpg scan_box=396,1862,861,1952 size=700x135
2026-12-03 14:21:04 UTC  CROP  P31 P31_c01.jpg scan_box=1102,2121,1701,2204 size=700x97
2026-12-03 14:21:04 UTC  CROP  P32 P32_c01.jpg scan_box=27,519,393,1118 size=428x700 on=page.jpg
2026-12-03 14:22:42 UTC  READINGS  places=23 letters=44 seen_sha256=d5aaa982bf5846d17c8060c86d2688091f2c070b0653b726eda7e0ae02b0f530
2026-12-03 14:24:22 UTC  CROP  P19 P19_c02.jpg scan_box=384,1062,557,1121 size=700x239
2026-12-03 14:24:22 UTC  CROP  P21 P21_c02.jpg scan_box=698,1219,927,1309 size=700x275
2026-12-03 14:24:23 UTC  CROP  P31 P31_c02.jpg scan_box=417,2115,625,2206 size=700x306
2026-12-03 14:26:00 UTC  APPLY  places=23 changed=11 page_sha256=096336674e7a1a4bed7b36609e652f4bedd891f81754da39e0026669101a2c4c answers_sha256=f256c3757e5de21dcd29a119782078e97285b8a9935879f22e477f1332d26e1e unknown_commands=0
2026-12-03 14:26:00 UTC  DONE  all conditions hold
```
