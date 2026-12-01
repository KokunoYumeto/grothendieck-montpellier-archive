# How the run worked: FIXA66_83_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_092

Page: cote 83, scan 92. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:15:52 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=18
2026-12-01 15:16:24 UTC  CROP  P01 P01_c01.jpg scan_box=593,97,759,184 size=700x367
2026-12-01 15:16:24 UTC  CROP  P01 P01_c02.jpg scan_box=845,83,1111,178 size=700x250
2026-12-01 15:16:24 UTC  CROP  P01 P01_c03.jpg scan_box=1167,106,1321,182 size=700x345
2026-12-01 15:16:24 UTC  CROP  P02 P02_c01.jpg scan_box=805,307,1010,393 size=700x294
2026-12-01 15:16:24 UTC  CROP  P02 P02_c02.jpg scan_box=1052,301,1283,388 size=700x264
2026-12-01 15:16:24 UTC  CROP  P02 P02_c03.jpg scan_box=1343,300,1465,384 size=700x482
2026-12-01 15:16:24 UTC  CROP  P05 P05_c01.jpg scan_box=718,570,947,644 size=700x226
2026-12-01 15:16:24 UTC  CROP  P06 P06_c01.jpg scan_box=990,566,1152,639 size=700x315
2026-12-01 15:16:24 UTC  CROP  P07 P07_c01.jpg scan_box=1191,549,1484,632 size=700x198
2026-12-01 15:16:24 UTC  CROP  P08 P08_c01.jpg scan_box=802,823,1108,916 size=700x213
2026-12-01 15:16:24 UTC  CROP  P08 P08_c02.jpg scan_box=1155,820,1534,908 size=700x163
2026-12-01 15:16:24 UTC  CROP  P09 P09_c01.jpg scan_box=564,943,869,1013 size=700x161
2026-12-01 15:16:24 UTC  CROP  P10 P10_c01.jpg scan_box=532,1023,756,1128 size=700x328
2026-12-01 15:16:24 UTC  CROP  P10 P10_c02.jpg scan_box=790,1038,1241,1129 size=700x141
2026-12-01 15:16:25 UTC  CROP  P10 P10_c03.jpg scan_box=1334,1022,1572,1116 size=700x276
2026-12-01 15:16:25 UTC  CROP  P11 P11_c01.jpg scan_box=1145,1141,1477,1205 size=700x135
2026-12-01 15:16:25 UTC  CROP  P12 P12_c01.jpg scan_box=653,1311,876,1412 size=700x317
2026-12-01 15:16:25 UTC  CROP  P12 P12_c02.jpg scan_box=871,1297,1185,1396 size=700x221
2026-12-01 15:16:25 UTC  CROP  P13 P13_c01.jpg scan_box=829,1414,1061,1493 size=700x238
2026-12-01 15:16:25 UTC  CROP  P16 P16_c01.jpg scan_box=1518,1663,1633,1762 size=700x603
2026-12-01 15:16:25 UTC  CROP  P17 P17_c01.jpg scan_box=611,1831,849,1917 size=700x253
2026-12-01 15:16:25 UTC  CROP  P17 P17_c02.jpg scan_box=868,1819,1026,1918 size=700x439
2026-12-01 15:16:25 UTC  CROP  P18 P18_c01.jpg scan_box=1124,1843,1205,1916 size=700x631
2026-12-01 15:16:25 UTC  CROP  P19 P19_c01.jpg scan_box=1144,1894,1639,1973 size=700x112
2026-12-01 15:16:25 UTC  CROP  P20 P20_c01.jpg scan_box=228,1930,571,2072 size=700x290
2026-12-01 15:16:25 UTC  CROP  P20 P20_c02.jpg scan_box=606,1935,1077,2047 size=700x166
2026-12-01 15:16:25 UTC  CROP  P22 P22_c01.jpg scan_box=298,2074,679,2165 size=700x167
2026-12-01 15:16:25 UTC  CROP  P22 P22_c02.jpg scan_box=666,2053,1242,2140 size=700x106
2026-12-01 15:16:25 UTC  CROP  P24 P24_c01.jpg scan_box=1216,2248,1354,2326 size=700x396
2026-12-01 15:16:25 UTC  CROP  P26 P26_c01.jpg scan_box=18,1770,230,2012 size=613x700 on=G05
2026-12-01 15:16:25 UTC  CROP  P26 P26_c02.jpg scan_box=18,1960,237,2319 size=427x700 on=G05
2026-12-01 15:17:10 UTC  READINGS  places=19 letters=34 seen_sha256=b6c0e4dc76c0704d434039de982b292a822ac537a190dc48ccf8deebe7073f78
2026-12-01 15:17:38 UTC  CROP  P07 P07_c02.jpg scan_box=1203,547,1358,627 size=700x361
2026-12-01 15:17:38 UTC  CROP  P10 P10_c04.jpg scan_box=693,1039,753,1106 size=627x700
2026-12-01 15:17:38 UTC  CROP  P11 P11_c02.jpg scan_box=251,1202,367,1286 size=700x507
2026-12-01 15:17:38 UTC  CROP  P17 P17_c03.jpg scan_box=601,1793,996,1918 size=700x222 on=page.jpg
2026-12-01 15:17:38 UTC  CROP  P19 P19_c02.jpg scan_box=1172,1834,1481,1959 size=700x283
2026-12-01 15:17:38 UTC  CROP  P24 P24_c02.jpg scan_box=1213,2242,1656,2324 size=700x130
2026-12-01 15:17:38 UTC  CROP  P26 P26_c03.jpg scan_box=14,1782,264,2315 size=328x700 on=G05
2026-12-01 15:18:05 UTC  CROP  P22 P22_c03.jpg scan_box=1073,2067,1198,2120 size=700x297
2026-12-01 15:18:05 UTC  CROP  P12 P12_c03.jpg scan_box=1017,1291,1122,1390 size=700x660
2026-12-01 15:18:05 UTC  CROP  P10 P10_c05.jpg scan_box=1448,1016,1578,1125 size=700x587
2026-12-01 15:19:16 UTC  APPLY  places=19 changed=5 page_sha256=97b1ed17653c909b2d33ad20754f9309185fe5a65d3a15c191e07a9911b70c80 answers_sha256=f586ccb6c43542b9de329a9497293ec22ac81b4937d0e6e463494e39cfbc3bf0 unknown_commands=0
2026-12-01 15:19:17 UTC  DONE  all conditions hold
2026-12-01 15:43:54 UTC  DONE  all conditions hold
```
