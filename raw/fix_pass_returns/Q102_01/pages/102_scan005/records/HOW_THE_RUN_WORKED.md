# How the run worked: Q102_01_102_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q102_01_102_005

Page: cote 102, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 50 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

50 places listed.

| by choice | places |
|---|---|
| a letter | 41 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 17 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 27 |

| confidence | places |
|---|---|
| high | 46 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 38 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:11 UTC  PLACES  places=50 pictures=6 his=0 placed_by_map=61
2026-12-02 08:33:04 UTC  CROP  P03 P03_c01.jpg scan_box=1447,148,1519,238 size=560x700
2026-12-02 08:33:04 UTC  CROP  P04 P04_c01.jpg scan_box=1557,174,1633,225 size=700x470
2026-12-02 08:33:04 UTC  CROP  P05 P05_c01.jpg scan_box=267,227,503,295 size=700x202
2026-12-02 08:33:05 UTC  CROP  P07 P07_c01.jpg scan_box=775,239,1050,296 size=700x145
2026-12-02 08:33:05 UTC  CROP  P08 P08_c01.jpg scan_box=1140,226,1315,298 size=700x288
2026-12-02 08:33:05 UTC  CROP  P09 P09_c01.jpg scan_box=1361,224,1540,309 size=700x332
2026-12-02 08:33:05 UTC  CROP  P10 P10_c01.jpg scan_box=385,299,560,378 size=700x316
2026-12-02 08:33:05 UTC  CROP  P11 P11_c01.jpg scan_box=570,303,657,369 size=700x531
2026-12-02 08:33:06 UTC  CROP  P12 P12_c01.jpg scan_box=1340,372,1613,451 size=700x203
2026-12-02 08:33:06 UTC  CROP  P15 P15_c01.jpg scan_box=1080,435,1152,523 size=573x700
2026-12-02 08:33:06 UTC  CROP  P16 P16_c01.jpg scan_box=271,512,375,577 size=700x438
2026-12-02 08:33:06 UTC  CROP  P17 P17_c01.jpg scan_box=611,514,713,587 size=700x501
2026-12-02 08:33:06 UTC  CROP  P18 P18_c01.jpg scan_box=773,523,967,580 size=700x206
2026-12-02 08:33:07 UTC  CROP  P19 P19_c01.jpg scan_box=1138,507,1204,587 size=578x700
2026-12-02 08:33:07 UTC  CROP  P21 P21_c01.jpg scan_box=705,583,1124,644 size=700x102
2026-12-02 08:33:07 UTC  CROP  P22 P22_c01.jpg scan_box=1476,595,1614,648 size=700x269
2026-12-02 08:33:07 UTC  CROP  P23 P23_c01.jpg scan_box=266,664,786,713 size=700x66
2026-12-02 08:33:07 UTC  CROP  P24 P24_c01.jpg scan_box=592,708,679,763 size=700x443
2026-12-02 08:33:07 UTC  CROP  P25 P25_c01.jpg scan_box=1348,675,1417,767 size=525x700
2026-12-02 08:33:08 UTC  CROP  P26 P26_c01.jpg scan_box=695,755,887,808 size=700x193
2026-12-02 08:33:08 UTC  CROP  P27 P27_c01.jpg scan_box=714,882,853,955 size=700x368
2026-12-02 08:33:08 UTC  CROP  P30 P30_c01.jpg scan_box=1477,963,1532,1025 size=621x700
2026-12-02 08:33:08 UTC  CROP  P31 P31_c01.jpg scan_box=619,1020,892,1104 size=700x215
2026-12-02 08:33:08 UTC  CROP  P32 P32_c01.jpg scan_box=1080,1103,1341,1172 size=700x185
2026-12-02 08:33:53 UTC  CROP  P33 P33_c01.jpg scan_box=262,1183,319,1239 size=700x688
2026-12-02 08:33:54 UTC  CROP  P34 P34_c01.jpg scan_box=792,1181,928,1251 size=700x360
2026-12-02 08:33:54 UTC  CROP  P35 P35_c01.jpg scan_box=1027,1175,1199,1246 size=700x289
2026-12-02 08:33:54 UTC  CROP  P36 P36_c01.jpg scan_box=518,1247,789,1313 size=700x170
2026-12-02 08:33:54 UTC  CROP  P37 P37_c01.jpg scan_box=674,1319,757,1388 size=700x582
2026-12-02 08:33:54 UTC  CROP  P38 P38_c01.jpg scan_box=751,1317,866,1377 size=700x365
2026-12-02 08:33:55 UTC  CROP  P39 P39_c01.jpg scan_box=1357,1320,1420,1385 size=678x700
2026-12-02 08:33:55 UTC  CROP  P40 P40_c01.jpg scan_box=259,1392,340,1454 size=700x536
2026-12-02 08:33:55 UTC  CROP  P41 P41_c01.jpg scan_box=512,1392,571,1450 size=700x688
2026-12-02 08:33:55 UTC  CROP  P43 P43_c01.jpg scan_box=1401,1392,1475,1448 size=700x530
2026-12-02 08:33:55 UTC  CROP  P44 P44_c01.jpg scan_box=1046,1532,1122,1585 size=700x488
2026-12-02 08:33:55 UTC  CROP  P45 P45_c01.jpg scan_box=1178,1536,1279,1587 size=700x353
2026-12-02 08:33:56 UTC  CROP  P46 P46_c01.jpg scan_box=352,1581,401,1643 size=553x700
2026-12-02 08:33:56 UTC  CROP  P48 P48_c01.jpg scan_box=873,1587,949,1646 size=700x543
2026-12-02 08:33:56 UTC  CROP  P49 P49_c01.jpg scan_box=260,1672,327,1722 size=700x522
2026-12-02 08:33:56 UTC  CROP  P52 P52_c01.jpg scan_box=513,1725,634,1800 size=700x434
2026-12-02 08:33:56 UTC  CROP  P53 P53_c01.jpg scan_box=1319,1742,1412,1795 size=700x399
2026-12-02 08:33:57 UTC  CROP  P57 P57_c01.jpg scan_box=937,1865,1051,1941 size=700x467
2026-12-02 08:33:57 UTC  CROP  P59 P59_c01.jpg scan_box=870,1938,927,1997 size=676x700
2026-12-02 08:33:57 UTC  CROP  P60 P60_c01.jpg scan_box=1184,1926,1245,2011 size=502x700
2026-12-02 08:33:57 UTC  CROP  P61 P61_c01.jpg scan_box=1460,1931,1675,2012 size=700x264
2026-12-02 08:36:01 UTC  READINGS  places=50 letters=99 seen_sha256=fd443c9727aa0daec1e56c11be3f0be1317e34f08d5aa8f083031c7d4d87406b
2026-12-02 08:38:17 UTC  APPLY  places=50 changed=7 page_sha256=90ca4d974723c9cf1fc47d2b66958afcf4a1d690e3ffbe0a2a1d2e665fda2e46 answers_sha256=89c8db8607047875d28f54d4acedb528c4e8c50dce1827c49b62dc9f090a9264 unknown_commands=0
2026-12-02 08:38:17 UTC  DONE  all conditions hold
2026-12-02 08:48:13 UTC  DONE  all conditions hold
```
