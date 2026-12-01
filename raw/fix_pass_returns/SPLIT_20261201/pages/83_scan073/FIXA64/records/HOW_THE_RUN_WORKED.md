# How the run worked: FIXA64_83_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA64_83_073

Page: cote 83, scan 73. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 54 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:36:46 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=20
2026-12-01 15:37:04 UTC  CROP  P01 P01_c01.jpg scan_box=782,47,934,158 size=700x511
2026-12-01 15:37:04 UTC  CROP  P02 P02_c01.jpg scan_box=1131,54,1310,158 size=700x407
2026-12-01 15:37:04 UTC  CROP  P03 P03_c01.jpg scan_box=440,174,689,292 size=700x332
2026-12-01 15:37:04 UTC  CROP  P03 P03_c02.jpg scan_box=679,153,742,259 size=416x700
2026-12-01 15:37:04 UTC  CROP  P04 P04_c01.jpg scan_box=1214,358,1389,467 size=700x436
2026-12-01 15:37:04 UTC  CROP  P05 P05_c01.jpg scan_box=589,483,708,558 size=700x441
2026-12-01 15:37:04 UTC  CROP  P05 P05_c02.jpg scan_box=962,457,1118,558 size=700x453
2026-12-01 15:37:04 UTC  CROP  P05 P05_c03.jpg scan_box=1096,462,1443,551 size=700x180
2026-12-01 15:37:05 UTC  CROP  P06 P06_c01.jpg scan_box=726,573,1136,676 size=700x176
2026-12-01 15:37:05 UTC  CROP  P07 P07_c01.jpg scan_box=1212,542,1442,649 size=700x326
2026-12-01 15:37:05 UTC  CROP  P08 P08_c01.jpg scan_box=772,670,952,765 size=700x369
2026-12-01 15:37:05 UTC  CROP  P09 P09_c01.jpg scan_box=972,637,1122,749 size=700x523
2026-12-01 15:37:05 UTC  CROP  P10 P10_c01.jpg scan_box=1129,632,1263,745 size=700x590
2026-12-01 15:37:05 UTC  CROP  P11 P11_c01.jpg scan_box=611,767,881,906 size=700x360
2026-12-01 15:37:05 UTC  CROP  P11 P11_c02.jpg scan_box=848,757,1164,902 size=700x321
2026-12-01 15:37:05 UTC  CROP  P11 P11_c03.jpg scan_box=1135,721,1442,882 size=700x367
2026-12-01 15:37:05 UTC  CROP  P11 P11_c04.jpg scan_box=1420,709,1663,840 size=700x377
2026-12-01 15:37:25 UTC  CROP  P11 P11_c05.jpg scan_box=865,843,1159,916 size=700x174
2026-12-01 15:37:25 UTC  CROP  P11 P11_c06.jpg scan_box=629,840,1027,940 size=700x176
2026-12-01 15:37:25 UTC  CROP  P12 P12_c01.jpg scan_box=271,978,681,1103 size=700x213
2026-12-01 15:37:25 UTC  CROP  P12 P12_c02.jpg scan_box=667,933,972,1072 size=700x319
2026-12-01 15:37:25 UTC  CROP  P12 P12_c03.jpg scan_box=955,918,1256,1049 size=700x305
2026-12-01 15:37:25 UTC  CROP  P13 P13_c01.jpg scan_box=681,1049,891,1141 size=700x307
2026-12-01 15:37:25 UTC  CROP  P14 P14_c01.jpg scan_box=846,1120,1024,1194 size=700x291
2026-12-01 15:37:25 UTC  CROP  P14 P14_c02.jpg scan_box=981,1117,1108,1194 size=700x424
2026-12-01 15:37:26 UTC  CROP  P15 P15_c01.jpg scan_box=1219,1073,1502,1153 size=700x198
2026-12-01 15:37:26 UTC  CROP  P17 P17_c01.jpg scan_box=310,1320,644,1447 size=700x266
2026-12-01 15:37:26 UTC  CROP  P17 P17_c02.jpg scan_box=620,1296,927,1409 size=700x258
2026-12-01 15:37:26 UTC  CROP  P17 P17_c03.jpg scan_box=910,1270,1274,1382 size=700x215
2026-12-01 15:37:26 UTC  CROP  P17 P17_c04.jpg scan_box=1257,1237,1639,1358 size=700x222
2026-12-01 15:37:26 UTC  CROP  P20 P20_c01.jpg scan_box=1174,1518,1605,1617 size=700x161
2026-12-01 15:37:26 UTC  CROP  P24 P24_c01.jpg scan_box=1137,1918,1248,2011 size=700x586
2026-12-01 15:37:26 UTC  CROP  P26 P26_c01.jpg scan_box=1210,2005,1604,2182 size=700x314
2026-12-01 15:37:26 UTC  CROP  P29 P29_c01.jpg scan_box=275,2260,784,2357 size=700x133
2026-12-01 15:37:44 UTC  CROP  P12 P12_c04.jpg scan_box=265,971,768,1114 size=700x199 on=G03
2026-12-01 15:37:44 UTC  CROP  P12 P12_c05.jpg scan_box=770,930,1259,1055 size=700x179 on=G03
2026-12-01 15:37:44 UTC  CROP  P17 P17_c05.jpg scan_box=87,470,599,710 size=700x328 on=page.jpg
2026-12-01 15:37:44 UTC  CROP  P17 P17_c06.jpg scan_box=79,1228,670,1480 size=700x298 on=page.jpg
2026-12-01 15:37:44 UTC  CROP  P17 P17_c07.jpg scan_box=610,1196,1149,1432 size=700x306 on=page.jpg
2026-12-01 15:37:44 UTC  CROP  P17 P17_c08.jpg scan_box=1137,1177,1652,1432 size=700x347 on=page.jpg
2026-12-01 15:37:44 UTC  CROP  P26 P26_c02.jpg scan_box=1208,2005,1461,2121 size=700x321
2026-12-01 15:37:45 UTC  CROP  P26 P26_c03.jpg scan_box=1337,2040,1580,2128 size=700x253
2026-12-01 15:37:45 UTC  CROP  P29 P29_c02.jpg scan_box=11,2202,555,2350 size=700x190 on=page.jpg
2026-12-01 15:37:45 UTC  CROP  P03 P03_c03.jpg scan_box=187,115,834,307 size=700x208 on=page.jpg
2026-12-01 15:37:58 UTC  CROP  P29 P29_c03.jpg scan_box=311,2242,842,2354 size=700x148 on=page.jpg
2026-12-01 15:37:58 UTC  CROP  P26 P26_c04.jpg scan_box=953,2026,1656,2226 size=700x199 on=page.jpg
2026-12-01 15:37:58 UTC  CROP  P29 P29_c04.jpg scan_box=554,2154,1169,2322 size=700x191 on=page.jpg
2026-12-01 15:37:58 UTC  CROP  P20 P20_c02.jpg scan_box=973,1631,1588,1799 size=700x191 on=page.jpg
2026-12-01 15:37:58 UTC  CROP  P24 P24_c02.jpg scan_box=887,1968,1012,2064 size=700x538 on=G04
2026-12-01 15:37:58 UTC  CROP  P14 P14_c03.jpg scan_box=850,1141,932,1191 size=700x427
2026-12-01 15:37:59 UTC  CROP  P14 P14_c04.jpg scan_box=921,1124,1022,1185 size=700x423
2026-12-01 15:37:59 UTC  CROP  P11 P11_c07.jpg scan_box=921,851,1034,910 size=700x365
2026-12-01 15:37:59 UTC  CROP  P11 P11_c08.jpg scan_box=1006,840,1111,903 size=700x420
2026-12-01 15:37:59 UTC  CROP  P17 P17_c09.jpg scan_box=1368,1348,1644,1500 size=700x386 on=page.jpg
2026-12-01 15:38:52 UTC  READINGS  places=20 letters=37 seen_sha256=5dd705f29a73467745094f6e5cc4fe6f2e6aa721a78f41666a2a034b014662c2
2026-12-01 15:39:17 UTC  CROP  P05 P05_c04.jpg scan_box=736,466,1077,554 size=700x181
2026-12-01 15:39:18 UTC  CROP  P29 P29_c05.jpg scan_box=347,2270,491,2354 size=700x408 on=page.jpg
2026-12-01 15:39:18 UTC  CROP  P03 P03_c04.jpg scan_box=682,158,741,256 size=421x700
2026-12-01 15:39:18 UTC  CROP  P11 P11_c09.jpg scan_box=926,817,997,875 size=700x572
2026-12-01 15:39:18 UTC  CROP  P20 P20_c03.jpg scan_box=1214,1523,1471,1597 size=700x202
2026-12-01 15:39:18 UTC  CROP  P15 P15_c02.jpg scan_box=1293,1094,1396,1146 size=700x353
2026-12-01 15:42:15 UTC  APPLY  places=20 changed=8 page_sha256=ae0cbd24575324e2cc9fb721f278bd35df3a60e31bdfbbfe2f310286dff47f15 answers_sha256=874711e70007d854490260b317462ef274fc69d5300d80e70ace49328ca16551 unknown_commands=0
2026-12-01 15:42:48 UTC  DONE  all conditions hold
2026-12-01 15:43:18 UTC  DONE  all conditions hold
2026-12-01 15:45:35 UTC  DONE  all conditions hold
```
