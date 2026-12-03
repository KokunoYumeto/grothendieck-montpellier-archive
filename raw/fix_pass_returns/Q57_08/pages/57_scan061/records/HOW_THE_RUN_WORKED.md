# How the run worked: Q57_08_57_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_08_57_061

Page: cote 57, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 08:59:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 5 |
| SKELETON | 10 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 16 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:53:57 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=38
2026-12-03 08:55:04 UTC  CROP  P02 P02_c01.jpg scan_box=906,86,985,150 size=700x567
2026-12-03 08:55:04 UTC  CROP  P03 P03_c01.jpg scan_box=1382,181,1649,258 size=700x202
2026-12-03 08:55:05 UTC  CROP  P04 P04_c01.jpg scan_box=433,261,611,320 size=700x232
2026-12-03 08:55:05 UTC  CROP  P05 P05_c01.jpg scan_box=1276,256,1535,318 size=700x168
2026-12-03 08:55:05 UTC  CROP  P06 P06_c01.jpg scan_box=311,362,537,424 size=700x192
2026-12-03 08:55:05 UTC  CROP  P08 P08_c01.jpg scan_box=1337,448,1425,507 size=700x469
2026-12-03 08:55:05 UTC  CROP  P09 P09_c01.jpg scan_box=480,530,608,595 size=700x355
2026-12-03 08:55:05 UTC  CROP  P11 P11_c01.jpg scan_box=810,533,870,590 size=700x665
2026-12-03 08:55:06 UTC  CROP  P12 P12_c01.jpg scan_box=1527,528,1655,601 size=700x399
2026-12-03 08:55:06 UTC  CROP  P13 P13_c01.jpg scan_box=325,638,446,687 size=700x283
2026-12-03 08:55:06 UTC  CROP  P15 P15_c01.jpg scan_box=1203,610,1637,670 size=700x97
2026-12-03 08:55:06 UTC  CROP  P16 P16_c01.jpg scan_box=683,698,778,761 size=700x464
2026-12-03 08:55:06 UTC  CROP  P19 P19_c01.jpg scan_box=992,769,1257,828 size=700x156
2026-12-03 08:55:06 UTC  CROP  P20 P20_c01.jpg scan_box=706,933,1237,1017 size=700x111
2026-12-03 08:55:07 UTC  CROP  P21 P21_c01.jpg scan_box=329,998,656,1081 size=700x178
2026-12-03 08:55:07 UTC  CROP  P22 P22_c01.jpg scan_box=1247,1012,1330,1064 size=700x439
2026-12-03 08:55:07 UTC  CROP  P24 P24_c01.jpg scan_box=859,1173,956,1222 size=700x354
2026-12-03 08:55:07 UTC  CROP  P25 P25_c01.jpg scan_box=1021,1157,1279,1228 size=700x193
2026-12-03 08:55:07 UTC  CROP  P26 P26_c01.jpg scan_box=1428,1152,1653,1234 size=700x255
2026-12-03 08:55:07 UTC  CROP  P27 P27_c01.jpg scan_box=397,1238,998,1317 size=700x92
2026-12-03 08:55:07 UTC  CROP  P28 P28_c01.jpg scan_box=1042,1220,1161,1278 size=700x341
2026-12-03 08:55:08 UTC  CROP  P29 P29_c01.jpg scan_box=1567,1219,1662,1277 size=700x427
2026-12-03 08:55:08 UTC  CROP  P30 P30_c01.jpg scan_box=372,1313,596,1399 size=700x269
2026-12-03 08:55:08 UTC  CROP  P30 P30_c02.jpg scan_box=553,1319,908,1393 size=700x146
2026-12-03 08:55:08 UTC  CROP  P30 P30_c03.jpg scan_box=1253,1321,1673,1395 size=700x123
2026-12-03 08:55:08 UTC  CROP  P30 P30_c04.jpg scan_box=819,1396,1672,1490 size=700x77
2026-12-03 08:55:08 UTC  CROP  P30 P30_c05.jpg scan_box=508,1488,866,1570 size=700x160
2026-12-03 08:55:08 UTC  CROP  P30 P30_c06.jpg scan_box=513,1548,1152,1634 size=700x94
2026-12-03 08:55:09 UTC  CROP  P30 P30_c07.jpg scan_box=548,1772,673,1864 size=700x515 on=G06
2026-12-03 08:55:09 UTC  CROP  P33 P33_c01.jpg scan_box=381,1982,754,2074 size=700x173
2026-12-03 08:55:09 UTC  CROP  P34 P34_c01.jpg scan_box=789,1957,930,2051 size=700x467
2026-12-03 08:55:09 UTC  CROP  P35 P35_c01.jpg scan_box=151,2022,660,2124 size=700x140
2026-12-03 08:55:09 UTC  CROP  P36 P36_c01.jpg scan_box=604,2048,726,2129 size=700x465
2026-12-03 08:55:09 UTC  CROP  P37 P37_c01.jpg scan_box=1108,2035,1259,2089 size=700x250
2026-12-03 08:55:10 UTC  CROP  P38 P38_c01.jpg scan_box=1357,2019,1615,2104 size=700x231
2026-12-03 08:56:18 UTC  CROP  P30 P30_c08.jpg scan_box=1432,1390,1679,1502 size=700x317
2026-12-03 08:57:10 UTC  READINGS  places=33 letters=66 seen_sha256=1c4c6b2ad0da8c547766253a4c477598f571df7d06b5eb92a9d660247777bca5
2026-12-03 08:59:42 UTC  APPLY  places=33 changed=13 page_sha256=18c3d450a8759f56f1535ca551272c25c4be74785e3cca62456823b6fec58bbb answers_sha256=b4a86f5889aceeaa1a80a3f91317c66ea484241d3e06c3dd936f8bf0f5a04c18 unknown_commands=0
2026-12-03 08:59:42 UTC  DONE  all conditions hold
```
