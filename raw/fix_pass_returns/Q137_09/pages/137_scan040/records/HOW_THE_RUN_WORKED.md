# How the run worked: Q137_09_137_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_09_137_040

Page: cote 137, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 19:26:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 1 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 26 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 31 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: P17 (none (G03 x1.00)).

## The log

```
2026-12-03 19:11:58 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=41
2026-12-03 19:14:04 UTC  CROP  P01 P01_c01.jpg scan_box=728,154,828,239 size=700x595
2026-12-03 19:14:04 UTC  CROP  P02 P02_c01.jpg scan_box=390,116,772,240 size=700x227
2026-12-03 19:14:05 UTC  CROP  P03 P03_c01.jpg scan_box=427,244,781,316 size=700x142
2026-12-03 19:14:05 UTC  CROP  P06 P06_c01.jpg scan_box=381,364,858,449 size=700x125
2026-12-03 19:14:05 UTC  CROP  P06 P06_c02.jpg scan_box=896,358,1403,448 size=700x124
2026-12-03 19:14:05 UTC  CROP  P08 P08_c01.jpg scan_box=738,668,905,775 size=700x449 on=page.jpg
2026-12-03 19:14:05 UTC  CROP  P11 P11_c01.jpg scan_box=1239,842,1323,911 size=700x575
2026-12-03 19:14:05 UTC  CROP  P12 P12_c01.jpg scan_box=665,901,769,978 size=700x518
2026-12-03 19:14:06 UTC  CROP  P14 P14_c01.jpg scan_box=702,988,1172,1051 size=700x94
2026-12-03 19:14:06 UTC  CROP  P18 P18_c01.jpg scan_box=429,1191,507,1260 size=700x619
2026-12-03 19:14:06 UTC  CROP  P19 P19_c01.jpg scan_box=874,1182,1105,1260 size=700x236
2026-12-03 19:14:06 UTC  CROP  P20 P20_c01.jpg scan_box=1325,1193,1468,1259 size=700x323
2026-12-03 19:14:06 UTC  CROP  P21 P21_c01.jpg scan_box=922,1338,1006,1416 size=700x650
2026-12-03 19:14:06 UTC  CROP  P22 P22_c01.jpg scan_box=1161,1320,1247,1407 size=692x700
2026-12-03 19:14:06 UTC  CROP  P23 P23_c01.jpg scan_box=1276,1305,1429,1416 size=700x508
2026-12-03 19:14:07 UTC  CROP  P24 P24_c01.jpg scan_box=850,1401,968,1495 size=700x558
2026-12-03 19:14:07 UTC  CROP  P25 P25_c01.jpg scan_box=406,1546,479,1616 size=700x671
2026-12-03 19:14:07 UTC  CROP  P26 P26_c01.jpg scan_box=470,1541,565,1616 size=700x553
2026-12-03 19:14:07 UTC  CROP  P27 P27_c01.jpg scan_box=568,1544,661,1611 size=700x504
2026-12-03 19:14:07 UTC  CROP  P28 P28_c01.jpg scan_box=1115,1531,1352,1607 size=700x224
2026-12-03 19:14:07 UTC  CROP  P29 P29_c01.jpg scan_box=406,1620,486,1688 size=700x595
2026-12-03 19:14:07 UTC  CROP  P30 P30_c01.jpg scan_box=573,1618,668,1688 size=700x516
2026-12-03 19:14:08 UTC  CROP  P31 P31_c01.jpg scan_box=726,1613,906,1687 size=700x288
2026-12-03 19:14:08 UTC  CROP  P32 P32_c01.jpg scan_box=1391,1612,1481,1686 size=700x576
2026-12-03 19:14:08 UTC  CROP  P33 P33_c01.jpg scan_box=409,1688,493,1757 size=700x575
2026-12-03 19:14:08 UTC  CROP  P34 P34_c01.jpg scan_box=568,1689,673,1762 size=700x487
2026-12-03 19:14:08 UTC  CROP  P35 P35_c01.jpg scan_box=734,1778,850,1863 size=700x513
2026-12-03 19:14:08 UTC  CROP  P36 P36_c01.jpg scan_box=569,1828,887,1936 size=700x238
2026-12-03 19:14:09 UTC  CROP  P36 P36_c02.jpg scan_box=870,1797,1473,1928 size=700x152
2026-12-03 19:14:09 UTC  CROP  P37 P37_c01.jpg scan_box=363,1968,541,2031 size=700x248
2026-12-03 19:14:09 UTC  CROP  P38 P38_c01.jpg scan_box=753,1958,1085,2029 size=700x150
2026-12-03 19:14:09 UTC  CROP  P39 P39_c01.jpg scan_box=630,2000,1069,2089 size=700x142
2026-12-03 19:14:09 UTC  CROP  P41 P41_c01.jpg scan_box=376,2164,640,2211 size=700x125
2026-12-03 19:14:09 UTC  CROP  P43 P43_c01.jpg scan_box=62,911,388,1396 size=471x700 on=page.jpg
2026-12-03 19:14:10 UTC  CROP  P43 P43_c02.jpg scan_box=62,1369,392,1853 size=477x700 on=page.jpg
2026-12-03 19:14:10 UTC  CROP  P43 P43_c03.jpg scan_box=62,1831,406,2215 size=627x700 on=page.jpg
2026-12-03 19:16:03 UTC  CROP  P43 P43_c04.jpg scan_box=44,1576,392,2075 size=488x700 on=page.jpg
2026-12-03 19:17:13 UTC  READINGS  places=34 letters=67 seen_sha256=4611da7fac96b5cd41bb41f33475b178a0a8a85b577c1d2900383c750d441eb1
2026-12-03 19:19:42 UTC  CROP-REFUSED  P17 used=37 cap=37
2026-12-03 19:19:42 UTC  CROP  X01 X01_c01.jpg scan_box=312,111,774,239 size=700x194 on=G01
2026-12-03 19:19:42 UTC  CROP  X02 X02_c01.jpg scan_box=144,1594,244,1942 size=201x700 on=page.jpg
2026-12-03 19:19:42 UTC  CROP  X03 X03_c01.jpg scan_box=490,986,935,1056 size=700x110 on=G02
2026-12-03 19:19:42 UTC  CROP  X04 X04_c01.jpg scan_box=1274,1312,1438,1410 size=700x418 on=G03
2026-12-03 19:19:43 UTC  CROP  X05 X05_c01.jpg scan_box=317,313,376,366 size=700x629 on=G01
2026-12-03 19:20:59 UTC  CROP  P04 P04_c01.jpg scan_box=869,237,962,307 size=700x527
2026-12-03 19:20:59 UTC  CROP  P07 P07_c01.jpg scan_box=584,519,784,616 size=700x340
2026-12-03 19:20:59 UTC  CROP  P10 P10_c01.jpg scan_box=1152,770,1248,824 size=700x394
2026-12-03 19:20:59 UTC  CROP  P13 P13_c01.jpg scan_box=761,901,841,964 size=700x551
2026-12-03 19:22:55 UTC  CROP  X06 X06_c01.jpg scan_box=1207,546,1343,628 size=700x422 on=G01
2026-12-03 19:22:55 UTC  CROP  X07 X07_c01.jpg scan_box=1156,773,1224,819 size=700x474 on=G02
2026-12-03 19:22:55 UTC  CROP  X08 X08_c01.jpg scan_box=770,908,826,955 size=700x588 on=G02
2026-12-03 19:26:00 UTC  APPLY  places=34 changed=32 page_sha256=fa032449f5cea71dba21086704aad7bb02ec1f5ae538f132a17af5456b458181 answers_sha256=fef648f426754b1e44187f37b0e97378aedf0c4cc47107a1f597889f9475a567 unknown_commands=0
2026-12-03 19:26:00 UTC  DONE  all conditions hold
```
