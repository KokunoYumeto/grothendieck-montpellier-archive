# How the run worked: FIXA40_79_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA40_79_111

Page: cote 79, scan 111. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:32:06 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=16
2026-12-01 15:32:24 UTC  CROP  P01 P01_c01.jpg scan_box=528,164,718,279 size=700x424
2026-12-01 15:32:25 UTC  CROP  P01 P01_c02.jpg scan_box=1063,160,1406,279 size=700x243
2026-12-01 15:32:25 UTC  CROP  P02 P02_c01.jpg scan_box=693,312,892,422 size=700x387
2026-12-01 15:32:26 UTC  CROP  P03 P03_c01.jpg scan_box=1331,290,1628,393 size=700x243
2026-12-01 15:32:26 UTC  CROP  P04 P04_c01.jpg scan_box=1330,394,1612,498 size=700x258
2026-12-01 15:32:27 UTC  CROP  P04 P04_c02.jpg scan_box=1602,392,1655,485 size=399x700
2026-12-01 15:32:27 UTC  CROP  P05 P05_c01.jpg scan_box=964,473,1177,573 size=700x329
2026-12-01 15:32:27 UTC  CROP  P06 P06_c01.jpg scan_box=769,571,896,675 size=700x573
2026-12-01 15:32:28 UTC  CROP  P06 P06_c02.jpg scan_box=786,623,953,749 size=700x528
2026-12-01 15:32:28 UTC  CROP  P06 P06_c03.jpg scan_box=1022,578,1193,687 size=700x446
2026-12-01 15:32:28 UTC  CROP  P07 P07_c01.jpg scan_box=1375,700,1500,803 size=700x577 on=G02
2026-12-01 15:32:29 UTC  CROP  P08 P08_c01.jpg scan_box=459,1028,690,1153 size=700x379
2026-12-01 15:32:30 UTC  CROP  P08 P08_c02.jpg scan_box=696,1012,940,1142 size=700x373
2026-12-01 15:32:32 UTC  CROP  P08 P08_c03.jpg scan_box=920,1000,1105,1123 size=700x465
2026-12-01 15:32:35 UTC  CROP  P08 P08_c04.jpg scan_box=568,1145,849,1265 size=700x299
2026-12-01 15:32:38 UTC  CROP  P08 P08_c05.jpg scan_box=902,1124,1118,1230 size=700x344
2026-12-01 15:32:40 UTC  CROP  P08 P08_c06.jpg scan_box=1075,1108,1437,1233 size=700x242
2026-12-01 15:33:01 UTC  CROP  P07 P07_c02.jpg scan_box=1330,705,1450,801 size=700x560 on=G02
2026-12-01 15:33:01 UTC  CROP  P09 P09_c01.jpg scan_box=884,1306,1161,1421 size=700x291
2026-12-01 15:33:02 UTC  CROP  P09 P09_c02.jpg scan_box=1248,1294,1561,1414 size=700x268
2026-12-01 15:33:02 UTC  CROP  P11 P11_c01.jpg scan_box=1363,1374,1622,1491 size=700x316
2026-12-01 15:33:03 UTC  CROP  P12 P12_c01.jpg scan_box=441,1620,712,1743 size=700x318
2026-12-01 15:33:03 UTC  CROP  P12 P12_c02.jpg scan_box=705,1608,1034,1719 size=700x236
2026-12-01 15:33:03 UTC  CROP  P12 P12_c03.jpg scan_box=1059,1581,1327,1769 size=700x491
2026-12-01 15:33:04 UTC  CROP  P12 P12_c04.jpg scan_box=1364,1548,1536,1648 size=700x407
2026-12-01 15:33:04 UTC  CROP  P13 P13_c01.jpg scan_box=959,1769,1131,1880 size=700x452
2026-12-01 15:33:06 UTC  CROP  P14 P14_c01.jpg scan_box=1453,1737,1577,1840 size=700x581
2026-12-01 15:33:07 UTC  CROP  P15 P15_c01.jpg scan_box=1300,1834,1497,1945 size=700x394
2026-12-01 15:33:09 UTC  CROP  P16 P16_c01.jpg scan_box=604,2062,816,2178 size=700x383
2026-12-01 15:33:09 UTC  CROP  P16 P16_c02.jpg scan_box=768,2052,916,2171 size=700x563
2026-12-01 15:33:10 UTC  CROP  P16 P16_c03.jpg scan_box=889,2047,1039,2144 size=700x453
2026-12-01 15:33:11 UTC  CROP  P18 P18_c01.jpg scan_box=980,2186,1167,2326 size=700x524
2026-12-01 15:33:11 UTC  CROP  P06 P06_c04.jpg scan_box=852,681,938,741 size=700x488 on=G01
2026-12-01 15:33:11 UTC  CROP  P08 P08_c07.jpg scan_box=298,1068,417,1157 size=700x524 on=G02
2026-12-01 15:33:41 UTC  CROP  P04 P04_c03.jpg scan_box=1401,394,1469,476 size=580x700
2026-12-01 15:33:42 UTC  CROP  P07 P07_c03.jpg scan_box=781,405,885,490 size=700x572 on=G01
2026-12-01 15:33:43 UTC  CROP  P07 P07_c04.jpg scan_box=852,476,967,577 size=700x615 on=G01
2026-12-01 15:33:44 UTC  CROP  P12 P12_c05.jpg scan_box=1060,1571,1148,1697 size=489x700
2026-12-01 15:33:46 UTC  CROP  P12 P12_c06.jpg scan_box=1220,1570,1304,1677 size=550x700
2026-12-01 15:33:47 UTC  CROP  P08 P08_c08.jpg scan_box=489,1042,590,1131 size=700x617
2026-12-01 15:33:47 UTC  CROP  P01 P01_c03.jpg scan_box=900,161,1060,274 size=700x494
2026-12-01 15:33:48 UTC  CROP  P09 P09_c03.jpg scan_box=419,1340,886,1461 size=700x181
2026-12-01 15:33:49 UTC  CROP  P06 P06_c05.jpg scan_box=721,717,948,786 size=700x213 on=G01
2026-12-01 15:34:29 UTC  CROP  P01 P01_c04.jpg scan_box=291,200,400,292 size=700x591
2026-12-01 15:34:30 UTC  CROP  P16 P16_c04.jpg scan_box=269,2127,451,2218 size=700x350
2026-12-01 15:34:32 UTC  CROP  P07 P07_c05.jpg scan_box=1461,556,1628,666 size=700x461 on=G01
2026-12-01 15:34:34 UTC  CROP  P09 P09_c04.jpg scan_box=1359,1293,1544,1375 size=700x310
2026-12-01 15:34:37 UTC  CROP  P12 P12_c07.jpg scan_box=1075,1644,1390,1773 size=700x287
2026-12-01 15:35:25 UTC  READINGS  places=16 letters=23 seen_sha256=290daef341fb65c573f04fed18b052977c6bd1437adc79856913f4bd00f94d5a
2026-12-01 15:36:58 UTC  APPLY  places=16 changed=8 page_sha256=2f8e956ba2fee309abe2a2d08ef12c7875e3f7fd96502b5a45cc13c8e815a78d answers_sha256=75e66a31d7863acafde82855ab605c502ea960ef7b1c04623d557383e2635e56 unknown_commands=0
2026-12-01 15:37:19 UTC  DONE  all conditions hold
2026-12-01 15:46:27 UTC  DONE  all conditions hold
```
