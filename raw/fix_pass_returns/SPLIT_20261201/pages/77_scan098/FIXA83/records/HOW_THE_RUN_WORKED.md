# How the run worked: FIXA83_77_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA83_77_098

Page: cote 77, scan 98. Written by tools/done.py from out/progress.log, 2026-12-01 15:10:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:07:45 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=0
2026-12-01 11:08:50 UTC  CROP  P01 P01_c01.jpg scan_box=420,122,702,240 size=700x293
2026-12-01 11:08:50 UTC  CROP  P01 P01_c02.jpg scan_box=758,152,1174,238 size=700x145
2026-12-01 11:08:50 UTC  CROP  P02 P02_c01.jpg scan_box=799,198,1280,280 size=700x119
2026-12-01 11:08:50 UTC  CROP  P03 P03_c01.jpg scan_box=1293,223,1476,319 size=700x367
2026-12-01 11:08:50 UTC  CROP  P04 P04_c01.jpg scan_box=537,362,957,462 size=700x167
2026-12-01 11:08:50 UTC  CROP  P05 P05_c01.jpg scan_box=1163,349,1337,423 size=700x298
2026-12-01 11:08:50 UTC  CROP  P06 P06_c01.jpg scan_box=1384,348,1651,426 size=700x204
2026-12-01 11:08:50 UTC  CROP  P07 P07_c01.jpg scan_box=468,550,725,655 size=700x286 on=G02
2026-12-01 11:08:50 UTC  CROP  P07 P07_c02.jpg scan_box=1232,536,1495,641 size=700x279 on=G02
2026-12-01 11:08:51 UTC  CROP  P07 P07_c03.jpg scan_box=452,638,772,730 size=700x201 on=G02
2026-12-01 11:08:51 UTC  CROP  P08 P08_c01.jpg scan_box=265,810,552,906 size=700x234 on=G03
2026-12-01 11:08:51 UTC  CROP  P09 P09_c01.jpg scan_box=501,911,792,988 size=700x185
2026-12-01 11:08:51 UTC  CROP  P10 P10_c01.jpg scan_box=578,988,1120,1112 size=700x160
2026-12-01 11:08:51 UTC  CROP  P11 P11_c01.jpg scan_box=259,1206,1024,1350 size=700x132 on=page.jpg
2026-12-01 11:08:52 UTC  CROP  P12 P12_c01.jpg scan_box=401,1324,983,1445 size=700x146 on=G04
2026-12-01 11:08:52 UTC  CROP  P13 P13_c01.jpg scan_box=352,1437,657,1556 size=700x273 on=G04
2026-12-01 11:08:52 UTC  CROP  P13 P13_c02.jpg scan_box=668,1423,1121,1548 size=700x193 on=G04
2026-12-01 15:06:33 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-01 15:07:46 UTC  CROP  P10 P10_c02.jpg scan_box=788,1013,863,1073 size=700x560
2026-12-01 15:07:46 UTC  CROP  P11 P11_c02.jpg scan_box=788,1206,985,1322 size=700x412
2026-12-01 15:07:46 UTC  CROP  P12 P12_c02.jpg scan_box=794,1324,992,1408 size=700x297
2026-12-01 15:07:47 UTC  CROP  P14 P14_c01.jpg scan_box=575,1646,807,1740 size=700x284
2026-12-01 15:07:47 UTC  CROP  P15 P15_c01.jpg scan_box=1087,1669,1317,1820 size=700x460
2026-12-01 15:07:47 UTC  CROP  P15 P15_c02.jpg scan_box=726,1818,1176,1928 size=700x171
2026-12-01 15:07:47 UTC  CROP  P16 P16_c01.jpg scan_box=461,1944,737,2049 size=700x266
2026-12-01 15:07:47 UTC  CROP  P16 P16_c02.jpg scan_box=858,1940,1116,2022 size=700x222
2026-12-01 15:07:47 UTC  CROP  P17 P17_c01.jpg scan_box=279,2096,376,2154 size=700x419
2026-12-01 15:07:47 UTC  CROP  P18 P18_c01.jpg scan_box=889,2020,1134,2126 size=700x303
2026-12-01 15:07:47 UTC  CROP  P18 P18_c02.jpg scan_box=1234,2025,1574,2125 size=700x206
2026-12-01 15:07:47 UTC  CROP  P19 P19_c01.jpg scan_box=613,2128,1001,2216 size=700x159
2026-12-01 15:07:47 UTC  CROP  P20 P20_c01.jpg scan_box=495,2264,737,2323 size=700x171
2026-12-01 15:07:47 UTC  CROP  P20 P20_c02.jpg scan_box=732,2265,1010,2326 size=700x154
2026-12-01 15:07:47 UTC  CROP  P20 P20_c03.jpg scan_box=1007,2242,1239,2335 size=700x281
2026-12-01 15:07:47 UTC  CROP  P20 P20_c04.jpg scan_box=1098,2302,1399,2343 size=700x95
2026-12-01 15:07:47 UTC  CROP  P20 P20_c05.jpg scan_box=1384,2293,1613,2343 size=700x153
2026-12-01 15:08:10 UTC  CROP  P03 P03_c02.jpg scan_box=1307,236,1364,307 size=562x700
2026-12-01 15:08:10 UTC  CROP  P04 P04_c02.jpg scan_box=599,365,683,441 size=700x633
2026-12-01 15:08:10 UTC  CROP  P04 P04_c03.jpg scan_box=742,366,887,434 size=700x328
2026-12-01 15:08:10 UTC  CROP  P07 P07_c04.jpg scan_box=307,483,763,569 size=700x132
2026-12-01 15:08:10 UTC  CROP  P11 P11_c03.jpg scan_box=243,1219,532,1370 size=700x366
2026-12-01 15:08:10 UTC  CROP  P13 P13_c03.jpg scan_box=355,1444,564,1580 size=700x456
2026-12-01 15:08:10 UTC  CROP  P14 P14_c02.jpg scan_box=581,1655,1055,1746 size=700x134
2026-12-01 15:08:10 UTC  CROP  P16 P16_c03.jpg scan_box=783,1944,979,2051 size=700x382
2026-12-01 15:08:10 UTC  CROP  P20 P20_c06.jpg scan_box=999,2308,1150,2343 size=700x162
2026-12-01 15:08:46 UTC  READINGS  places=17 letters=29 seen_sha256=d25a89d84eb2ba8c192385cd09eb6410f5466f2526ce59c18702c4df942effd4
2026-12-01 15:09:16 UTC  CROP  P01 P01_c03.jpg scan_box=568,158,667,213 size=700x389
2026-12-01 15:09:16 UTC  CROP  P07 P07_c05.jpg scan_box=497,553,654,642 size=700x397
2026-12-01 15:09:16 UTC  CROP  P15 P15_c03.jpg scan_box=961,1805,1161,1927 size=700x427 on=G04
2026-12-01 15:09:17 UTC  CROP  P18 P18_c03.jpg scan_box=908,2024,1009,2112 size=700x610
2026-12-01 15:09:17 UTC  CROP  P20 P20_c07.jpg scan_box=1021,2263,1240,2326 size=700x201
2026-12-01 15:10:22 UTC  APPLY  places=17 changed=1 page_sha256=4013bf929fb4cc79384ae226b6941caf32892bd85a785a7ebd61f6b16b513c64 answers_sha256=fba154bdd066eccfe62207ebe99278a033ae1eb7e7a3182ef51f7d019151a2d2 unknown_commands=0
2026-12-01 15:10:24 UTC  DONE  all conditions hold
```
