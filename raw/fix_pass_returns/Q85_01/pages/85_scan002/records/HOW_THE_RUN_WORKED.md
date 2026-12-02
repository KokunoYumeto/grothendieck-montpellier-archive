# How the run worked: Q85_01_85_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_01_85_002

Page: cote 85, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 28 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |
| kept, without a close-up | 3 |

Changed without a close-up: P30 (none (G04 x0.78)).

## The log

```
2026-12-02 08:17:02 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=47
2026-12-02 08:19:03 UTC  CROP  P01 P01_c01.jpg scan_box=163,49,371,117 size=700x229
2026-12-02 08:19:03 UTC  CROP  P03 P03_c01.jpg scan_box=428,95,585,145 size=700x223
2026-12-02 08:19:03 UTC  CROP  P04 P04_c01.jpg scan_box=656,105,841,148 size=700x163
2026-12-02 08:19:03 UTC  CROP  P05 P05_c01.jpg scan_box=471,127,621,178 size=700x238
2026-12-02 08:19:03 UTC  CROP  P10 P10_c01.jpg scan_box=1391,166,1667,235 size=700x175
2026-12-02 08:19:03 UTC  CROP  P13 P13_c01.jpg scan_box=1157,333,1365,387 size=700x182
2026-12-02 08:19:04 UTC  CROP  P14 P14_c01.jpg scan_box=1464,311,1659,388 size=700x276
2026-12-02 08:19:04 UTC  CROP  P15 P15_c01.jpg scan_box=1205,478,1278,546 size=700x652
2026-12-02 08:19:04 UTC  CROP  P16 P16_c01.jpg scan_box=583,566,957,645 size=700x148
2026-12-02 08:19:04 UTC  CROP  P17 P17_c01.jpg scan_box=1000,574,1136,641 size=700x345
2026-12-02 08:19:04 UTC  CROP  P18 P18_c01.jpg scan_box=1383,569,1595,648 size=700x261
2026-12-02 08:19:04 UTC  CROP  P19 P19_c01.jpg scan_box=52,664,279,880 size=700x666
2026-12-02 08:19:05 UTC  CROP  P21 P21_c01.jpg scan_box=156,709,215,861 size=272x700
2026-12-02 08:19:05 UTC  CROP  P26 P26_c01.jpg scan_box=547,995,656,1048 size=700x340
2026-12-02 08:19:05 UTC  CROP  P32 P32_c01.jpg scan_box=153,1706,744,1806 size=700x118
2026-12-02 08:19:05 UTC  CROP  P34 P34_c01.jpg scan_box=1219,1764,1472,1856 size=700x255
2026-12-02 08:19:05 UTC  CROP  P36 P36_c01.jpg scan_box=322,1974,613,2055 size=700x195
2026-12-02 08:19:06 UTC  CROP  P37 P37_c01.jpg scan_box=994,1949,1348,2020 size=700x140
2026-12-02 08:19:06 UTC  CROP  P39 P39_c01.jpg scan_box=650,2025,746,2094 size=700x503
2026-12-02 08:19:06 UTC  CROP  P41 P41_c01.jpg scan_box=827,2116,1013,2213 size=700x365
2026-12-02 08:19:06 UTC  CROP  P46 P46_c01.jpg scan_box=155,2246,453,2359 size=700x265
2026-12-02 08:19:06 UTC  CROP  P47 P47_c01.jpg scan_box=1072,2292,1654,2351 size=700x71
2026-12-02 08:19:53 UTC  CROP  P10 P10_c02.jpg scan_box=493,192,702,237 size=700x151
2026-12-02 08:19:53 UTC  CROP  P22 P22_c01.jpg scan_box=1004,706,1089,761 size=700x453
2026-12-02 08:19:54 UTC  CROP  P28 P28_c01.jpg scan_box=568,1242,1051,1378 size=700x197
2026-12-02 08:19:54 UTC  CROP  P27 P27_c01.jpg scan_box=261,1083,853,1234 size=700x179
2026-12-02 08:19:54 UTC  CROP  P29 P29_c01.jpg scan_box=832,1386,1228,1514 size=700x226
2026-12-02 08:19:54 UTC  CROP  P33 P33_c01.jpg scan_box=562,1797,931,1893 size=700x182
2026-12-02 08:19:54 UTC  CROP  P38 P38_c01.jpg scan_box=1185,1931,1484,2017 size=700x201
2026-12-02 08:19:54 UTC  CROP  P42 P42_c01.jpg scan_box=1180,2102,1276,2176 size=700x540
2026-12-02 08:19:55 UTC  CROP  P43 P43_c01.jpg scan_box=1290,2093,1634,2180 size=700x177
2026-12-02 08:19:55 UTC  CROP  P47 P47_c02.jpg scan_box=725,2259,1507,2327 size=700x61
2026-12-02 08:19:55 UTC  CROP  P32 P32_c02.jpg scan_box=90,1906,251,2046 size=700x609 on=G05
2026-12-02 08:21:06 UTC  READINGS  places=33 letters=66 seen_sha256=d3b91a2fd0a7cf8d9191fc88aa42ee78803b6087f9c6bd0fe3f1d1589d4f0aed
2026-12-02 08:23:05 UTC  CROP  X01 X01_c01.jpg scan_box=751,43,981,109 size=700x201 on=G01
2026-12-02 08:23:05 UTC  CROP  X02 X02_c01.jpg scan_box=821,145,1013,210 size=700x237 on=G01
2026-12-02 08:23:06 UTC  CROP  X03 X03_c01.jpg scan_box=1286,239,1366,297 size=700x508 on=G01
2026-12-02 08:23:06 UTC  CROP  X04 X04_c01.jpg scan_box=1158,695,1249,763 size=700x523 on=G03
2026-12-02 08:23:06 UTC  CROP  X05 X05_c01.jpg scan_box=422,985,525,1060 size=700x510 on=G03
2026-12-02 08:23:06 UTC  CROP  X06 X06_c01.jpg scan_box=874,1870,963,1947 size=700x606 on=G05
2026-12-02 08:25:36 UTC  APPLY  places=33 changed=19 page_sha256=7207178fcb07664b921725aead03a9aae192d8d3c454a3077ff2d178d8e3de5d answers_sha256=6a4ecf679255af3f3c41acda75e7d79c4447376a63e1021d06f6f12c27877546 unknown_commands=0
2026-12-02 08:25:36 UTC  DONE  all conditions hold
2026-12-02 08:52:52 UTC  APPLY  places=33 changed=22 page_sha256=cadb4ad12eaeabeeb58833640d17bc76d9302f20138912b6b689060418754a43 answers_sha256=22ca36385ba977a4239c83fe3c923ac429e37fafca9e6b86cb39a8962eff28e9 unknown_commands=0
2026-12-02 08:52:52 UTC  DONE  all conditions hold
2026-12-02 08:55:47 UTC  DONE  all conditions hold
2026-12-02 08:57:43 UTC  CROP  X07 X07_c01.jpg scan_box=554,485,780,549 size=700x198 on=G02
2026-12-02 08:58:11 UTC  APPLY  places=33 changed=23 page_sha256=548e0a921f6a182e9c1f9fdced7f3f7feec1d5db68e1d7be7b6fd0cd1c79149a answers_sha256=22ca36385ba977a4239c83fe3c923ac429e37fafca9e6b86cb39a8962eff28e9 unknown_commands=0
2026-12-02 08:58:11 UTC  DONE  all conditions hold
2026-12-02 09:01:23 UTC  DONE  all conditions hold
```
