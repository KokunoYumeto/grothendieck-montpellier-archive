# How the run worked: Q93_32_93_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_32_93_129

Page: cote 93, scan 129. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 9 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:49 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=43
2026-12-02 09:07:23 UTC  CROP  P01 P01_c01.jpg scan_box=1105,68,1198,128 size=700x452
2026-12-02 09:07:24 UTC  CROP  P02 P02_c01.jpg scan_box=249,260,320,323 size=700x621
2026-12-02 09:07:24 UTC  CROP  P03 P03_c01.jpg scan_box=408,246,678,325 size=700x205
2026-12-02 09:07:24 UTC  CROP  P04 P04_c01.jpg scan_box=942,248,1148,337 size=700x302
2026-12-02 09:07:24 UTC  CROP  P05 P05_c01.jpg scan_box=229,343,302,398 size=700x527
2026-12-02 09:07:24 UTC  CROP  P06 P06_c01.jpg scan_box=829,393,1052,461 size=700x213
2026-12-02 09:07:24 UTC  CROP  P07 P07_c01.jpg scan_box=408,475,516,539 size=700x415
2026-12-02 09:07:25 UTC  CROP  P08 P08_c01.jpg scan_box=956,494,1315,616 size=700x238
2026-12-02 09:07:25 UTC  CROP  P09 P09_c01.jpg scan_box=256,693,355,759 size=700x467
2026-12-02 09:07:25 UTC  CROP  P12 P12_c01.jpg scan_box=775,761,853,823 size=700x556
2026-12-02 09:07:25 UTC  CROP  P13 P13_c01.jpg scan_box=969,758,1156,822 size=700x240
2026-12-02 09:07:25 UTC  CROP  P15 P15_c01.jpg scan_box=254,924,529,990 size=700x168
2026-12-02 09:07:25 UTC  CROP  P16 P16_c01.jpg scan_box=749,919,1487,998 size=700x75
2026-12-02 09:07:26 UTC  CROP  P17 P17_c01.jpg scan_box=328,1346,599,1431 size=700x220 on=G03
2026-12-02 09:07:26 UTC  CROP  P18 P18_c01.jpg scan_box=321,953,1008,1034 size=700x83
2026-12-02 09:07:26 UTC  CROP  P19 P19_c01.jpg scan_box=403,993,1428,1059 size=700x45
2026-12-02 09:07:26 UTC  CROP  P20 P20_c01.jpg scan_box=267,1157,530,1229 size=700x192
2026-12-02 09:07:26 UTC  CROP  P21 P21_c01.jpg scan_box=550,1151,693,1226 size=700x367
2026-12-02 09:07:27 UTC  CROP  P22 P22_c01.jpg scan_box=719,1151,953,1224 size=700x218
2026-12-02 09:07:27 UTC  CROP  P24 P24_c01.jpg scan_box=1160,1138,1450,1209 size=700x171
2026-12-02 09:07:27 UTC  CROP  P25 P25_c01.jpg scan_box=967,1230,1178,1295 size=700x216
2026-12-02 09:07:27 UTC  CROP  P26 P26_c01.jpg scan_box=262,1306,703,1376 size=700x111
2026-12-02 09:07:27 UTC  CROP  P27 P27_c01.jpg scan_box=607,1360,871,1430 size=700x186
2026-12-02 09:07:27 UTC  CROP  P29 P29_c01.jpg scan_box=1170,1392,1364,1464 size=700x260
2026-12-02 09:07:28 UTC  CROP  P30 P30_c01.jpg scan_box=263,1501,426,1603 size=700x438
2026-12-02 09:07:28 UTC  CROP  P31 P31_c01.jpg scan_box=647,1492,972,1576 size=700x181
2026-12-02 09:07:28 UTC  CROP  P35 P35_c01.jpg scan_box=400,1676,797,1789 size=700x199
2026-12-02 09:07:28 UTC  CROP  P37 P37_c01.jpg scan_box=1164,1769,1372,1851 size=700x276
2026-12-02 09:07:28 UTC  CROP  P39 P39_c01.jpg scan_box=256,1997,606,2045 size=700x96 on=G05
2026-12-02 09:07:29 UTC  CROP  P40 P40_c01.jpg scan_box=604,1985,663,2043 size=700x688 on=G05
2026-12-02 09:07:29 UTC  CROP  P41 P41_c01.jpg scan_box=1089,1974,1227,2027 size=700x269 on=G05
2026-12-02 09:07:29 UTC  CROP  P42 P42_c01.jpg scan_box=261,2032,835,2102 size=700x85
2026-12-02 09:07:29 UTC  CROP  P43 P43_c01.jpg scan_box=716,2096,955,2152 size=700x164
2026-12-02 09:07:29 UTC  CROP  P44 P44_c01.jpg scan_box=3,690,288,1115 size=469x700 on=page.jpg
2026-12-02 09:07:30 UTC  CROP  P44 P44_c02.jpg scan_box=3,1078,292,1499 size=481x700 on=page.jpg
2026-12-02 09:07:30 UTC  CROP  P44 P44_c03.jpg scan_box=7,1462,295,1857 size=510x700 on=page.jpg
2026-12-02 09:08:22 UTC  CROP  P17 P17_c02.jpg scan_box=998,914,1169,978 size=700x262 on=G03
2026-12-02 09:09:54 UTC  READINGS  places=34 letters=68 seen_sha256=13a01d6e56e304b0c509e9939927ff75bd6af291db19a2bafec46b883f9c7e36
2026-12-02 09:12:01 UTC  CROP  X01 X01_c01.jpg scan_box=1199,1485,1277,1576 size=600x700 on=G04
2026-12-02 09:12:01 UTC  CROP  X02 X02_c01.jpg scan_box=1216,1595,1305,1689 size=663x700 on=G04
2026-12-02 09:12:01 UTC  CROP  X03 X03_c01.jpg scan_box=580,1849,661,1931 size=691x700 on=G05
2026-12-02 09:14:55 UTC  APPLY  places=34 changed=24 page_sha256=b606f3ac60827ed7980ec78ba4d680824ee7d2b56f75f0a493b43f0307014281 answers_sha256=cf31955ae1e38e14010acac450a62a4fda36a44314c51c134e4f3d208a106c62 unknown_commands=0
2026-12-02 09:14:56 UTC  DONE  all conditions hold
2026-12-02 09:16:05 UTC  APPLY  places=34 changed=24 page_sha256=b606f3ac60827ed7980ec78ba4d680824ee7d2b56f75f0a493b43f0307014281 answers_sha256=804bc40b3ab027071eda59cef484069e4ca6df7c0b421652154c587295c67bd6 unknown_commands=0
2026-12-02 09:16:06 UTC  DONE  all conditions hold
2026-12-02 09:17:11 UTC  DONE  all conditions hold
```
