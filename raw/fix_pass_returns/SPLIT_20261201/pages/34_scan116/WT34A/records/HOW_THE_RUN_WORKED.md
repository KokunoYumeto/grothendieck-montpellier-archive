# How the run worked: WT34A_34_116

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_116

Page: cote 34, scan 116. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| PLAIN | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 14:18:27 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=18
2026-12-01 14:18:54 UTC  CROP  P01 P01_c01.jpg scan_box=218,55,426,137 size=700x276
2026-12-01 14:18:54 UTC  CROP  P03 P03_c01.jpg scan_box=546,55,644,116 size=700x436
2026-12-01 14:18:54 UTC  CROP  P06 P06_c01.jpg scan_box=705,143,908,213 size=700x241
2026-12-01 14:18:54 UTC  CROP  P06 P06_c02.jpg scan_box=898,143,1182,207 size=700x158
2026-12-01 14:18:55 UTC  CROP  P07 P07_c01.jpg scan_box=999,220,1241,284 size=700x185
2026-12-01 14:18:55 UTC  CROP  P09 P09_c01.jpg scan_box=250,478,358,532 size=700x350
2026-12-01 14:18:55 UTC  CROP  P10 P10_c01.jpg scan_box=517,468,583,517 size=700x520
2026-12-01 14:18:55 UTC  CROP  P11 P11_c01.jpg scan_box=1115,460,1194,515 size=700x487
2026-12-01 14:18:56 UTC  CROP  P12 P12_c01.jpg scan_box=1361,458,1441,520 size=700x542
2026-12-01 14:18:56 UTC  CROP  P13 P13_c01.jpg scan_box=443,532,725,604 size=700x179
2026-12-01 14:18:56 UTC  CROP  P17 P17_c01.jpg scan_box=1287,764,1386,818 size=700x382
2026-12-01 14:18:56 UTC  CROP  P18 P18_c01.jpg scan_box=251,837,445,945 size=700x390
2026-12-01 14:18:56 UTC  CROP  P19 P19_c01.jpg scan_box=711,811,1091,921 size=700x203
2026-12-01 14:18:57 UTC  CROP  P20 P20_c01.jpg scan_box=919,846,997,910 size=700x574
2026-12-01 14:18:57 UTC  CROP  P21 P21_c01.jpg scan_box=276,971,395,1061 size=700x529
2026-12-01 14:18:57 UTC  CROP  P25 P25_c01.jpg scan_box=261,1403,483,1472 size=700x218
2026-12-01 14:18:57 UTC  CROP  P28 P28_c01.jpg scan_box=299,1666,402,1725 size=700x401
2026-12-01 14:18:58 UTC  CROP  P29 P29_c01.jpg scan_box=878,1710,967,1773 size=700x496
2026-12-01 14:18:58 UTC  CROP  P32 P32_c01.jpg scan_box=634,2056,908,2121 size=700x166
2026-12-01 14:18:58 UTC  CROP  P32 P32_c02.jpg scan_box=924,2017,1174,2111 size=700x263
2026-12-01 14:18:59 UTC  CROP  P32 P32_c03.jpg scan_box=1176,2018,1400,2112 size=700x294
2026-12-01 14:18:59 UTC  CROP  P32 P32_c04.jpg scan_box=1397,2015,1588,2106 size=700x334
2026-12-01 14:21:05 UTC  CROP  P32 P32_c05.jpg scan_box=1516,2016,1684,2143 size=700x529 on=page.jpg
2026-12-01 14:21:05 UTC  CROP  P32 P32_c06.jpg scan_box=1198,2047,1293,2113 size=700x486 on=G06
2026-12-01 14:21:05 UTC  CROP  P32 P32_c07.jpg scan_box=867,383,980,450 size=700x415 on=G02
2026-12-01 14:21:06 UTC  CROP  P32 P32_c08.jpg scan_box=596,383,657,446 size=678x700 on=G02
2026-12-01 14:21:06 UTC  CROP  P18 P18_c02.jpg scan_box=272,877,378,933 size=700x370 on=G03
2026-12-01 14:21:06 UTC  CROP  P19 P19_c02.jpg scan_box=840,814,1082,872 size=700x168 on=G03
2026-12-01 14:21:07 UTC  CROP  P28 P28_c02.jpg scan_box=556,702,679,749 size=700x267 on=G03
2026-12-01 14:21:07 UTC  CROP  P21 P21_c02.jpg scan_box=322,941,387,1031 size=506x700 on=G03
2026-12-01 14:21:44 UTC  READINGS  places=18 letters=28 seen_sha256=c557a2bb58aa0740a5676413d4a493c3c693ce3b4b975f70a6584be70d4e4123
2026-12-01 14:22:16 UTC  CROP  P03 P03_c02.jpg scan_box=631,202,733,266 size=700x439 on=G01
2026-12-01 14:22:16 UTC  CROP  P03 P03_c03.jpg scan_box=495,383,546,430 size=700x645 on=G02
2026-12-01 14:22:16 UTC  CROP  P03 P03_c04.jpg scan_box=1460,44,1582,96 size=700x298 on=G01
2026-12-01 14:22:16 UTC  CROP  P07 P07_c02.jpg scan_box=1165,236,1235,281 size=700x450 on=G01
2026-12-01 14:22:17 UTC  CROP  P07 P07_c03.jpg scan_box=754,886,842,965 size=700x628 on=G03
2026-12-01 14:22:17 UTC  CROP  P11 P11_c02.jpg scan_box=1222,454,1312,508 size=700x420 on=G02
2026-12-01 14:22:17 UTC  CROP  P32 P32_c09.jpg scan_box=893,705,956,746 size=700x456 on=G03
2026-12-01 14:22:17 UTC  CROP  P32 P32_c10.jpg scan_box=940,2037,1084,2107 size=700x340 on=G06
2026-12-01 14:23:10 UTC  APPLY  places=18 changed=8 page_sha256=cded8acd7bc3edc194b0e1c38ab21d88af099f5d7f8ecd248909728c65189de7 answers_sha256=7f64540ebf00935434a09be7c9e0cebe94634be1980a454de1a97bc9ad99d590 unknown_commands=0
2026-12-01 14:23:11 UTC  DONE  all conditions hold
2026-12-01 14:36:28 UTC  DONE  all conditions hold
2026-12-01 14:38:40 UTC  READINGS  places=18 letters=28 seen_sha256=5bb04760d971821bbec89a7a1669f8fda6ce65cc2516100a3e0199b26e7e6bb1
2026-12-01 14:38:40 UTC  APPLY  places=18 changed=8 page_sha256=cded8acd7bc3edc194b0e1c38ab21d88af099f5d7f8ecd248909728c65189de7 answers_sha256=7f64540ebf00935434a09be7c9e0cebe94634be1980a454de1a97bc9ad99d590 unknown_commands=0
2026-12-01 14:38:40 UTC  DONE  all conditions hold
2026-12-01 14:38:42 UTC  DONE  all conditions hold
```
