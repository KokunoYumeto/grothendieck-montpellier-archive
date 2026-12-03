# How the run worked: Q156x7_08_156-7_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_08_156-7_047

Page: cote 156-7, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 12:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 10 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:02:01 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=26
2026-12-03 12:03:26 UTC  CROP  P01 P01_c01.jpg scan_box=1304,72,1415,144 size=700x454
2026-12-03 12:03:26 UTC  CROP  P02 P02_c01.jpg scan_box=674,135,987,220 size=700x190
2026-12-03 12:03:27 UTC  CROP  P03 P03_c01.jpg scan_box=1400,164,1531,235 size=700x379
2026-12-03 12:03:27 UTC  CROP  P04 P04_c01.jpg scan_box=418,326,600,465 size=700x535
2026-12-03 12:03:27 UTC  CROP  P05 P05_c01.jpg scan_box=310,894,620,990 size=700x217
2026-12-03 12:03:27 UTC  CROP  P05 P05_c02.jpg scan_box=614,883,872,976 size=700x252
2026-12-03 12:03:27 UTC  CROP  P05 P05_c03.jpg scan_box=594,582,902,737 size=700x352
2026-12-03 12:03:27 UTC  CROP  P07 P07_c01.jpg scan_box=723,1122,917,1194 size=700x260
2026-12-03 12:03:27 UTC  CROP  P08 P08_c01.jpg scan_box=1067,1122,1308,1197 size=700x218
2026-12-03 12:03:28 UTC  CROP  P09 P09_c01.jpg scan_box=417,1379,664,1459 size=700x227
2026-12-03 12:03:28 UTC  CROP  P11 P11_c01.jpg scan_box=1109,1455,1374,1524 size=700x182
2026-12-03 12:03:28 UTC  CROP  P12 P12_c01.jpg scan_box=404,1631,678,1710 size=700x202
2026-12-03 12:03:28 UTC  CROP  P13 P13_c01.jpg scan_box=1228,1642,1324,1706 size=700x467
2026-12-03 12:03:28 UTC  CROP  P15 P15_c01.jpg scan_box=1195,1760,1314,1819 size=700x347
2026-12-03 12:03:28 UTC  CROP  P16 P16_c01.jpg scan_box=868,1837,947,1889 size=700x461
2026-12-03 12:03:28 UTC  CROP  P17 P17_c01.jpg scan_box=996,1830,1160,1890 size=700x256
2026-12-03 12:03:29 UTC  CROP  P18 P18_c01.jpg scan_box=1267,1812,1599,1921 size=700x230
2026-12-03 12:03:29 UTC  CROP  P19 P19_c01.jpg scan_box=486,1953,605,2013 size=700x353
2026-12-03 12:03:29 UTC  CROP  P20 P20_c01.jpg scan_box=1365,1932,1450,2002 size=700x576
2026-12-03 12:03:29 UTC  CROP  P22 P22_c01.jpg scan_box=636,2015,908,2069 size=700x139
2026-12-03 12:03:29 UTC  CROP  P24 P24_c01.jpg scan_box=948,2159,1110,2225 size=700x285
2026-12-03 12:03:29 UTC  CROP  P27 P27_c01.jpg scan_box=1059,590,1674,835 size=700x279 on=G02
2026-12-03 12:03:29 UTC  CROP  P28 P28_c01.jpg scan_box=959,898,1643,1054 size=700x160 on=G02
2026-12-03 12:05:20 UTC  READINGS  places=27 letters=50 seen_sha256=5e9766ce383f6024f51c9514aaea06a00f03d2520ed4dd86ab450999a654afd7
2026-12-03 12:06:37 UTC  CROP  P21 P21_c01.jpg scan_box=495,2015,540,2064 size=643x700
2026-12-03 12:06:37 UTC  CROP  P18 P18_c02.jpg scan_box=429,1207,726,1303 size=700x226 on=G03
2026-12-03 12:06:37 UTC  CROP  P04 P04_c02.jpg scan_box=908,321,1088,408 size=700x338
2026-12-03 12:06:37 UTC  CROP  P28 P28_c02.jpg scan_box=952,990,1564,1049 size=700x67 on=G02
2026-12-03 12:08:06 UTC  APPLY  places=27 changed=12 page_sha256=5e90c79d3386918ce64405901fd3b156c2e75e8b71fc91bad487b575c10f33c8 answers_sha256=847bffd4ea777ffc8cc14b9efd883a2affde42132d5e5512336ae25ad512ac9e unknown_commands=0
2026-12-03 12:08:06 UTC  DONE  all conditions hold
```
