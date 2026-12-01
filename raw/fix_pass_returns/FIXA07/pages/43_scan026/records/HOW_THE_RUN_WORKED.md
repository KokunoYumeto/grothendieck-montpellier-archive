# How the run worked: FIXA07_43_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA07_43_026

Page: cote 43, scan 26. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 19 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 6 |
| SKELETON | 12 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 15 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 10:42:40 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=0
2026-12-01 10:43:03 UTC  CROP  P24 P24_c01.jpg scan_box=1357,1787,1474,1871 size=700x503
2026-12-01 10:43:04 UTC  CROP  P25 P25_c01.jpg scan_box=1143,1949,1244,2035 size=700x596
2026-12-01 10:43:05 UTC  CROP  P01 P01_c01.jpg scan_box=540,37,687,97 size=700x286
2026-12-01 10:43:06 UTC  CROP  P02 P02_c01.jpg scan_box=360,89,533,157 size=700x275
2026-12-01 10:43:07 UTC  CROP  P03 P03_c01.jpg scan_box=745,109,848,171 size=700x421
2026-12-01 10:43:24 UTC  CROP  P04 P04_c01.jpg scan_box=1371,133,1586,194 size=700x199
2026-12-01 10:43:25 UTC  CROP  P05 P05_c01.jpg scan_box=873,287,1055,368 size=700x312
2026-12-01 10:43:26 UTC  CROP  P06 P06_c01.jpg scan_box=1048,384,1195,441 size=700x271
2026-12-01 10:43:26 UTC  CROP  P07 P07_c01.jpg scan_box=1102,444,1526,514 size=700x116
2026-12-01 10:43:27 UTC  CROP  P07 P07_c02.jpg scan_box=253,551,854,626 size=700x87
2026-12-01 10:43:42 UTC  CROP  P05 P05_c02.jpg scan_box=507,251,1115,407 size=700x180 on=page.jpg
2026-12-01 10:43:43 UTC  CROP  P08 P08_c01.jpg scan_box=1251,494,1750,578 size=700x118
2026-12-01 10:43:44 UTC  CROP  P09 P09_c01.jpg scan_box=242,646,555,711 size=700x145
2026-12-01 10:43:45 UTC  CROP  P10 P10_c01.jpg scan_box=850,683,1260,786 size=700x176
2026-12-01 10:43:46 UTC  CROP  P12 P12_c01.jpg scan_box=1205,926,1650,1016 size=700x142 on=G03
2026-12-01 10:43:57 UTC  CROP  P10 P10_c02.jpg scan_box=541,688,839,769 size=700x190
2026-12-01 10:43:58 UTC  CROP  P11 P11_c01.jpg scan_box=265,946,1022,1036 size=700x83 on=G03
2026-12-01 10:43:59 UTC  CROP  P13 P13_c01.jpg scan_box=934,473,1102,606 size=700x554
2026-12-01 10:44:00 UTC  CROP  P14 P14_c01.jpg scan_box=401,1164,560,1258 size=700x414
2026-12-01 10:44:01 UTC  CROP  P15 P15_c01.jpg scan_box=1477,1164,1545,1240 size=626x700
2026-12-01 10:44:12 UTC  CROP  P11 P11_c02.jpg scan_box=267,949,620,1037 size=700x175 on=G03
2026-12-01 10:44:13 UTC  CROP  P11 P11_c03.jpg scan_box=634,944,1013,1035 size=700x168 on=G03
2026-12-01 10:44:14 UTC  CROP  P13 P13_c02.jpg scan_box=616,1062,743,1168 size=700x584 on=G03
2026-12-01 10:44:15 UTC  CROP  P16 P16_c01.jpg scan_box=284,1266,637,1349 size=700x165
2026-12-01 10:44:16 UTC  CROP  P18 P18_c01.jpg scan_box=1338,1430,1426,1512 size=700x652
2026-12-01 10:44:28 UTC  CROP  P19 P19_c01.jpg scan_box=937,1520,1446,1615 size=700x131
2026-12-01 10:44:29 UTC  CROP  P20 P20_c01.jpg scan_box=1320,1572,1736,1708 size=700x229
2026-12-01 10:44:30 UTC  CROP  P20 P20_c02.jpg scan_box=284,1703,739,1805 size=700x157
2026-12-01 10:44:31 UTC  CROP  P21 P21_c01.jpg scan_box=1590,1698,1721,1795 size=700x518
2026-12-01 10:44:32 UTC  CROP  P22 P22_c01.jpg scan_box=474,1806,564,1886 size=700x622
2026-12-01 10:44:42 UTC  CROP  P23 P23_c01.jpg scan_box=692,1785,786,1880 size=693x700
2026-12-01 10:44:43 UTC  CROP  P26 P26_c01.jpg scan_box=1361,1974,1730,2049 size=700x142
2026-12-01 10:44:44 UTC  CROP  P26 P26_c02.jpg scan_box=312,2101,480,2164 size=700x262 on=G05
2026-12-01 10:44:45 UTC  CROP  P27 P27_c01.jpg scan_box=1006,2157,1409,2198 size=700x71
2026-12-01 10:44:46 UTC  CROP  P28 P28_c01.jpg scan_box=926,2186,1447,2233 size=700x63
2026-12-01 10:45:01 UTC  CROP  P27 P27_c02.jpg scan_box=771,2144,1153,2219 size=700x137
2026-12-01 10:45:02 UTC  CROP  P27 P27_c03.jpg scan_box=1141,2149,1423,2200 size=700x127
2026-12-01 10:45:03 UTC  CROP  P28 P28_c02.jpg scan_box=687,2134,1355,2230 size=700x101 on=page.jpg
2026-12-01 10:45:04 UTC  CROP  P31 P31_c01.jpg scan_box=19,921,272,1121 size=700x553 on=page.jpg
2026-12-01 10:45:05 UTC  CROP  P32 P32_c01.jpg scan_box=15,1583,288,1915 size=576x700 on=page.jpg
2026-12-01 10:45:27 UTC  CROP  P29 P29_c01.jpg scan_box=15,925,276,1129 size=700x547 on=page.jpg
2026-12-01 10:45:28 UTC  CROP  P30 P30_c01.jpg scan_box=23,1575,292,1923 size=541x700 on=page.jpg
2026-12-01 10:45:29 UTC  CROP  P17 P17_c01.jpg scan_box=143,1437,252,1541 size=700x668
2026-12-01 10:45:30 UTC  CROP  P19 P19_c02.jpg scan_box=553,1548,709,1615 size=700x301 on=G04
2026-12-01 10:45:31 UTC  CROP  P28 P28_c03.jpg scan_box=91,2106,796,2230 size=700x123 on=page.jpg
2026-12-01 10:45:58 UTC  CROP  P04 P04_c02.jpg scan_box=1472,142,1585,191 size=700x304
2026-12-01 10:46:00 UTC  CROP  P01 P01_c02.jpg scan_box=645,62,693,96 size=700x496
2026-12-01 10:46:01 UTC  CROP  P16 P16_c02.jpg scan_box=304,1266,595,1357 size=700x219
2026-12-01 10:46:36 UTC  READINGS  places=32 letters=57 seen_sha256=14941a1f55241114938697d7c6be9c80c80fc619171fb99748205ba3a7525671
2026-12-01 10:47:18 UTC  CROP  P10 P10_c03.jpg scan_box=693,687,824,787 size=700x534
2026-12-01 10:47:19 UTC  CROP  P10 P10_c04.jpg scan_box=1072,690,1223,780 size=700x417
2026-12-01 10:47:20 UTC  CROP  P15 P15_c02.jpg scan_box=591,1240,1063,1376 size=700x202 on=page.jpg
2026-12-01 10:47:21 UTC  CROP  P03 P03_c02.jpg scan_box=764,122,862,161 size=700x279
2026-12-01 10:48:22 UTC  APPLY  places=32 changed=24 page_sha256=7de2484f60ca2fad385929a9d7e7457339835d77d319b179ca3a4086b9ef5954 answers_sha256=204c85574e66c282b0d72727d33dd16d6022cd2e75d55d72e3e5c31aca5a62b4 unknown_commands=0
2026-12-01 10:48:38 UTC  CROP  P24 P24_c02.jpg scan_box=1280,1879,1378,1953 size=700x529
2026-12-01 10:48:39 UTC  CROP  P20 P20_c03.jpg scan_box=290,1717,440,1786 size=700x322
2026-12-01 10:48:40 UTC  CROP  P20 P20_c04.jpg scan_box=1503,1640,1726,1705 size=700x204
2026-12-01 10:48:51 UTC  APPLY  places=32 changed=25 page_sha256=be5224621a80c1a7ce54f7dd3e444d450c1c46fd81b5635512d95192bc2a8ff3 answers_sha256=2cca8dab0abf4a7a09eb7177a9bf7e8370fe064fd27777fbcc111f9f2bdb3923 unknown_commands=0
2026-12-01 10:49:08 UTC  DONE  all conditions hold
2026-12-01 10:56:56 UTC  DONE  all conditions hold
2026-12-01 10:58:15 UTC  DONE  all conditions hold
```
