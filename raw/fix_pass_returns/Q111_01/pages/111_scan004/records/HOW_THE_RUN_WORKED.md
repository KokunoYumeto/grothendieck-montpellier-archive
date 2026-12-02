# How the run worked: Q111_01_111_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_01_111_004

Page: cote 111, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 6 |
| open | 17 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 14 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 4 |
| kept, on a close-up | 18 |

Changed without a close-up: P05 (none (G01 x1.00)), P08 (none (G02 x1.00)), P19 (none (G03 x1.00)), P40 (none (G05 x1.00)).

## The log

```
2026-12-02 08:35:56 UTC  PLACES  places=40 pictures=6 his=0 placed_by_map=47
2026-12-02 08:38:10 UTC  CROP  P01 P01_c01.jpg scan_box=1460,97,1683,165 size=700x213
2026-12-02 08:38:10 UTC  CROP  P02 P02_c01.jpg scan_box=318,217,721,309 size=700x160
2026-12-02 08:38:10 UTC  CROP  P03 P03_c01.jpg scan_box=1438,245,1683,301 size=700x160
2026-12-02 08:38:10 UTC  CROP  P04 P04_c01.jpg scan_box=458,311,557,403 size=700x651
2026-12-02 08:38:11 UTC  CROP  P06 P06_c01.jpg scan_box=1097,354,1549,456 size=700x158
2026-12-02 08:38:11 UTC  CROP  P07 P07_c01.jpg scan_box=1234,393,1464,472 size=700x240
2026-12-02 08:38:11 UTC  CROP  P09 P09_c01.jpg scan_box=1413,456,1676,522 size=700x176
2026-12-02 08:38:11 UTC  CROP  P10 P10_c01.jpg scan_box=1277,533,1571,593 size=700x143
2026-12-02 08:38:12 UTC  CROP  P11 P11_c01.jpg scan_box=1566,537,1681,599 size=700x377
2026-12-02 08:38:12 UTC  CROP  P13 P13_c01.jpg scan_box=1610,602,1681,667 size=700x641
2026-12-02 08:38:12 UTC  CROP  P14 P14_c01.jpg scan_box=349,917,451,971 size=700x371
2026-12-02 08:38:12 UTC  CROP  P16 P16_c01.jpg scan_box=565,939,758,1037 size=700x355
2026-12-02 08:38:12 UTC  CROP  P17 P17_c01.jpg scan_box=890,946,1327,1038 size=700x147
2026-12-02 08:38:13 UTC  CROP  P20 P20_c01.jpg scan_box=1590,1060,1685,1117 size=700x420
2026-12-02 08:38:13 UTC  CROP  P21 P21_c01.jpg scan_box=488,1131,648,1181 size=700x219
2026-12-02 08:38:13 UTC  CROP  P22 P22_c01.jpg scan_box=1038,1128,1503,1188 size=700x90
2026-12-02 08:38:13 UTC  CROP  P23 P23_c01.jpg scan_box=1425,1205,1682,1266 size=700x166
2026-12-02 08:38:13 UTC  CROP  P25 P25_c01.jpg scan_box=1199,1274,1375,1328 size=700x215
2026-12-02 08:38:14 UTC  CROP  P26 P26_c01.jpg scan_box=1564,1275,1686,1322 size=700x270
2026-12-02 08:38:14 UTC  CROP  P27 P27_c01.jpg scan_box=1521,1346,1684,1398 size=700x223
2026-12-02 08:38:14 UTC  CROP  P28 P28_c01.jpg scan_box=1592,1412,1684,1469 size=700x434
2026-12-02 08:38:14 UTC  CROP  P29 P29_c01.jpg scan_box=328,1490,540,1547 size=700x188
2026-12-02 08:38:15 UTC  CROP  P30 P30_c01.jpg scan_box=1539,1490,1686,1546 size=700x267
2026-12-02 08:38:15 UTC  CROP  P32 P32_c01.jpg scan_box=1461,1565,1679,1608 size=700x138
2026-12-02 08:38:15 UTC  CROP  P33 P33_c01.jpg scan_box=1166,1599,1519,1693 size=700x186
2026-12-02 08:38:15 UTC  CROP  P34 P34_c01.jpg scan_box=1518,1637,1680,1694 size=700x246
2026-12-02 08:38:15 UTC  CROP  P35 P35_c01.jpg scan_box=882,1706,981,1760 size=700x382
2026-12-02 08:38:16 UTC  CROP  P36 P36_c01.jpg scan_box=1323,1674,1427,1762 size=700x592
2026-12-02 08:38:16 UTC  CROP  P37 P37_c01.jpg scan_box=1591,1707,1681,1763 size=700x436
2026-12-02 08:38:16 UTC  CROP  P37 P37_c02.jpg scan_box=204,1774,262,1827 size=700x640
2026-12-02 08:38:16 UTC  CROP  P38 P38_c01.jpg scan_box=403,1764,666,1833 size=700x184
2026-12-02 08:38:16 UTC  CROP  P41 P41_c01.jpg scan_box=1576,1774,1685,1832 size=700x372
2026-12-02 08:38:16 UTC  CROP  P44 P44_c01.jpg scan_box=565,1922,725,1980 size=700x254
2026-12-02 08:38:17 UTC  CROP  P45 P45_c01.jpg scan_box=1178,1902,1582,1981 size=700x137
2026-12-02 08:38:17 UTC  CROP  P46 P46_c01.jpg scan_box=410,1977,567,2036 size=700x263
2026-12-02 08:38:17 UTC  CROP  P49 P49_c01.jpg scan_box=67,663,212,983 size=317x700
2026-12-02 08:38:18 UTC  CROP  P52 P52_c01.jpg scan_box=215,2042,639,2142 size=700x165
2026-12-02 08:38:18 UTC  CROP  P52 P52_c02.jpg scan_box=619,2038,1071,2146 size=700x167
2026-12-02 08:38:18 UTC  CROP  P53 P53_c01.jpg scan_box=1046,2034,1390,2146 size=700x228
2026-12-02 08:38:18 UTC  CROP  P53 P53_c02.jpg scan_box=1362,2026,1682,2142 size=700x254
2026-12-02 08:39:45 UTC  CROP  P49 P49_c02.jpg scan_box=81,618,159,717 size=552x700 on=G02
2026-12-02 08:39:45 UTC  CROP  X01 X01_c01.jpg scan_box=779,1345,1044,1402 size=700x151 on=G04
2026-12-02 08:40:39 UTC  READINGS  places=40 letters=67 seen_sha256=66cd543164640ea89feedb7278215c218040c09637c48730aed883cddcd777d0
2026-12-02 08:41:53 UTC  CROP  P53 P53_c03.jpg scan_box=69,304,157,402 size=629x700 on=G01
2026-12-02 08:41:53 UTC  CROP  P45 P45_c02.jpg scan_box=1183,1905,1246,1967 size=700x689
2026-12-02 08:44:56 UTC  APPLY  places=40 changed=22 page_sha256=e669201561da2988a090a135bf228b6a73e6fa883cbf6409c8630ed7ea20691b answers_sha256=5694353cefccb64335677e0def35337584d886352792d7cf0b002ec559aa2d0a unknown_commands=0
2026-12-02 08:44:56 UTC  DONE  all conditions hold
2026-12-02 09:03:33 UTC  DONE  all conditions hold
```
