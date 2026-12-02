# How the run worked: Q1_42_1_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_42_1_034

Page: cote 1, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 21 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:27:33 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=40
2026-12-02 08:28:54 UTC  CROP  P04 P04_c01.jpg scan_box=624,162,906,222 size=700x149
2026-12-02 08:28:54 UTC  CROP  P05 P05_c01.jpg scan_box=1120,166,1276,243 size=700x346
2026-12-02 08:28:55 UTC  CROP  P07 P07_c01.jpg scan_box=452,248,708,336 size=700x241
2026-12-02 08:28:55 UTC  CROP  P09 P09_c01.jpg scan_box=247,472,510,531 size=700x157
2026-12-02 08:28:55 UTC  CROP  P10 P10_c01.jpg scan_box=770,488,886,541 size=700x320
2026-12-02 08:28:55 UTC  CROP  P12 P12_c01.jpg scan_box=331,753,577,831 size=700x222
2026-12-02 08:28:55 UTC  CROP  P13 P13_c01.jpg scan_box=608,850,1332,951 size=700x98
2026-12-02 08:28:55 UTC  CROP  P15 P15_c01.jpg scan_box=1214,951,1390,1030 size=700x314
2026-12-02 08:28:56 UTC  CROP  P16 P16_c01.jpg scan_box=861,1040,1265,1154 size=700x198
2026-12-02 08:28:56 UTC  CROP  P16 P16_c02.jpg scan_box=1225,1080,1584,1172 size=700x179
2026-12-02 08:28:56 UTC  CROP  P17 P17_c01.jpg scan_box=1206,1154,1529,1232 size=700x169
2026-12-02 08:28:56 UTC  CROP  P18 P18_c01.jpg scan_box=338,1212,946,1308 size=700x111
2026-12-02 08:28:56 UTC  CROP  P19 P19_c01.jpg scan_box=233,1322,317,1367 size=700x375
2026-12-02 08:28:57 UTC  CROP  P21 P21_c01.jpg scan_box=1277,1325,1758,1441 size=700x169 on=page.jpg
2026-12-02 08:28:57 UTC  CROP  P21 P21_c02.jpg scan_box=273,1370,516,1446 size=700x219
2026-12-02 08:28:57 UTC  CROP  P23 P23_c01.jpg scan_box=1120,1575,1444,1671 size=700x207
2026-12-02 08:28:57 UTC  CROP  P25 P25_c01.jpg scan_box=372,1787,440,1837 size=700x515
2026-12-02 08:28:57 UTC  CROP  P27 P27_c01.jpg scan_box=1082,1772,1232,1849 size=700x359
2026-12-02 08:28:57 UTC  CROP  P28 P28_c01.jpg scan_box=645,1866,1047,1968 size=700x178
2026-12-02 08:28:57 UTC  CROP  P29 P29_c01.jpg scan_box=1029,2003,1455,2092 size=700x146
2026-12-02 08:28:58 UTC  CROP  P30 P30_c01.jpg scan_box=366,2108,671,2186 size=700x179
2026-12-02 08:28:58 UTC  CROP  P33 P33_c01.jpg scan_box=385,2262,561,2341 size=700x314
2026-12-02 08:28:58 UTC  CROP  P35 P35_c01.jpg scan_box=728,2354,915,2419 size=700x243
2026-12-02 08:28:58 UTC  CROP  P37 P37_c01.jpg scan_box=1548,2329,1748,2424 size=700x332
2026-12-02 08:28:58 UTC  CROP  P39 P39_c01.jpg scan_box=739,2424,1056,2511 size=700x192
2026-12-02 08:28:58 UTC  CROP  P40 P40_c01.jpg scan_box=810,2510,1011,2580 size=700x244
2026-12-02 08:30:33 UTC  READINGS  places=30 letters=59 seen_sha256=61f0cc420f65cbed1aef97985ff83e5e86c7d5152db107ce2f1ea13e4a4647d1
2026-12-02 08:32:18 UTC  CROP  X01 X01_c01.jpg scan_box=771,1143,1210,1231 size=700x140 on=G03
2026-12-02 08:32:18 UTC  CROP  P23 P23_c02.jpg scan_box=343,1648,671,1744 size=700x205
2026-12-02 08:32:19 UTC  CROP  P13 P13_c02.jpg scan_box=951,867,1293,943 size=700x156
2026-12-02 08:32:19 UTC  CROP  X02 X02_c01.jpg scan_box=1563,2331,1749,2431 size=700x376 on=G06
2026-12-02 08:32:19 UTC  CROP  P24 P24_c01.jpg scan_box=939,1674,1115,1758 size=700x334
2026-12-02 08:33:36 UTC  CROP  X01 X01_c02.jpg scan_box=487,1237,729,1323 size=700x249 on=G03
2026-12-02 08:33:37 UTC  CROP  X03 X03_c01.jpg scan_box=342,1877,503,1953 size=700x330 on=G05
2026-12-02 08:33:37 UTC  CROP  P21 P21_c03.jpg scan_box=297,1393,468,1435 size=700x172 on=G04
2026-12-02 08:34:19 UTC  CROP  X01 X01_c03.jpg scan_box=343,1879,505,1950 size=700x307 on=G05
2026-12-02 08:35:55 UTC  APPLY  places=30 changed=6 page_sha256=84cf7d93040d467d83db2e218acc7c589d3215d3d60bc454150fc1e0a3d50052 answers_sha256=6d6801653b520003f3acfee42d9f9c94a79488fa8265309a41d5642131a933e9 unknown_commands=0
2026-12-02 08:35:55 UTC  DONE  all conditions hold
2026-12-02 09:14:12 UTC  DONE  all conditions hold
```
