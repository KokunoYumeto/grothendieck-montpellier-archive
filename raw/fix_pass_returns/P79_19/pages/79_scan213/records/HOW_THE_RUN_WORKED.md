# How the run worked: P79_19_79_213

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_19_79_213

Page: cote 79, scan 213. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 9 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 12 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 18:34:42 UTC  PLACES  places=24 pictures=7 his=0 placed_by_map=26
2026-12-01 18:35:56 UTC  CROP  P01 P01_c01.jpg scan_box=725,70,889,144 size=700x316
2026-12-01 18:35:56 UTC  CROP  P03 P03_c01.jpg scan_box=608,132,761,223 size=700x416
2026-12-01 18:35:57 UTC  CROP  P05 P05_c01.jpg scan_box=556,241,798,347 size=700x307
2026-12-01 18:35:57 UTC  CROP  P05 P05_c02.jpg scan_box=856,258,1009,348 size=700x412
2026-12-01 18:35:58 UTC  CROP  P06 P06_c01.jpg scan_box=1256,233,1468,322 size=700x294
2026-12-01 18:35:58 UTC  CROP  P06 P06_c02.jpg scan_box=1216,297,1591,367 size=700x131
2026-12-01 18:35:59 UTC  CROP  P07 P07_c01.jpg scan_box=1084,339,1242,411 size=700x319
2026-12-01 18:36:00 UTC  CROP  P08 P08_c01.jpg scan_box=481,451,846,549 size=700x188
2026-12-01 18:36:00 UTC  CROP  P09 P09_c01.jpg scan_box=576,536,905,743 size=700x440
2026-12-01 18:36:01 UTC  CROP  P10 P10_c01.jpg scan_box=706,775,1115,860 size=700x145
2026-12-01 18:36:02 UTC  CROP  P11 P11_c01.jpg scan_box=696,863,1081,1010 size=700x267 on=G02
2026-12-01 18:36:02 UTC  CROP  P11 P11_c02.jpg scan_box=1032,1054,1665,1237 size=700x202
2026-12-01 18:36:03 UTC  CROP  P12 P12_c01.jpg scan_box=279,1277,452,1371 size=700x380
2026-12-01 18:36:03 UTC  CROP  P13 P13_c01.jpg scan_box=963,1336,1238,1437 size=700x257
2026-12-01 18:36:04 UTC  CROP  P13 P13_c02.jpg scan_box=1205,1466,1663,1573 size=700x164
2026-12-01 18:36:04 UTC  CROP  P13 P13_c03.jpg scan_box=782,1708,1223,1799 size=700x144
2026-12-01 18:36:05 UTC  CROP  P17 P17_c01.jpg scan_box=707,1994,1102,2062 size=700x121 on=G05
2026-12-01 18:36:05 UTC  CROP  P18 P18_c01.jpg scan_box=696,1977,1224,2101 size=700x164
2026-12-01 18:36:06 UTC  CROP  P19 P19_c01.jpg scan_box=780,2106,1147,2173 size=700x128
2026-12-01 18:36:06 UTC  CROP  P22 P22_c01.jpg scan_box=551,2207,919,2275 size=700x129
2026-12-01 18:36:06 UTC  CROP  P23 P23_c01.jpg scan_box=1225,2157,1368,2230 size=700x357
2026-12-01 18:36:07 UTC  CROP  P27 P27_c01.jpg scan_box=39,2063,406,2173 size=700x210
2026-12-01 18:36:07 UTC  CROP  P29 P29_c01.jpg scan_box=135,31,690,758 size=534x700 on=page.jpg
2026-12-01 18:36:08 UTC  CROP  P30 P30_c01.jpg scan_box=1367,1915,1668,2207 size=700x679 on=G05
2026-12-01 18:36:09 UTC  CROP  P31 P31_c01.jpg scan_box=17,2124,383,2354 size=700x440 on=M01
2026-12-01 18:36:42 UTC  CROP  P17 P17_c02.jpg scan_box=295,1968,607,2046 size=700x175 on=G05
2026-12-01 18:36:43 UTC  CROP  P22 P22_c02.jpg scan_box=319,2235,571,2292 size=700x158
2026-12-01 18:36:44 UTC  CROP  P13 P13_c04.jpg scan_box=1271,1322,1583,1449 size=700x285
2026-12-01 18:36:46 UTC  CROP  P27 P27_c02.jpg scan_box=116,1717,367,1989 size=646x700 on=M01
2026-12-01 18:37:58 UTC  READINGS  places=24 letters=48 seen_sha256=907f4a6d3e0b72bb0c951e667fb85b219ed69456f846cd708913089eac4a84a1
2026-12-01 18:38:42 UTC  CROP  P01 P01_c02.jpg scan_box=497,61,781,154 size=700x229
2026-12-01 18:38:43 UTC  CROP  P24 P24_c01.jpg scan_box=439,2256,586,2321 size=700x310
2026-12-01 18:42:03 UTC  APPLY  places=24 changed=10 page_sha256=ae08e680fd42ef11a77a5146f59e7da5bb09950a7a4544f5b2eb5bfadf6e2277 answers_sha256=dc7c05b104118a0de2ac4e73eaab2f11ea159ebf6576f825a525ef008ecf8dc2 unknown_commands=0
2026-12-01 18:42:04 UTC  DONE  all conditions hold
```
