# How the run worked: FIXA37_79_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA37_79_075

Page: cote 79, scan 75. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:12:54 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=22
2026-12-01 15:13:17 UTC  CROP  P02 P02_c01.jpg scan_box=388,169,497,266 size=700x623
2026-12-01 15:13:17 UTC  CROP  P04 P04_c01.jpg scan_box=1176,162,1316,269 size=700x535
2026-12-01 15:13:17 UTC  CROP  P07 P07_c01.jpg scan_box=1072,263,1322,362 size=700x277
2026-12-01 15:13:17 UTC  CROP  P08 P08_c01.jpg scan_box=1131,348,1349,438 size=700x289
2026-12-01 15:13:17 UTC  CROP  P08 P08_c02.jpg scan_box=1393,367,1658,460 size=700x246
2026-12-01 15:13:17 UTC  CROP  P09 P09_c01.jpg scan_box=701,464,1217,546 size=700x111
2026-12-01 15:13:17 UTC  CROP  P10 P10_c01.jpg scan_box=255,570,463,676 size=700x357
2026-12-01 15:13:17 UTC  CROP  P11 P11_c01.jpg scan_box=503,924,701,990 size=700x233
2026-12-01 15:13:17 UTC  CROP  P13 P13_c01.jpg scan_box=535,1009,650,1107 size=700x597
2026-12-01 15:13:17 UTC  CROP  P14 P14_c01.jpg scan_box=660,985,955,1111 size=700x299
2026-12-01 15:13:17 UTC  CROP  P15 P15_c01.jpg scan_box=477,1230,701,1316 size=700x269
2026-12-01 15:13:17 UTC  CROP  P15 P15_c02.jpg scan_box=885,1192,1055,1311 size=700x490
2026-12-01 15:13:17 UTC  CROP  P15 P15_c03.jpg scan_box=1240,1198,1392,1312 size=700x525
2026-12-01 15:13:17 UTC  CROP  P15 P15_c04.jpg scan_box=1391,1207,1664,1373 size=700x426
2026-12-01 15:13:17 UTC  CROP  P16 P16_c01.jpg scan_box=1009,1395,1151,1508 size=700x557
2026-12-01 15:13:17 UTC  CROP  P18 P18_c01.jpg scan_box=1291,1510,1442,1607 size=700x450
2026-12-01 15:13:17 UTC  CROP  P19 P19_c01.jpg scan_box=810,1636,923,1719 size=700x514
2026-12-01 15:13:17 UTC  CROP  P21 P21_c01.jpg scan_box=1377,1615,1509,1708 size=700x493
2026-12-01 15:13:18 UTC  CROP  P22 P22_c01.jpg scan_box=345,1774,430,1834 size=700x494
2026-12-01 15:13:18 UTC  CROP  P23 P23_c01.jpg scan_box=532,1818,862,1907 size=700x189
2026-12-01 15:13:18 UTC  CROP  P24 P24_c01.jpg scan_box=1181,1792,1559,1880 size=700x163
2026-12-01 15:13:18 UTC  CROP  P27 P27_c01.jpg scan_box=830,2111,885,2186 size=513x700
2026-12-01 15:13:18 UTC  CROP  P28 P28_c01.jpg scan_box=902,2091,1014,2188 size=700x606
2026-12-01 15:13:18 UTC  CROP  P29 P29_c01.jpg scan_box=1395,2069,1542,2165 size=700x457
2026-12-01 15:13:18 UTC  CROP  P31 P31_c01.jpg scan_box=576,2202,693,2273 size=700x425
2026-12-01 15:13:18 UTC  CROP  P32 P32_c01.jpg scan_box=1478,2166,1626,2263 size=700x459
2026-12-01 15:13:18 UTC  CROP  P33 P33_c01.jpg scan_box=3,1902,443,2182 size=700x445 on=page.jpg
2026-12-01 15:13:18 UTC  CROP  P33 P33_c02.jpg scan_box=0,2113,415,2325 size=700x358 on=page.jpg
2026-12-01 15:13:51 UTC  READINGS  places=23 letters=32 seen_sha256=512b9b8f3784936e5149c82d5eeaf3c2391e25385db2e9c1fe6ed7b72100ee09
2026-12-01 15:14:12 UTC  CROP  P24 P24_c02.jpg scan_box=1172,1816,1260,1886 size=700x557
2026-12-01 15:14:12 UTC  CROP  P24 P24_c03.jpg scan_box=532,1821,634,1908 size=700x597 on=G03
2026-12-01 15:14:13 UTC  CROP  P24 P24_c04.jpg scan_box=1455,280,1571,362 size=700x495 on=G01
2026-12-01 15:14:14 UTC  CROP  P33 P33_c03.jpg scan_box=295,1906,674,2182 size=700x510 on=page.jpg
2026-12-01 15:14:14 UTC  CROP  P14 P14_c02.jpg scan_box=646,959,968,1107 size=700x322 on=G02
2026-12-01 15:14:15 UTC  CROP  P27 P27_c02.jpg scan_box=822,2104,897,2189 size=618x700
2026-12-01 15:14:15 UTC  CROP  P32 P32_c02.jpg scan_box=1476,2175,1542,2267 size=502x700
2026-12-01 15:15:50 UTC  APPLY  places=23 changed=7 page_sha256=fcb7b9527e145c05a4ce514fcaa70cd7a82b2e8ca4784e82e48dbc5219b2c969 answers_sha256=bb8a6550bb93b3a071c86786d01971242904991ebdc929c30416062820a976f9 unknown_commands=0
2026-12-01 15:16:12 UTC  DONE  all conditions hold
2026-12-01 15:46:29 UTC  DONE  all conditions hold
```
