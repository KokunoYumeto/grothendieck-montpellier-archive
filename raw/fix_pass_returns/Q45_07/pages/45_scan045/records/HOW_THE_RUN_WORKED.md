# How the run worked: Q45_07_45_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_07_45_045

Page: cote 45, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 20:52:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 9 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:45 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=39
2026-12-03 20:41:55 UTC  CROP  P02 P02_c01.jpg scan_box=501,176,684,264 size=700x337
2026-12-03 20:41:55 UTC  CROP  P04 P04_c01.jpg scan_box=1324,194,1519,289 size=700x341
2026-12-03 20:41:55 UTC  CROP  P05 P05_c01.jpg scan_box=1579,217,1668,281 size=700x503
2026-12-03 20:41:56 UTC  CROP  P06 P06_c01.jpg scan_box=292,243,907,299 size=700x64
2026-12-03 20:41:56 UTC  CROP  P08 P08_c01.jpg scan_box=1366,266,1631,392 size=700x333
2026-12-03 20:41:56 UTC  CROP  P10 P10_c01.jpg scan_box=278,377,433,506 size=700x583
2026-12-03 20:41:56 UTC  CROP  P11 P11_c01.jpg scan_box=985,390,1261,489 size=700x251
2026-12-03 20:41:56 UTC  CROP  P13 P13_c01.jpg scan_box=1476,388,1612,485 size=700x499
2026-12-03 20:41:56 UTC  CROP  P15 P15_c01.jpg scan_box=395,519,746,586 size=700x134
2026-12-03 20:41:56 UTC  CROP  P18 P18_c01.jpg scan_box=1117,528,1632,625 size=700x132
2026-12-03 20:41:56 UTC  CROP  P20 P20_c01.jpg scan_box=744,798,855,885 size=700x549
2026-12-03 20:41:56 UTC  CROP  P21 P21_c01.jpg scan_box=825,798,1263,886 size=700x141
2026-12-03 20:41:56 UTC  CROP  P23 P23_c01.jpg scan_box=939,929,1470,1031 size=700x134
2026-12-03 20:41:56 UTC  CROP  P24 P24_c01.jpg scan_box=915,1033,1202,1141 size=700x263
2026-12-03 20:42:10 UTC  CROP  P25 P25_c01.jpg scan_box=1192,1027,1552,1151 size=700x241
2026-12-03 20:42:10 UTC  CROP  P26 P26_c01.jpg scan_box=1409,1112,1572,1211 size=700x425
2026-12-03 20:42:10 UTC  CROP  P28 P28_c01.jpg scan_box=1313,1307,1624,1403 size=700x216
2026-12-03 20:42:10 UTC  CROP  P30 P30_c01.jpg scan_box=400,1492,658,1598 size=700x288
2026-12-03 20:42:10 UTC  CROP  P32 P32_c01.jpg scan_box=404,1604,681,1699 size=700x240
2026-12-03 20:42:11 UTC  CROP  P35 P35_c01.jpg scan_box=1041,1594,1183,1681 size=700x429
2026-12-03 20:42:11 UTC  CROP  P36 P36_c01.jpg scan_box=1205,1581,1390,1678 size=700x367
2026-12-03 20:42:11 UTC  CROP  P37 P37_c01.jpg scan_box=1448,1662,1630,1760 size=700x377
2026-12-03 20:42:11 UTC  CROP  P37 P37_c02.jpg scan_box=387,1767,774,1841 size=700x134
2026-12-03 20:42:11 UTC  CROP  P38 P38_c01.jpg scan_box=1183,1752,1375,1835 size=700x303
2026-12-03 20:42:11 UTC  CROP  P39 P39_c01.jpg scan_box=694,1826,1180,1913 size=700x125
2026-12-03 20:42:11 UTC  CROP  P39 P39_c02.jpg scan_box=653,1917,1159,2107 size=700x263
2026-12-03 20:42:11 UTC  CROP  P40 P40_c01.jpg scan_box=1477,25,1674,275 size=552x700 on=G01
2026-12-03 20:42:11 UTC  CROP  P41 P41_c01.jpg scan_box=34,1108,386,1548 size=560x700 on=page.jpg
2026-12-03 20:42:11 UTC  CROP  P42 P42_c01.jpg scan_box=34,1543,390,1934 size=637x700 on=page.jpg
2026-12-03 20:42:31 UTC  CROP  P39 P39_c03.jpg scan_box=1177,1836,1601,1988 size=700x251
2026-12-03 20:43:12 UTC  READINGS  places=27 letters=51 seen_sha256=7e750b0c7a37d94588cd4a998ccd32babcf6f3e82d3fa0c5eeb2c7054ccff6ee
2026-12-03 20:44:27 UTC  APPLY  places=27 changed=11 page_sha256=8128a12c38c2900e91890c4c024776d16cbd1860f4856ebca90d32311d08ebf1 answers_sha256=21826f7c46b096b71d7d476598e506f1e634eb2ace04fa286224ce0ccb2cdfbd unknown_commands=0
2026-12-03 20:44:27 UTC  DONE  all conditions hold
2026-12-03 20:52:57 UTC  DONE  all conditions hold
```
