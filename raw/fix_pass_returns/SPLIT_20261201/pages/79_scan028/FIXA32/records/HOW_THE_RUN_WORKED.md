# How the run worked: FIXA32_79_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA32_79_028

Page: cote 79, scan 28. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:15:18 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=6
2026-12-01 15:16:02 UTC  CROP  P01 P01_c01.jpg scan_box=599,58,897,245 size=700x439
2026-12-01 15:16:02 UTC  CROP  P01 P01_c02.jpg scan_box=957,20,1375,151 size=700x219
2026-12-01 15:16:02 UTC  CROP  P01 P01_c03.jpg scan_box=1002,256,1329,342 size=700x184
2026-12-01 15:16:02 UTC  CROP  P02 P02_c01.jpg scan_box=603,386,1200,518 size=700x155
2026-12-01 15:16:02 UTC  CROP  P02 P02_c02.jpg scan_box=596,517,1186,628 size=700x132
2026-12-01 15:16:02 UTC  CROP  P02 P02_c03.jpg scan_box=592,625,1178,749 size=700x148
2026-12-01 15:16:02 UTC  CROP  P02 P02_c04.jpg scan_box=1217,436,1573,573 size=700x269
2026-12-01 15:16:03 UTC  CROP  P03 P03_c01.jpg scan_box=567,1060,1082,1222 size=700x220
2026-12-01 15:16:03 UTC  CROP  P03 P03_c02.jpg scan_box=1078,1044,1659,1188 size=700x173
2026-12-01 15:16:03 UTC  CROP  P04 P04_c01.jpg scan_box=452,1196,1206,1324 size=700x119
2026-12-01 15:16:03 UTC  CROP  P05 P05_c01.jpg scan_box=629,1332,1494,1545 size=700x172
2026-12-01 15:16:03 UTC  CROP  P06 P06_c01.jpg scan_box=626,1613,1168,1790 size=700x229
2026-12-01 15:16:03 UTC  CROP  P06 P06_c02.jpg scan_box=644,1782,1248,1926 size=700x167
2026-12-01 15:16:03 UTC  CROP  P06 P06_c03.jpg scan_box=648,1919,1297,2070 size=700x163
2026-12-01 15:16:03 UTC  CROP  P07 P07_c01.jpg scan_box=1308,1583,1381,1626 size=700x412
2026-12-01 15:16:03 UTC  CROP  P08 P08_c01.jpg scan_box=1374,1629,1437,1678 size=700x544
2026-12-01 15:16:03 UTC  CROP  P09 P09_c01.jpg scan_box=1320,1663,1387,1716 size=700x554
2026-12-01 15:16:04 UTC  CROP  P10 P10_c01.jpg scan_box=51,1105,348,1317 size=700x500 on=page.jpg
2026-12-01 15:16:04 UTC  CROP  P11 P11_c01.jpg scan_box=1083,2055,1631,2283 size=700x291 on=page.jpg
2026-12-01 15:16:04 UTC  CROP  P11 P11_c02.jpg scan_box=1247,1504,1567,1836 size=675x700 on=page.jpg
2026-12-01 15:16:24 UTC  CROP  P02 P02_c05.jpg scan_box=1114,413,1182,475 size=700x638
2026-12-01 15:16:24 UTC  CROP  P02 P02_c06.jpg scan_box=1091,510,1181,616 size=594x700
2026-12-01 15:16:24 UTC  CROP  P03 P03_c03.jpg scan_box=1063,1075,1276,1181 size=700x348
2026-12-01 15:16:24 UTC  CROP  P05 P05_c02.jpg scan_box=649,1451,964,1564 size=700x251
2026-12-01 15:16:24 UTC  CROP  P06 P06_c04.jpg scan_box=1121,1822,1252,1897 size=700x401
2026-12-01 15:16:24 UTC  CROP  P06 P06_c05.jpg scan_box=1162,1929,1276,2026 size=700x596
2026-12-01 15:16:24 UTC  CROP  P09 P09_c02.jpg scan_box=1291,1646,1389,1705 size=700x421
2026-12-01 15:16:24 UTC  CROP  P10 P10_c02.jpg scan_box=23,1105,332,1321 size=700x489 on=page.jpg
2026-12-01 15:16:24 UTC  CROP  P11 P11_c03.jpg scan_box=1167,2099,1619,2271 size=700x266 on=page.jpg
2026-12-01 15:17:13 UTC  READINGS  places=11 letters=22 seen_sha256=37f7be873dfff26f4dfa7606c65fbbeedc9f9aedaf032242b11019bb9e9eb428
2026-12-01 15:17:29 UTC  CROP  P05 P05_c03.jpg scan_box=698,1468,796,1538 size=700x500
2026-12-01 15:17:29 UTC  CROP  P06 P06_c06.jpg scan_box=980,1937,1068,2006 size=700x549
2026-12-01 15:17:29 UTC  CROP  P11 P11_c04.jpg scan_box=1259,2163,1387,2239 size=700x416 on=page.jpg
2026-12-01 15:17:29 UTC  CROP  P03 P03_c04.jpg scan_box=48,1082,243,1293 size=647x700
2026-12-01 15:18:18 UTC  APPLY  places=11 changed=5 page_sha256=3bafd897f39d75e5ffe5d7a2d825b75f1cd34a25b4a59caf410f734aa64a5a0f answers_sha256=2d368bc94322a92b5709ab641f50dd4e11f619ba6460f32b35d76dddb1149eca unknown_commands=0
2026-12-01 15:18:34 UTC  DONE  all conditions hold
2026-12-01 15:33:18 UTC  DONE  all conditions hold
```
