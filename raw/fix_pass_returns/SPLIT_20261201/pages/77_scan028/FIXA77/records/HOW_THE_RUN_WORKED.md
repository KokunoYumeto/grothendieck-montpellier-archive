# How the run worked: FIXA77_77_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA77_77_028

Page: cote 77, scan 28. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:14:30 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=12
2026-12-01 15:14:53 UTC  CROP  P01 P01_c01.jpg scan_box=816,64,907,142 size=700x600
2026-12-01 15:14:53 UTC  CROP  P05 P05_c01.jpg scan_box=827,540,1035,622 size=700x276
2026-12-01 15:14:53 UTC  CROP  P05 P05_c02.jpg scan_box=1065,528,1294,606 size=700x238
2026-12-01 15:14:53 UTC  CROP  P05 P05_c03.jpg scan_box=1313,531,1564,602 size=700x198
2026-12-01 15:14:53 UTC  CROP  P07 P07_c01.jpg scan_box=978,638,1151,728 size=700x364
2026-12-01 15:14:53 UTC  CROP  P08 P08_c01.jpg scan_box=1134,578,1433,720 size=700x332
2026-12-01 15:14:53 UTC  CROP  P09 P09_c01.jpg scan_box=616,972,828,1066 size=700x310
2026-12-01 15:14:53 UTC  CROP  P10 P10_c01.jpg scan_box=531,1158,735,1247 size=700x305
2026-12-01 15:14:53 UTC  CROP  P10 P10_c02.jpg scan_box=735,1137,988,1259 size=700x338
2026-12-01 15:14:53 UTC  CROP  P10 P10_c03.jpg scan_box=981,1153,1221,1297 size=700x420
2026-12-01 15:14:53 UTC  CROP  P10 P10_c04.jpg scan_box=1286,1154,1578,1257 size=700x247
2026-12-01 15:14:53 UTC  CROP  P11 P11_c01.jpg scan_box=431,1364,697,1478 size=700x300
2026-12-01 15:14:53 UTC  CROP  P11 P11_c02.jpg scan_box=695,1384,935,1472 size=700x257
2026-12-01 15:14:53 UTC  CROP  P11 P11_c03.jpg scan_box=1079,1331,1457,1501 size=700x315
2026-12-01 15:14:53 UTC  CROP  P13 P13_c01.jpg scan_box=492,1606,805,1733 size=700x284
2026-12-01 15:14:53 UTC  CROP  P13 P13_c02.jpg scan_box=787,1595,1248,1746 size=700x229
2026-12-01 15:14:53 UTC  CROP  P14 P14_c01.jpg scan_box=226,1784,530,1859 size=700x173
2026-12-01 15:14:53 UTC  CROP  P15 P15_c01.jpg scan_box=399,1867,807,1974 size=700x184
2026-12-01 15:14:54 UTC  CROP  P15 P15_c02.jpg scan_box=928,1825,1243,1944 size=700x264
2026-12-01 15:14:54 UTC  CROP  P15 P15_c03.jpg scan_box=1320,1829,1583,1918 size=700x237
2026-12-01 15:14:54 UTC  CROP  P16 P16_c01.jpg scan_box=586,2122,804,2200 size=700x250
2026-12-01 15:14:54 UTC  CROP  P17 P17_c01.jpg scan_box=628,2252,829,2319 size=700x233
2026-12-01 15:15:32 UTC  READINGS  places=12 letters=22 seen_sha256=113fbc49999f7c543b32508faa6d336a2b706a0d3f332cc8e9e52eb410f8bbb1
2026-12-01 15:15:57 UTC  CROP  P08 P08_c02.jpg scan_box=1146,647,1271,721 size=700x414
2026-12-01 15:15:57 UTC  CROP  P10 P10_c05.jpg scan_box=804,1153,951,1259 size=700x505
2026-12-01 15:15:57 UTC  CROP  P13 P13_c03.jpg scan_box=492,1655,577,1711 size=700x461
2026-12-01 15:15:57 UTC  CROP  P15 P15_c04.jpg scan_box=402,1890,493,1955 size=700x500
2026-12-01 15:15:57 UTC  CROP  P05 P05_c04.jpg scan_box=1445,530,1539,602 size=700x536
2026-12-01 15:15:57 UTC  CROP  P17 P17_c02.jpg scan_box=640,2250,804,2302 size=700x222 on=G05
2026-12-01 15:15:57 UTC  CROP  P13 P13_c04.jpg scan_box=1129,1589,1305,1711 size=700x485
2026-12-01 15:15:57 UTC  CROP  P07 P07_c02.jpg scan_box=1048,643,1139,694 size=700x392
2026-12-01 15:17:25 UTC  APPLY  places=12 changed=6 page_sha256=6dc1d3c52c91d6c27551f9c5aee5386daaba91c66d09b3baca04bc2fc554bed1 answers_sha256=4c6f6f95e96413a6912e10fa5d65f83022976becbba3ee48f9d33a8b9738e74e unknown_commands=0
2026-12-01 15:17:27 UTC  DONE  all conditions hold
2026-12-01 15:44:54 UTC  DONE  all conditions hold
```
