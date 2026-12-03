# How the run worked: Q156x9_01_156-9_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_01_156-9_006

Page: cote 156-9, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 09:27:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: X01 (none).

## The log

```
2026-12-03 09:16:50 UTC  PLACES  places=31 pictures=8 his=0 placed_by_map=39
2026-12-03 09:18:35 UTC  CROP  P01 P01_c01.jpg scan_box=739,20,943,83 size=700x216
2026-12-03 09:18:35 UTC  CROP  P02 P02_c01.jpg scan_box=852,75,920,150 size=635x700
2026-12-03 09:18:35 UTC  CROP  P03 P03_c01.jpg scan_box=633,155,751,222 size=700x397
2026-12-03 09:18:36 UTC  CROP  P04 P04_c01.jpg scan_box=801,205,1184,422 size=700x397
2026-12-03 09:18:36 UTC  CROP  P04 P04_c02.jpg scan_box=1173,340,1510,419 size=700x164
2026-12-03 09:18:36 UTC  CROP  P05 P05_c01.jpg scan_box=818,398,1064,498 size=700x285
2026-12-03 09:18:36 UTC  CROP  P05 P05_c02.jpg scan_box=1312,377,1565,468 size=700x252
2026-12-03 09:18:36 UTC  CROP  P06 P06_c01.jpg scan_box=1185,531,1366,599 size=700x263
2026-12-03 09:18:36 UTC  CROP  P09 P09_c01.jpg scan_box=396,877,722,992 size=700x247
2026-12-03 09:18:36 UTC  CROP  P10 P10_c01.jpg scan_box=953,960,1246,1038 size=700x186
2026-12-03 09:18:37 UTC  CROP  P11 P11_c01.jpg scan_box=1251,947,1660,1029 size=700x140
2026-12-03 09:18:37 UTC  CROP  P12 P12_c01.jpg scan_box=1247,1035,1589,1119 size=700x172
2026-12-03 09:18:37 UTC  CROP  P13 P13_c01.jpg scan_box=255,1129,743,1235 size=700x152
2026-12-03 09:18:37 UTC  CROP  P13 P13_c02.jpg scan_box=1027,1105,1587,1220 size=700x144
2026-12-03 09:18:37 UTC  CROP  P14 P14_c01.jpg scan_box=521,1119,1086,1188 size=700x85
2026-12-03 09:18:37 UTC  CROP  P15 P15_c01.jpg scan_box=226,1163,932,1245 size=700x81
2026-12-03 09:18:37 UTC  CROP  P16 P16_c01.jpg scan_box=1324,1212,1665,1302 size=700x185
2026-12-03 09:18:37 UTC  CROP  P16 P16_c02.jpg scan_box=415,1228,944,1333 size=700x139
2026-12-03 09:18:38 UTC  CROP  P20 P20_c01.jpg scan_box=277,1419,572,1501 size=700x195
2026-12-03 09:18:38 UTC  CROP  P22 P22_c01.jpg scan_box=733,1585,1501,1670 size=700x77
2026-12-03 09:18:38 UTC  CROP  P23 P23_c01.jpg scan_box=1138,1684,1310,1757 size=700x297
2026-12-03 09:18:38 UTC  CROP  P24 P24_c01.jpg scan_box=1325,1676,1491,1757 size=700x342
2026-12-03 09:18:38 UTC  CROP  P25 P25_c01.jpg scan_box=778,1740,989,1817 size=700x255
2026-12-03 09:18:38 UTC  CROP  P26 P26_c01.jpg scan_box=995,1728,1212,1810 size=700x265
2026-12-03 09:18:38 UTC  CROP  P29 P29_c01.jpg scan_box=1055,1796,1584,1893 size=700x128
2026-12-03 09:18:38 UTC  CROP  P30 P30_c01.jpg scan_box=816,1886,1005,1951 size=700x241
2026-12-03 09:18:39 UTC  CROP  P31 P31_c01.jpg scan_box=1002,1877,1183,1941 size=700x248
2026-12-03 09:18:39 UTC  CROP  P32 P32_c01.jpg scan_box=643,1988,843,2070 size=700x287
2026-12-03 09:18:39 UTC  CROP  P33 P33_c01.jpg scan_box=864,1967,1087,2058 size=700x286
2026-12-03 09:18:39 UTC  CROP  P34 P34_c01.jpg scan_box=443,2117,929,2225 size=700x156
2026-12-03 09:18:39 UTC  CROP  P35 P35_c01.jpg scan_box=1289,2107,1664,2208 size=700x189
2026-12-03 09:18:39 UTC  CROP  P36 P36_c01.jpg scan_box=1098,2216,1253,2294 size=700x352
2026-12-03 09:18:39 UTC  CROP  P37 P37_c01.jpg scan_box=1330,2211,1512,2292 size=700x312
2026-12-03 09:18:40 UTC  CROP  P39 P39_c01.jpg scan_box=1182,2283,1575,2339 size=700x100
2026-12-03 09:18:40 UTC  CROP  P40 P40_c01.jpg scan_box=22,402,380,657 size=700x499
2026-12-03 09:20:21 UTC  READINGS  places=31 letters=61 seen_sha256=c73b23dba83a12bf7efd93f8f894838254009cef90e4378cec3627bca8bbb197
2026-12-03 09:20:38 UTC  CROP  P05 P05_c03.jpg scan_box=1049,468,1194,558 size=700x434 on=G03
2026-12-03 09:20:38 UTC  CROP  P22 P22_c02.jpg scan_box=1438,1561,1552,1673 size=700x688 on=G05
2026-12-03 09:20:38 UTC  CROP  P35 P35_c02.jpg scan_box=1495,2074,1687,2222 size=700x540 on=page.jpg
2026-12-03 09:20:38 UTC  CROP  P39 P39_c02.jpg scan_box=1423,2277,1520,2340 size=700x455 on=G07
2026-12-03 09:20:38 UTC  CROP  P40 P40_c02.jpg scan_box=238,294,523,475 size=700x445 on=M01
2026-12-03 09:24:52 UTC  APPLY  places=31 changed=19 page_sha256=1839984b0da4666cab85d4ba907e618bdfa149f3bf4588b65ba086a375c734e8 answers_sha256=c95d9694163894518f8284cbd942034d658f20fb81ff87b904fab9f7dea11a63 unknown_commands=0
2026-12-03 09:24:52 UTC  DONE  all conditions hold
2026-12-03 09:27:13 UTC  DONE  all conditions hold
```
