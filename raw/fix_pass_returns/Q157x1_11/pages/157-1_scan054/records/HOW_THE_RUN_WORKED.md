# How the run worked: Q157x1_11_157-1_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_11_157-1_054

Page: cote 157-1, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:21 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=29
2026-12-03 15:23:14 UTC  CROP  P01 P01_c01.jpg scan_box=331,74,453,151 size=700x442
2026-12-03 15:23:14 UTC  CROP  P02 P02_c01.jpg scan_box=612,174,786,265 size=700x366
2026-12-03 15:23:15 UTC  CROP  P02 P02_c02.jpg scan_box=892,170,1096,267 size=700x333
2026-12-03 15:23:15 UTC  CROP  P03 P03_c01.jpg scan_box=780,443,1027,522 size=700x224
2026-12-03 15:23:15 UTC  CROP  P04 P04_c01.jpg scan_box=890,576,1247,683 size=700x210
2026-12-03 15:23:15 UTC  CROP  P05 P05_c01.jpg scan_box=945,700,1088,804 size=700x509
2026-12-03 15:23:16 UTC  CROP  P08 P08_c01.jpg scan_box=372,1035,569,1120 size=700x302
2026-12-03 15:23:16 UTC  CROP  P09 P09_c01.jpg scan_box=665,1112,951,1193 size=700x198
2026-12-03 15:23:16 UTC  CROP  P10 P10_c01.jpg scan_box=158,1219,460,1365 size=700x338
2026-12-03 15:23:17 UTC  CROP  P10 P10_c02.jpg scan_box=440,1205,708,1354 size=700x389
2026-12-03 15:23:17 UTC  CROP  P11 P11_c01.jpg scan_box=475,1353,728,1460 size=700x296
2026-12-03 15:23:17 UTC  CROP  P12 P12_c01.jpg scan_box=1091,1538,1346,1624 size=700x236
2026-12-03 15:23:17 UTC  CROP  P13 P13_c01.jpg scan_box=1337,1681,1555,1761 size=700x257
2026-12-03 15:23:18 UTC  CROP  P15 P15_c01.jpg scan_box=893,1764,1037,1841 size=700x374
2026-12-03 15:23:18 UTC  CROP  P17 P17_c01.jpg scan_box=954,1838,1279,1914 size=700x164
2026-12-03 15:23:18 UTC  CROP  P18 P18_c01.jpg scan_box=448,1924,673,2044 size=700x373
2026-12-03 15:23:19 UTC  CROP  P18 P18_c02.jpg scan_box=629,1920,983,2028 size=700x214
2026-12-03 15:23:19 UTC  CROP  P19 P19_c01.jpg scan_box=1371,1915,1498,1986 size=700x391
2026-12-03 15:23:19 UTC  CROP  P20 P20_c01.jpg scan_box=239,2041,357,2119 size=700x463
2026-12-03 15:23:20 UTC  CROP  P23 P23_c01.jpg scan_box=361,2167,482,2239 size=700x417
2026-12-03 15:23:20 UTC  CROP  P24 P24_c01.jpg scan_box=364,2235,441,2303 size=700x618
2026-12-03 15:23:20 UTC  CROP  P25 P25_c01.jpg scan_box=1269,2203,1681,2282 size=700x134
2026-12-03 15:23:20 UTC  CROP  P26 P26_c01.jpg scan_box=866,2255,1161,2320 size=700x154
2026-12-03 15:23:21 UTC  CROP  P27 P27_c01.jpg scan_box=1148,2253,1287,2312 size=700x297
2026-12-03 15:23:21 UTC  CROP  P28 P28_c01.jpg scan_box=1444,2260,1616,2318 size=700x236
2026-12-03 15:23:21 UTC  CROP  P29 P29_c01.jpg scan_box=322,2304,684,2358 size=700x104
2026-12-03 15:26:32 UTC  READINGS  places=23 letters=23 seen_sha256=a854fb7a0b5e38ae382f29c37448ca6f78baa9d4641c57be49491628ee832852
2026-12-03 15:28:27 UTC  CROP  P18 P18_c03.jpg scan_box=635,1929,709,2018 size=582x700
2026-12-03 15:28:27 UTC  CROP  P28 P28_c02.jpg scan_box=1311,2256,1623,2324 size=700x153
2026-12-03 15:28:28 UTC  CROP  P06 P06_c01.jpg scan_box=1381,806,1652,876 size=700x181 on=G02
2026-12-03 15:31:47 UTC  APPLY  places=23 changed=17 page_sha256=3a0b33eaf936ab3b02ac0bcd522a4db08db1803e0dad33774fd3693affb234df answers_sha256=43c47d8f70fe789e09cc358987112806cfc5eccb9746cd5dd66e9de195f72d28 unknown_commands=0
2026-12-03 15:31:47 UTC  DONE  all conditions hold
```
