# How the run worked: Q134x2_21_134-2_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_21_134-2_087

Page: cote 134-2, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 69 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 74 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

69 places listed.

| by choice | places |
|---|---|
| a letter | 59 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 15 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 48 |

| confidence | places |
|---|---|
| high | 61 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 64 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:18 UTC  PLACES  places=69 pictures=5 his=0 placed_by_map=69
2026-12-02 08:31:41 UTC  CROP  P01 P01_c01.jpg scan_box=347,160,420,220 size=700x575
2026-12-02 08:31:41 UTC  CROP  P02 P02_c01.jpg scan_box=208,233,277,289 size=700x568
2026-12-02 08:31:42 UTC  CROP  P03 P03_c01.jpg scan_box=524,237,891,285 size=700x92
2026-12-02 08:31:42 UTC  CROP  P04 P04_c01.jpg scan_box=1459,231,1522,283 size=700x578
2026-12-02 08:31:42 UTC  CROP  P05 P05_c01.jpg scan_box=1524,226,1603,287 size=700x541
2026-12-02 08:31:42 UTC  CROP  P06 P06_c01.jpg scan_box=207,291,277,338 size=700x470
2026-12-02 08:31:42 UTC  CROP  P07 P07_c01.jpg scan_box=414,288,862,340 size=700x81
2026-12-02 08:31:42 UTC  CROP  P08 P08_c01.jpg scan_box=1460,284,1520,334 size=700x583
2026-12-02 08:31:42 UTC  CROP  P09 P09_c01.jpg scan_box=1517,278,1598,342 size=700x553
2026-12-02 08:31:42 UTC  CROP  P10 P10_c01.jpg scan_box=207,342,278,395 size=700x523
2026-12-02 08:31:43 UTC  CROP  P11 P11_c01.jpg scan_box=371,338,427,395 size=688x700
2026-12-02 08:31:43 UTC  CROP  P12 P12_c01.jpg scan_box=1460,335,1521,382 size=700x539
2026-12-02 08:31:43 UTC  CROP  P13 P13_c01.jpg scan_box=1521,327,1609,386 size=700x469
2026-12-02 08:31:43 UTC  CROP  P14 P14_c01.jpg scan_box=205,399,275,447 size=700x480
2026-12-02 08:31:43 UTC  CROP  P15 P15_c01.jpg scan_box=592,389,686,452 size=700x469
2026-12-02 08:31:43 UTC  CROP  P16 P16_c01.jpg scan_box=1463,389,1524,441 size=700x597
2026-12-02 08:31:43 UTC  CROP  P17 P17_c01.jpg scan_box=1527,376,1620,447 size=700x534
2026-12-02 08:31:44 UTC  CROP  P18 P18_c01.jpg scan_box=207,451,280,508 size=700x547
2026-12-02 08:31:44 UTC  CROP  P19 P19_c01.jpg scan_box=328,456,649,507 size=700x111
2026-12-02 08:31:44 UTC  CROP  P20 P20_c01.jpg scan_box=1463,442,1521,496 size=700x652
2026-12-02 08:31:44 UTC  CROP  P21 P21_c01.jpg scan_box=1554,435,1626,488 size=700x515
2026-12-02 08:31:44 UTC  CROP  P22 P22_c01.jpg scan_box=205,508,281,559 size=700x470
2026-12-02 08:31:45 UTC  CROP  P23 P23_c01.jpg scan_box=304,507,637,558 size=700x107
2026-12-02 08:31:45 UTC  CROP  P24 P24_c01.jpg scan_box=1461,489,1527,549 size=700x636
2026-12-02 08:31:45 UTC  CROP  P25 P25_c01.jpg scan_box=1549,486,1635,543 size=700x464
2026-12-02 08:32:15 UTC  CROP  P26 P26_c01.jpg scan_box=206,556,281,609 size=700x495
2026-12-02 08:32:15 UTC  CROP  P27 P27_c01.jpg scan_box=307,555,669,612 size=700x110
2026-12-02 08:32:15 UTC  CROP  P28 P28_c01.jpg scan_box=1460,544,1529,600 size=700x568
2026-12-02 08:32:15 UTC  CROP  P29 P29_c01.jpg scan_box=1547,539,1654,605 size=700x432
2026-12-02 08:32:16 UTC  CROP  P30 P30_c01.jpg scan_box=205,615,279,664 size=700x464
2026-12-02 08:32:16 UTC  CROP  P31 P31_c01.jpg scan_box=928,604,1090,658 size=700x233
2026-12-02 08:32:16 UTC  CROP  P32 P32_c01.jpg scan_box=1463,603,1531,653 size=700x515
2026-12-02 08:32:16 UTC  CROP  P33 P33_c01.jpg scan_box=1535,598,1634,661 size=700x445
2026-12-02 08:32:16 UTC  CROP  P34 P34_c01.jpg scan_box=205,665,281,717 size=700x479
2026-12-02 08:32:16 UTC  CROP  P35 P35_c01.jpg scan_box=357,658,798,712 size=700x86
2026-12-02 08:32:17 UTC  CROP  P36 P36_c01.jpg scan_box=1467,653,1528,707 size=700x620
2026-12-02 08:32:17 UTC  CROP  P37 P37_c01.jpg scan_box=1536,643,1630,705 size=700x462
2026-12-02 08:32:17 UTC  CROP  P38 P38_c01.jpg scan_box=211,714,299,763 size=700x390
2026-12-02 08:32:17 UTC  CROP  P39 P39_c01.jpg scan_box=777,709,958,765 size=700x217
2026-12-02 08:32:17 UTC  CROP  P40 P40_c01.jpg scan_box=1467,709,1526,762 size=700x629
2026-12-02 08:32:17 UTC  CROP  P41 P41_c01.jpg scan_box=1537,700,1629,767 size=700x510
2026-12-02 08:32:17 UTC  CROP  P42 P42_c01.jpg scan_box=211,767,292,822 size=700x475
2026-12-02 08:32:18 UTC  CROP  P43 P43_c01.jpg scan_box=473,763,782,816 size=700x120
2026-12-02 08:32:18 UTC  CROP  P44 P44_c01.jpg scan_box=1464,758,1529,813 size=700x592
2026-12-02 08:32:18 UTC  CROP  P45 P45_c01.jpg scan_box=1539,750,1629,815 size=700x506
2026-12-02 08:32:18 UTC  CROP  P46 P46_c01.jpg scan_box=209,823,292,872 size=700x413
2026-12-02 08:32:18 UTC  CROP  P47 P47_c01.jpg scan_box=433,819,512,874 size=700x487
2026-12-02 08:32:18 UTC  CROP  P48 P48_c01.jpg scan_box=1464,812,1524,869 size=700x665
2026-12-02 08:32:19 UTC  CROP  P49 P49_c01.jpg scan_box=1539,800,1629,871 size=700x552
2026-12-02 08:32:19 UTC  CROP  P50 P50_c01.jpg scan_box=209,874,292,932 size=700x489
2026-12-02 08:32:39 UTC  CROP  P51 P51_c01.jpg scan_box=426,874,524,931 size=700x407
2026-12-02 08:32:39 UTC  CROP  P51 P51_c02.jpg scan_box=660,860,744,928 size=700x567
2026-12-02 08:32:39 UTC  CROP  P52 P52_c01.jpg scan_box=1464,867,1527,924 size=700x633
2026-12-02 08:32:39 UTC  CROP  P53 P53_c01.jpg scan_box=1537,860,1628,924 size=700x492
2026-12-02 08:32:39 UTC  CROP  P54 P54_c01.jpg scan_box=209,931,294,981 size=700x412
2026-12-02 08:32:40 UTC  CROP  P55 P55_c01.jpg scan_box=312,924,785,978 size=700x80
2026-12-02 08:32:40 UTC  CROP  P56 P56_c01.jpg scan_box=1465,919,1527,975 size=700x632
2026-12-02 08:32:40 UTC  CROP  P57 P57_c01.jpg scan_box=1537,912,1626,980 size=700x535
2026-12-02 08:32:40 UTC  CROP  P58 P58_c01.jpg scan_box=209,981,294,1032 size=700x420
2026-12-02 08:32:40 UTC  CROP  P59 P59_c01.jpg scan_box=308,979,606,1032 size=700x124
2026-12-02 08:32:40 UTC  CROP  P60 P60_c01.jpg scan_box=1466,972,1528,1028 size=700x632
2026-12-02 08:32:41 UTC  CROP  P61 P61_c01.jpg scan_box=1561,963,1644,1029 size=700x557
2026-12-02 08:32:41 UTC  CROP  P62 P62_c01.jpg scan_box=1219,1024,1355,1082 size=700x299
2026-12-02 08:32:41 UTC  CROP  P63 P63_c01.jpg scan_box=1466,1026,1527,1080 size=700x620
2026-12-02 08:32:41 UTC  CROP  P64 P64_c01.jpg scan_box=1557,1022,1644,1083 size=700x491
2026-12-02 08:32:41 UTC  CROP  P65 P65_c01.jpg scan_box=209,1089,292,1141 size=700x439
2026-12-02 08:32:41 UTC  CROP  P66 P66_c01.jpg scan_box=463,1086,629,1137 size=700x215
2026-12-02 08:32:41 UTC  CROP  P67 P67_c01.jpg scan_box=1464,1077,1527,1134 size=700x633
2026-12-02 08:32:42 UTC  CROP  P68 P68_c01.jpg scan_box=1540,1066,1629,1136 size=700x551
2026-12-02 08:32:42 UTC  CROP  P69 P69_c01.jpg scan_box=538,1249,749,1292 size=700x143
2026-12-02 08:32:42 UTC  CROP  P69 P69_c02.jpg scan_box=1057,1250,1138,1294 size=700x380
2026-12-02 08:32:42 UTC  CROP  P69 P69_c03.jpg scan_box=1605,1244,1684,1290 size=700x408
2026-12-02 08:32:42 UTC  CROP  P69 P69_c04.jpg scan_box=1021,1277,1123,1329 size=700x357
2026-12-02 08:32:42 UTC  CROP  P69 P69_c05.jpg scan_box=1221,1320,1279,1362 size=700x507
2026-12-02 08:34:47 UTC  READINGS  places=69 letters=138 seen_sha256=dff75fb6f1d235ebeb87723cf1887df9c6e00ea5d18db51e0ced46d4d60d5236
2026-12-02 08:37:44 UTC  APPLY  places=69 changed=5 page_sha256=3b029a7c66f4d9ba9f861c90dedce1a6c2ee6f99dbb40689c749d8e2638a5d68 answers_sha256=6bdba9c9a55f68f1add484c510f4f79d5f26570263dcf6464f7648ebf240bb2e unknown_commands=0
2026-12-02 08:37:44 UTC  DONE  all conditions hold
2026-12-02 08:49:43 UTC  DONE  all conditions hold
```
