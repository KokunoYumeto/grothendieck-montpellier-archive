# How the run worked: FIXA06_43_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA06_43_010

Page: cote 43, scan 10. Written by tools/done.py from out/progress.log, 2026-12-01 10:39:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 47 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

47 places listed.

| by choice | places |
|---|---|
| a letter | 34 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 10 |
| STROKE | 27 |

| confidence | places |
|---|---|
| high | 35 |
| medium | 12 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 10:19:27 UTC  PLACES  places=47 pictures=5 his=0 placed_by_map=0
2026-12-01 10:19:46 UTC  CROP  P01 P01_c01.jpg scan_box=237,51,508,149 size=700x253
2026-12-01 10:19:46 UTC  CROP  P02 P02_c01.jpg scan_box=715,49,911,132 size=700x296
2026-12-01 10:19:46 UTC  CROP  P03 P03_c01.jpg scan_box=1343,74,1452,146 size=700x462
2026-12-01 10:19:46 UTC  CROP  P05 P05_c01.jpg scan_box=1656,87,1720,141 size=700x591
2026-12-01 10:19:46 UTC  CROP  P06 P06_c01.jpg scan_box=1473,132,1716,208 size=700x219
2026-12-01 10:19:46 UTC  CROP  P08 P08_c01.jpg scan_box=1340,181,1425,233 size=700x428
2026-12-01 10:19:47 UTC  CROP  P09 P09_c01.jpg scan_box=236,209,720,303 size=700x136
2026-12-01 10:19:47 UTC  CROP  P10 P10_c01.jpg scan_box=453,209,582,266 size=700x309
2026-12-01 10:19:56 UTC  CROP  P11 P11_c01.jpg scan_box=1165,236,1651,321 size=700x122
2026-12-01 10:19:56 UTC  CROP  P13 P13_c01.jpg scan_box=800,310,1014,403 size=700x304
2026-12-01 10:19:56 UTC  CROP  P13 P13_c02.jpg scan_box=1221,306,1402,399 size=700x360
2026-12-01 10:19:57 UTC  CROP  P14 P14_c01.jpg scan_box=251,495,422,571 size=700x311
2026-12-01 10:19:57 UTC  CROP  P15 P15_c01.jpg scan_box=524,491,730,574 size=700x282
2026-12-01 10:19:57 UTC  CROP  P17 P17_c01.jpg scan_box=526,569,878,669 size=700x199
2026-12-01 10:19:57 UTC  CROP  P18 P18_c01.jpg scan_box=1045,613,1311,668 size=700x145
2026-12-01 10:19:57 UTC  CROP  P22 P22_c01.jpg scan_box=650,769,788,859 size=700x457
2026-12-01 10:20:10 UTC  CROP  P21 P21_c01.jpg scan_box=1561,700,1726,785 size=700x361
2026-12-01 10:20:10 UTC  CROP  P24 P24_c01.jpg scan_box=730,980,832,1076 size=700x659
2026-12-01 10:20:10 UTC  CROP  P25 P25_c01.jpg scan_box=1427,1097,1538,1151 size=700x341
2026-12-01 10:20:10 UTC  CROP  P26 P26_c01.jpg scan_box=449,1189,726,1257 size=700x172
2026-12-01 10:20:10 UTC  CROP  P29 P29_c01.jpg scan_box=838,1233,1310,1314 size=700x120
2026-12-01 10:20:10 UTC  CROP  P30 P30_c01.jpg scan_box=258,1291,356,1381 size=700x643
2026-12-01 10:20:10 UTC  CROP  P31 P31_c01.jpg scan_box=1256,1296,1337,1356 size=700x519
2026-12-01 10:20:10 UTC  CROP  P32 P32_c01.jpg scan_box=1609,1381,1739,1463 size=700x442
2026-12-01 10:20:20 UTC  CROP  P33 P33_c01.jpg scan_box=312,1584,549,1658 size=700x219
2026-12-01 10:20:20 UTC  CROP  P34 P34_c01.jpg scan_box=912,1515,1258,1595 size=700x162
2026-12-01 10:20:21 UTC  CROP  P35 P35_c01.jpg scan_box=1490,1620,1587,1687 size=700x484
2026-12-01 10:20:21 UTC  CROP  P36 P36_c01.jpg scan_box=270,1664,409,1762 size=700x494
2026-12-01 10:20:21 UTC  CROP  P39 P39_c01.jpg scan_box=1086,1778,1320,1850 size=700x215
2026-12-01 10:20:21 UTC  CROP  P40 P40_c01.jpg scan_box=1368,1867,1578,1940 size=700x243
2026-12-01 10:20:21 UTC  CROP  P41 P41_c01.jpg scan_box=369,1989,484,2068 size=700x481
2026-12-01 10:20:21 UTC  CROP  P42 P42_c01.jpg scan_box=1533,1982,1686,2045 size=700x288
2026-12-01 10:20:34 UTC  CROP  P43 P43_c01.jpg scan_box=1046,2055,1232,2119 size=700x241
2026-12-01 10:20:35 UTC  CROP  P44 P44_c01.jpg scan_box=292,2133,432,2233 size=700x500
2026-12-01 10:20:35 UTC  CROP  P45 P45_c01.jpg scan_box=437,2132,760,2214 size=700x178
2026-12-01 10:20:35 UTC  CROP  P38 P38_c01.jpg scan_box=595,1289,699,1358 size=700x464
2026-12-01 10:20:35 UTC  CROP  P47 P47_c01.jpg scan_box=108,1573,165,1641 size=587x700 on=G04
2026-12-01 10:20:36 UTC  CROP  P33 P33_c02.jpg scan_box=639,1575,827,1641 size=700x246
2026-12-01 10:20:48 UTC  CROP  P38 P38_c02.jpg scan_box=729,1782,812,1857 size=700x633 on=G05
2026-12-01 10:20:49 UTC  CROP  P46 P46_c01.jpg scan_box=1611,2124,1730,2201 size=700x453
2026-12-01 10:20:49 UTC  CROP  P04 P04_c01.jpg scan_box=1428,74,1660,143 size=700x208
2026-12-01 10:20:49 UTC  CROP  P37 P37_c01.jpg scan_box=1277,1653,1368,1712 size=700x454
2026-12-01 10:21:26 UTC  READINGS  places=47 letters=78 seen_sha256=7f87802dcd7634828812093e3e2439f6e0f0ed62c036f2ea1ab37d669e52e42f
2026-12-01 10:22:19 UTC  APPLY  places=47 changed=12 page_sha256=7211d76b33ec4549485de4978b98c10888b45bdcb7a9b5d83fa5d54f506615a7 answers_sha256=b7b72cb32c8829d5a0ee57720193d96dd858cc4425b5a9d538cd575d1a6ddece unknown_commands=0
2026-12-01 10:22:40 UTC  APPLY  places=47 changed=12 page_sha256=9b584a8ac9b0296478f39a7afac0bb49104a8989c405732eaa729d0baf29f44c answers_sha256=c186328e57c181e35e48f0a6d5f7c01fed811094305d76faf0a9a8a37afc1d4e unknown_commands=0
2026-12-01 10:22:41 UTC  DONE  all conditions hold
2026-12-01 10:39:51 UTC  DONE  all conditions hold
```
