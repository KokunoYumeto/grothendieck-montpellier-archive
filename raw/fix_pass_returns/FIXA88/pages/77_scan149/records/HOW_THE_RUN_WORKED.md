# How the run worked: FIXA88_77_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA88_77_149

Page: cote 77, scan 149. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:57:53 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=0
2026-12-01 10:58:12 UTC  CROP  P01 P01_c01.jpg scan_box=947,74,1168,164 size=700x285
2026-12-01 10:58:12 UTC  CROP  P02 P02_c01.jpg scan_box=1173,162,1353,252 size=700x350
2026-12-01 10:58:12 UTC  CROP  P03 P03_c01.jpg scan_box=707,255,940,337 size=700x246
2026-12-01 10:58:12 UTC  CROP  P03 P03_c02.jpg scan_box=1317,257,1671,359 size=700x202
2026-12-01 10:58:12 UTC  CROP  P04 P04_c01.jpg scan_box=730,368,989,457 size=700x241
2026-12-01 10:58:12 UTC  CROP  P05 P05_c01.jpg scan_box=1362,476,1587,607 size=700x408
2026-12-01 10:58:12 UTC  CROP  P06 P06_c01.jpg scan_box=512,593,698,643 size=700x188
2026-12-01 10:58:21 UTC  CROP  P07 P07_c01.jpg scan_box=417,678,696,757 size=700x198
2026-12-01 10:58:22 UTC  CROP  P08 P08_c01.jpg scan_box=404,1018,585,1180 size=700x627
2026-12-01 10:58:22 UTC  CROP  P09 P09_c01.jpg scan_box=661,959,1210,1105 size=700x186
2026-12-01 10:58:22 UTC  CROP  P10 P10_c01.jpg scan_box=748,1193,953,1268 size=700x256
2026-12-01 10:58:22 UTC  CROP  P10 P10_c02.jpg scan_box=983,1192,1218,1262 size=700x209
2026-12-01 10:58:22 UTC  CROP  P11 P11_c01.jpg scan_box=317,1292,452,1411 size=700x617
2026-12-01 10:58:22 UTC  CROP  P12 P12_c01.jpg scan_box=466,1578,664,1664 size=700x304
2026-12-01 10:58:30 UTC  CROP  P12 P12_c02.jpg scan_box=862,1573,1084,1662 size=700x281
2026-12-01 10:58:30 UTC  CROP  P12 P12_c03.jpg scan_box=1224,1575,1327,1662 size=700x591
2026-12-01 10:58:30 UTC  CROP  P13 P13_c01.jpg scan_box=818,1761,1120,1836 size=700x174 on=G05
2026-12-01 10:58:30 UTC  CROP  P13 P13_c02.jpg scan_box=1157,1753,1303,1839 size=700x412 on=G05
2026-12-01 10:58:30 UTC  CROP  P13 P13_c03.jpg scan_box=1429,1752,1637,1845 size=700x313 on=G05
2026-12-01 10:58:30 UTC  CROP  P14 P14_c01.jpg scan_box=419,1828,1002,1964 size=700x163 on=page.jpg
2026-12-01 10:58:30 UTC  CROP  P14 P14_c02.jpg scan_box=974,1824,1585,1980 size=700x179 on=page.jpg
2026-12-01 10:58:39 UTC  CROP  P14 P14_c03.jpg scan_box=323,1935,966,2060 size=700x136 on=page.jpg
2026-12-01 10:58:39 UTC  CROP  P14 P14_c04.jpg scan_box=866,1923,1621,2064 size=700x131 on=page.jpg
2026-12-01 10:58:39 UTC  CROP  P14 P14_c05.jpg scan_box=319,2027,910,2151 size=700x147 on=page.jpg
2026-12-01 10:58:39 UTC  CROP  P14 P14_c06.jpg scan_box=878,2027,1457,2151 size=700x150 on=page.jpg
2026-12-01 10:59:01 UTC  READINGS  places=14 letters=25 seen_sha256=ac00ebedc81af5e65fa5576ec3d6082f0e1b24a7e893243b7f7f4c3e8618933e
2026-12-01 10:59:17 UTC  CROP  P02 P02_c02.jpg scan_box=1055,165,1163,253 size=700x570
2026-12-01 10:59:17 UTC  CROP  P07 P07_c02.jpg scan_box=337,791,441,885 size=700x633 on=G03
2026-12-01 10:59:17 UTC  CROP  P12 P12_c04.jpg scan_box=1034,1562,1314,1661 size=700x248
2026-12-01 10:59:17 UTC  CROP  P13 P13_c04.jpg scan_box=1537,1754,1640,1842 size=700x598 on=G05
2026-12-01 10:59:48 UTC  APPLY  places=14 changed=5 page_sha256=e27c441eba22c0b41e66e302679d566eb73998028b4eaf5419c1287a712fc357 answers_sha256=8412fb784a22855dde7d8a11ea6cc9987eacda89117a783f290cfa37dcc24271 unknown_commands=0
2026-12-01 10:59:48 UTC  DONE  all conditions hold
2026-12-01 11:20:38 UTC  DONE  all conditions hold
```
