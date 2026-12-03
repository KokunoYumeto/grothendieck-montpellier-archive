# How the run worked: Q85_15_85_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_15_85_085

Page: cote 85, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 15 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:40:33 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=37
2026-12-03 08:42:10 UTC  CROP  P01 P01_c01.jpg scan_box=327,48,765,110 size=700x99
2026-12-03 08:42:10 UTC  CROP  P05 P05_c01.jpg scan_box=402,226,491,302 size=700x598
2026-12-03 08:42:11 UTC  CROP  P05 P05_c02.jpg scan_box=613,221,822,306 size=700x285
2026-12-03 08:42:11 UTC  CROP  P05 P05_c03.jpg scan_box=426,311,864,399 size=700x141
2026-12-03 08:42:12 UTC  CROP  P06 P06_c01.jpg scan_box=987,381,1509,451 size=700x94
2026-12-03 08:42:12 UTC  CROP  P10 P10_c01.jpg scan_box=340,630,509,722 size=700x381
2026-12-03 08:42:12 UTC  CROP  P12 P12_c01.jpg scan_box=846,627,1015,722 size=700x393
2026-12-03 08:42:13 UTC  CROP  P15 P15_c01.jpg scan_box=593,731,704,819 size=700x555
2026-12-03 08:42:13 UTC  CROP  P16 P16_c01.jpg scan_box=712,741,861,819 size=700x366
2026-12-03 08:42:14 UTC  CROP  P17 P17_c01.jpg scan_box=1053,730,1531,829 size=700x145
2026-12-03 08:42:14 UTC  CROP  P18 P18_c01.jpg scan_box=408,842,1038,942 size=700x111
2026-12-03 08:42:14 UTC  CROP  P20 P20_c01.jpg scan_box=555,935,719,1024 size=700x380
2026-12-03 08:42:15 UTC  CROP  P21 P21_c01.jpg scan_box=1272,931,1427,995 size=700x289
2026-12-03 08:42:15 UTC  CROP  P22 P22_c01.jpg scan_box=1219,880,1532,962 size=700x183
2026-12-03 08:42:16 UTC  CROP  P23 P23_c01.jpg scan_box=315,1016,425,1132 size=664x700
2026-12-03 08:42:16 UTC  CROP  P24 P24_c01.jpg scan_box=998,1009,1116,1110 size=700x599
2026-12-03 08:42:16 UTC  CROP  P25 P25_c01.jpg scan_box=325,1112,448,1201 size=700x507
2026-12-03 08:42:17 UTC  CROP  P27 P27_c01.jpg scan_box=315,1270,390,1378 size=486x700
2026-12-03 08:42:17 UTC  CROP  P29 P29_c01.jpg scan_box=578,1391,932,1511 size=700x237
2026-12-03 08:42:18 UTC  CROP  P29 P29_c02.jpg scan_box=1018,1381,1379,1517 size=700x264
2026-12-03 08:42:18 UTC  CROP  P29 P29_c03.jpg scan_box=580,1505,942,1628 size=700x238
2026-12-03 08:42:18 UTC  CROP  P29 P29_c04.jpg scan_box=1019,1505,1352,1635 size=700x273
2026-12-03 08:42:19 UTC  CROP  P30 P30_c01.jpg scan_box=316,1680,538,1752 size=700x227
2026-12-03 08:42:19 UTC  CROP  P31 P31_c01.jpg scan_box=600,1738,716,1800 size=700x374
2026-12-03 08:42:20 UTC  CROP  P32 P32_c01.jpg scan_box=871,1817,1025,1897 size=700x364
2026-12-03 08:42:20 UTC  CROP  P33 P33_c01.jpg scan_box=626,1924,1171,2010 size=700x110
2026-12-03 08:42:20 UTC  CROP  P34 P34_c01.jpg scan_box=1186,2030,1293,2101 size=700x464
2026-12-03 08:42:21 UTC  CROP  P35 P35_c01.jpg scan_box=1356,1962,1446,2027 size=700x506
2026-12-03 08:42:21 UTC  CROP  P36 P36_c01.jpg scan_box=1143,2111,1276,2182 size=700x374
2026-12-03 08:42:22 UTC  CROP  P37 P37_c01.jpg scan_box=708,2182,1054,2255 size=700x148
2026-12-03 08:42:22 UTC  CROP  P38 P38_c01.jpg scan_box=26,521,316,667 size=700x352
2026-12-03 08:42:22 UTC  CROP  P38 P38_c02.jpg scan_box=18,622,354,806 size=700x383
2026-12-03 08:42:23 UTC  CROP  P39 P39_c01.jpg scan_box=44,893,344,1021 size=700x299 on=G02
2026-12-03 08:44:37 UTC  CROP  P16 P16_c02.jpg scan_box=895,738,1117,821 size=700x262
2026-12-03 08:45:30 UTC  READINGS  places=27 letters=52 seen_sha256=9edcc58a034e0230e6457f9de21c38db4322414220d759545307916b624a24ca
2026-12-03 08:50:23 UTC  CROP  X01 X01_c01.jpg scan_box=710,744,855,809 size=700x314 on=G02
2026-12-03 08:52:20 UTC  APPLY-STOPPED  rows P29 and P39 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:53:07 UTC  APPLY  places=27 changed=16 page_sha256=ee776da97b8dd3443c8eb98ad4b4892fa3c4ef3d1ef36868b602527a78dd1bff answers_sha256=06d5a8398c66acac6a30ca73723b75c6f9ca3223468c8957743c71d6c1a55d7b unknown_commands=0
2026-12-03 08:53:07 UTC  DONE  all conditions hold
2026-12-03 09:06:45 UTC  DONE  all conditions hold
```
