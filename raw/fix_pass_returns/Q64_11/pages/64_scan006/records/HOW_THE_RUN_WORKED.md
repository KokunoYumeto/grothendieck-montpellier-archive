# How the run worked: Q64_11_64_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_11_64_006

Page: cote 64, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 12:58:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 4 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 25 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:46:49 UTC  PLACES  places=32 pictures=7 his=0 placed_by_map=37
2026-12-03 12:48:32 UTC  CROP  P02 P02_c01.jpg scan_box=417,218,535,290 size=700x427
2026-12-03 12:48:32 UTC  CROP  P03 P03_c01.jpg scan_box=650,367,1017,475 size=700x206
2026-12-03 12:48:32 UTC  CROP  P04 P04_c01.jpg scan_box=706,550,823,651 size=700x604
2026-12-03 12:48:33 UTC  CROP  P06 P06_c01.jpg scan_box=744,646,1097,731 size=700x169
2026-12-03 12:48:33 UTC  CROP  P08 P08_c01.jpg scan_box=785,727,915,813 size=700x463
2026-12-03 12:48:33 UTC  CROP  P09 P09_c01.jpg scan_box=1040,726,1308,791 size=700x170
2026-12-03 12:48:33 UTC  CROP  P11 P11_c01.jpg scan_box=508,816,683,894 size=700x312
2026-12-03 12:48:33 UTC  CROP  P12 P12_c01.jpg scan_box=1402,810,1661,879 size=700x186
2026-12-03 12:48:33 UTC  CROP  P13 P13_c01.jpg scan_box=492,880,1133,972 size=700x100
2026-12-03 12:48:33 UTC  CROP  P14 P14_c01.jpg scan_box=820,973,1011,1052 size=700x290
2026-12-03 12:48:34 UTC  CROP  P15 P15_c01.jpg scan_box=680,1044,886,1107 size=700x214
2026-12-03 12:48:34 UTC  CROP  P16 P16_c01.jpg scan_box=1413,1017,1511,1078 size=700x436
2026-12-03 12:48:34 UTC  CROP  P17 P17_c01.jpg scan_box=361,1130,506,1218 size=700x425
2026-12-03 12:48:34 UTC  CROP  P18 P18_c01.jpg scan_box=560,1237,623,1295 size=700x644
2026-12-03 12:48:34 UTC  CROP  P19 P19_c01.jpg scan_box=341,1391,581,1518 size=700x370
2026-12-03 12:48:34 UTC  CROP  P20 P20_c01.jpg scan_box=323,1709,504,1772 size=700x244
2026-12-03 12:48:35 UTC  CROP  P21 P21_c01.jpg scan_box=1345,1629,1517,1727 size=700x399
2026-12-03 12:48:35 UTC  CROP  P22 P22_c01.jpg scan_box=487,1730,599,1828 size=700x612
2026-12-03 12:48:35 UTC  CROP  P23 P23_c01.jpg scan_box=826,1696,1009,1802 size=700x405
2026-12-03 12:48:35 UTC  CROP  P24 P24_c01.jpg scan_box=1041,1730,1157,1814 size=700x507
2026-12-03 12:48:35 UTC  CROP  P25 P25_c01.jpg scan_box=468,1823,616,1913 size=700x426
2026-12-03 12:48:35 UTC  CROP  P26 P26_c01.jpg scan_box=323,1920,557,2017 size=700x290
2026-12-03 12:48:35 UTC  CROP  P27 P27_c01.jpg scan_box=1060,1888,1469,1980 size=700x157
2026-12-03 12:48:36 UTC  CROP  P28 P28_c01.jpg scan_box=850,1951,1225,2049 size=700x183
2026-12-03 12:48:36 UTC  CROP  P29 P29_c01.jpg scan_box=1299,1982,1421,2052 size=700x402
2026-12-03 12:48:36 UTC  CROP  P32 P32_c01.jpg scan_box=994,2095,1108,2166 size=700x436
2026-12-03 12:48:36 UTC  CROP  P36 P36_c01.jpg scan_box=1205,2207,1335,2288 size=700x436
2026-12-03 12:48:36 UTC  CROP  P37 P37_c01.jpg scan_box=1406,2208,1674,2296 size=700x230
2026-12-03 12:48:36 UTC  CROP  P38 P38_c01.jpg scan_box=3,739,472,931 size=700x287 on=page.jpg
2026-12-03 12:48:37 UTC  CROP  P39 P39_c01.jpg scan_box=3,906,392,1274 size=700x662 on=page.jpg
2026-12-03 12:48:37 UTC  CROP  P40 P40_c01.jpg scan_box=3,1797,344,2157 size=663x700 on=page.jpg
2026-12-03 12:48:37 UTC  CROP  P41 P41_c01.jpg scan_box=3,2149,360,2361 size=700x416 on=page.jpg
2026-12-03 12:49:51 UTC  CROP  P18 P18_c02.jpg scan_box=731,970,796,1035 size=700x700 on=G04
2026-12-03 12:49:51 UTC  CROP  P18 P18_c03.jpg scan_box=1148,946,1207,1012 size=626x700 on=G04
2026-12-03 12:49:51 UTC  CROP  P39 P39_c02.jpg scan_box=11,996,324,1173 size=700x396 on=M01
2026-12-03 12:50:57 UTC  READINGS  places=32 letters=64 seen_sha256=fba8d798e01ad3ad65c7109a2570b8f1644d9f5708540df12b1310304d8825bf
2026-12-03 12:52:50 UTC  CROP  X01 X01_c01.jpg scan_box=1453,1951,1570,2037 size=700x515 on=G05
2026-12-03 12:52:50 UTC  CROP  X02 X02_c01.jpg scan_box=1269,1155,1663,1278 size=700x219 on=G04
2026-12-03 12:57:34 UTC  APPLY  places=32 changed=14 page_sha256=dccbf6089304b2b78f40a5602907ce4f92074adb335d4848b8e5428b420fddfb answers_sha256=0528e2ecf900a8d9f9fc9bf803ec91b071dca01515a3b557214665e6b86e4310 unknown_commands=0
2026-12-03 12:57:34 UTC  DONE  all conditions hold
2026-12-03 12:58:21 UTC  DONE  all conditions hold
```
