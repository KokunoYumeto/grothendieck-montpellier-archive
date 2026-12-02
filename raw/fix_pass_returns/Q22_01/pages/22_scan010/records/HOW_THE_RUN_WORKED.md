# How the run worked: Q22_01_22_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_01_22_010

Page: cote 22, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:13 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=43
2026-12-02 12:43:14 UTC  CROP  P01 P01_c01.jpg scan_box=464,47,1081,144 size=700x110
2026-12-02 12:43:14 UTC  CROP  P01 P01_c02.jpg scan_box=1082,51,1658,145 size=700x114
2026-12-02 12:43:14 UTC  CROP  P03 P03_c01.jpg scan_box=1227,247,1387,312 size=700x284
2026-12-02 12:43:15 UTC  CROP  P05 P05_c01.jpg scan_box=1533,257,1601,312 size=700x566
2026-12-02 12:43:15 UTC  CROP  P07 P07_c01.jpg scan_box=442,277,566,369 size=700x519
2026-12-02 12:43:15 UTC  CROP  P14 P14_c01.jpg scan_box=288,580,392,639 size=700x397 on=G02
2026-12-02 12:43:15 UTC  CROP  P17 P17_c01.jpg scan_box=1534,547,1605,675 size=388x700
2026-12-02 12:43:16 UTC  CROP  P18 P18_c01.jpg scan_box=284,647,419,709 size=700x321
2026-12-02 12:43:16 UTC  CROP  P21 P21_c01.jpg scan_box=1559,668,1655,829 size=417x700
2026-12-02 12:43:16 UTC  CROP  P25 P25_c01.jpg scan_box=1160,881,1252,949 size=700x517
2026-12-02 12:43:16 UTC  CROP  P27 P27_c01.jpg scan_box=1483,749,1666,972 size=574x700
2026-12-02 12:43:17 UTC  CROP  P28 P28_c01.jpg scan_box=675,942,747,1005 size=700x612
2026-12-02 12:43:17 UTC  CROP  P30 P30_c01.jpg scan_box=1211,956,1293,1015 size=700x504
2026-12-02 12:43:17 UTC  CROP  P31 P31_c01.jpg scan_box=426,1079,686,1160 size=700x218
2026-12-02 12:43:17 UTC  CROP  P33 P33_c01.jpg scan_box=1376,1043,1510,1179 size=690x700
2026-12-02 12:43:17 UTC  CROP  P35 P35_c01.jpg scan_box=674,1314,853,1372 size=700x227
2026-12-02 12:43:18 UTC  CROP  P36 P36_c01.jpg scan_box=1092,1316,1185,1382 size=700x497
2026-12-02 12:43:18 UTC  CROP  P37 P37_c01.jpg scan_box=1548,1321,1658,1393 size=700x458
2026-12-02 12:43:18 UTC  CROP  P38 P38_c01.jpg scan_box=985,1387,1220,1467 size=700x238
2026-12-02 12:43:18 UTC  CROP  P39 P39_c01.jpg scan_box=1261,1394,1452,1469 size=700x275
2026-12-02 12:43:18 UTC  CROP  P42 P42_c01.jpg scan_box=222,1516,393,1586 size=700x287
2026-12-02 12:43:19 UTC  CROP  P43 P43_c01.jpg scan_box=1120,1537,1189,1592 size=700x558
2026-12-02 12:43:19 UTC  CROP  P46 P46_c01.jpg scan_box=563,1726,811,1800 size=700x209
2026-12-02 12:43:19 UTC  CROP  P50 P50_c01.jpg scan_box=628,2004,886,2166 size=700x440
2026-12-02 12:43:19 UTC  CROP  P50 P50_c02.jpg scan_box=877,2004,1098,2165 size=700x510
2026-12-02 12:43:19 UTC  CROP  P51 P51_c01.jpg scan_box=25,811,210,1066 size=508x700 on=G02
2026-12-02 12:46:46 UTC  READINGS  places=27 letters=52 seen_sha256=f1912913ecb7cc60fbf353fc5605b6467b5e62935b11b55dd8cc73c9ae6771d8
2026-12-02 12:50:01 UTC  CROP  P01 P01_c03.jpg scan_box=574,134,708,263 size=700x674
2026-12-02 12:50:01 UTC  CROP  P50 P50_c03.jpg scan_box=1021,2091,1093,2153 size=700x603
2026-12-02 12:50:01 UTC  CROP  P51 P51_c02.jpg scan_box=292,42,452,135 size=700x407 on=G01
2026-12-02 12:50:01 UTC  CROP  P45 P45_c01.jpg scan_box=811,1665,1313,1723 size=700x81 on=G05
2026-12-02 12:55:25 UTC  APPLY  places=27 changed=11 page_sha256=56ea7ea13a63c172adbb5cffafa038fb5e00ed9ef3b4a41295d5a22b4ffc43d5 answers_sha256=7da319fe6ea5f48918ab8134859bff06b4aabc86c3ab1032de48b93d09579db6 unknown_commands=0
2026-12-02 12:55:25 UTC  DONE  all conditions hold
2026-12-02 12:59:07 UTC  DONE  all conditions hold
2026-12-02 12:59:34 UTC  DONE  all conditions hold
```
