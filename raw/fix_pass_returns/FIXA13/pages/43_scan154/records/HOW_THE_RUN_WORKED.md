# How the run worked: FIXA13_43_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA13_43_154

Page: cote 43, scan 154. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:52:11 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=23
2026-12-01 10:52:29 UTC  CROP  P01 P01_c01.jpg scan_box=587,71,985,173 size=700x179
2026-12-01 10:52:30 UTC  CROP  P02 P02_c01.jpg scan_box=1217,84,1575,204 size=700x235
2026-12-01 10:52:30 UTC  CROP  P04 P04_c01.jpg scan_box=1417,235,1671,368 size=700x367
2026-12-01 10:52:31 UTC  CROP  P04 P04_c02.jpg scan_box=279,390,848,482 size=700x113
2026-12-01 10:52:31 UTC  CROP  P05 P05_c01.jpg scan_box=785,501,1011,617 size=700x359
2026-12-01 10:52:31 UTC  CROP  P06 P06_c01.jpg scan_box=530,615,622,680 size=700x495
2026-12-01 10:52:32 UTC  CROP  P07 P07_c01.jpg scan_box=653,606,747,677 size=700x529
2026-12-01 10:52:40 UTC  CROP  P08 P08_c01.jpg scan_box=320,743,953,827 size=700x93
2026-12-01 10:52:41 UTC  CROP  P09 P09_c01.jpg scan_box=1161,666,1485,780 size=700x246
2026-12-01 10:52:41 UTC  CROP  P10 P10_c01.jpg scan_box=318,822,646,931 size=700x233
2026-12-01 10:52:42 UTC  CROP  P11 P11_c01.jpg scan_box=531,1081,609,1148 size=700x601
2026-12-01 10:52:42 UTC  CROP  P12 P12_c01.jpg scan_box=334,1191,434,1273 size=700x574
2026-12-01 10:52:42 UTC  CROP  P13 P13_c01.jpg scan_box=977,1189,1583,1266 size=700x89
2026-12-01 10:52:43 UTC  CROP  P13 P13_c02.jpg scan_box=342,1303,713,1387 size=700x158
2026-12-01 10:52:43 UTC  CROP  P14 P14_c01.jpg scan_box=807,1394,1108,1493 size=700x230
2026-12-01 10:52:53 UTC  CROP  P15 P15_c01.jpg scan_box=530,1513,637,1587 size=700x484
2026-12-01 10:52:54 UTC  CROP  P16 P16_c01.jpg scan_box=890,1482,1007,1565 size=700x497
2026-12-01 10:52:54 UTC  CROP  P17 P17_c01.jpg scan_box=875,1580,1399,1677 size=700x130
2026-12-01 10:52:55 UTC  CROP  P18 P18_c01.jpg scan_box=380,1696,642,1786 size=700x240
2026-12-01 10:52:55 UTC  CROP  P19 P19_c01.jpg scan_box=1361,1680,1583,1774 size=700x296
2026-12-01 10:52:55 UTC  CROP  P20 P20_c01.jpg scan_box=388,1798,1020,1898 size=700x111
2026-12-01 10:52:56 UTC  CROP  P21 P21_c01.jpg scan_box=400,1922,483,1994 size=700x607
2026-12-01 10:52:56 UTC  CROP  P22 P22_c01.jpg scan_box=651,1905,909,2002 size=700x263
2026-12-01 10:52:57 UTC  CROP  P23 P23_c01.jpg scan_box=1268,2034,1519,2097 size=700x176
2026-12-01 10:53:08 UTC  CROP  P23 P23_c02.jpg scan_box=1268,1998,1523,2090 size=700x253
2026-12-01 10:53:09 UTC  CROP  P24 P24_c01.jpg scan_box=29,1800,434,1950 size=700x259 on=G04
2026-12-01 10:53:09 UTC  CROP  P24 P24_c02.jpg scan_box=36,1874,450,2005 size=700x221 on=G04
2026-12-01 10:53:09 UTC  CROP  P24 P24_c03.jpg scan_box=23,1950,401,2115 size=700x306 on=G04
2026-12-01 10:53:10 UTC  CROP  P03 P03_c01.jpg scan_box=1450,98,1656,192 size=700x319 on=G01
2026-12-01 10:53:10 UTC  CROP  P08 P08_c02.jpg scan_box=312,738,698,821 size=700x151
2026-12-01 10:53:11 UTC  CROP  P01 P01_c02.jpg scan_box=592,76,720,158 size=700x448
2026-12-01 10:53:11 UTC  CROP  P18 P18_c02.jpg scan_box=473,1704,576,1769 size=700x442
2026-12-01 10:53:39 UTC  READINGS  places=24 letters=39 seen_sha256=3f4f2813d7abd1f5eaa071c3a5fb261538a7ffd62ed384f2965c8163b604ddba
2026-12-01 10:54:02 UTC  CROP  P13 P13_c03.jpg scan_box=982,1191,1584,1252 size=700x71
2026-12-01 10:54:02 UTC  CROP  P13 P13_c04.jpg scan_box=346,1312,702,1382 size=700x138
2026-12-01 10:54:03 UTC  CROP  P17 P17_c02.jpg scan_box=880,1593,1392,1677 size=700x115
2026-12-01 10:54:03 UTC  CROP  P24 P24_c04.jpg scan_box=111,1786,431,1913 size=700x278 on=G04
2026-12-01 10:54:03 UTC  CROP  P08 P08_c03.jpg scan_box=1480,616,1638,687 size=700x315
2026-12-01 10:54:04 UTC  CROP  P20 P20_c02.jpg scan_box=400,1802,649,1883 size=700x228
2026-12-01 10:54:24 UTC  CROP  P05 P05_c02.jpg scan_box=785,538,911,615 size=700x428
2026-12-01 10:54:25 UTC  CROP  P14 P14_c02.jpg scan_box=828,1429,940,1496 size=700x419
2026-12-01 10:54:25 UTC  CROP  P24 P24_c05.jpg scan_box=118,1932,409,2095 size=700x392 on=G04
2026-12-01 10:54:26 UTC  CROP  P02 P02_c02.jpg scan_box=1242,108,1358,204 size=700x579
2026-12-01 10:55:09 UTC  APPLY  places=24 changed=10 page_sha256=348d9edac9372f484f12df9061a4505e884de58d1ed42b7c895bd952594dd249 answers_sha256=e44003eccc4fbf6b66def7e5f208318fc3c953782bbedcba17c1ed8a402c614e unknown_commands=0
2026-12-01 10:55:31 UTC  DONE  all conditions hold
2026-12-01 11:25:41 UTC  DONE  all conditions hold
```
