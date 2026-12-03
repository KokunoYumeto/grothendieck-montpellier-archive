# How the run worked: Q29_08_29_214

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_08_29_214

Page: cote 29, scan 214. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:25:30 UTC  PLACES  places=17 pictures=6 his=8 placed_by_map=11
2026-12-03 14:27:44 UTC  CROP  P01 P01_c01.jpg scan_box=188,42,460,272 size=700x592
2026-12-03 14:27:44 UTC  CROP  P02 P02_c01.jpg scan_box=1128,64,1376,156 size=700x260
2026-12-03 14:27:44 UTC  CROP  P03 P03_c01.jpg scan_box=109,317,457,427 size=700x221
2026-12-03 14:27:44 UTC  CROP  P03 P03_c02.jpg scan_box=816,482,1397,566 size=700x101
2026-12-03 14:27:45 UTC  CROP  P03 P03_c03.jpg scan_box=408,836,862,913 size=700x119
2026-12-03 14:27:45 UTC  CROP  P04 P04_c01.jpg scan_box=651,979,967,1105 size=700x279
2026-12-03 14:27:45 UTC  CROP  P05 P05_c01.jpg scan_box=1040,1136,1424,1212 size=700x139
2026-12-03 14:27:45 UTC  CROP  P06 P06_c01.jpg scan_box=283,1169,475,1253 size=700x306
2026-12-03 14:27:45 UTC  CROP  P07 P07_c01.jpg scan_box=539,1162,859,1250 size=700x192
2026-12-03 14:27:45 UTC  CROP  P07 P07_c02.jpg scan_box=1309,1216,1636,1340 size=700x265
2026-12-03 14:27:46 UTC  CROP  P07 P07_c03.jpg scan_box=544,1307,1122,1410 size=700x125
2026-12-03 14:27:46 UTC  CROP  P08 P08_c01.jpg scan_box=659,1406,998,1497 size=700x188
2026-12-03 14:27:46 UTC  CROP  P08 P08_c02.jpg scan_box=1089,1404,1487,1496 size=700x162
2026-12-03 14:27:46 UTC  CROP  P09 P09_c01.jpg scan_box=609,1590,1283,1703 size=700x117
2026-12-03 14:27:46 UTC  CROP  P10 P10_c01.jpg scan_box=320,1733,549,1860 size=700x388
2026-12-03 14:27:46 UTC  CROP  P10 P10_c02.jpg scan_box=698,1728,972,1840 size=700x286
2026-12-03 14:27:47 UTC  CROP  P11 P11_c01.jpg scan_box=405,2006,567,2068 size=700x268 on=G05
2026-12-03 14:27:47 UTC  CROP  P13 P13_c01.jpg scan_box=708,1958,781,2042 size=608x700
2026-12-03 14:27:47 UTC  CROP  P14 P14_c01.jpg scan_box=805,1954,892,2039 size=700x684
2026-12-03 14:27:47 UTC  CROP  P15 P15_c01.jpg scan_box=1306,1984,1571,2049 size=700x172
2026-12-03 14:30:20 UTC  READINGS  places=17 letters=34 seen_sha256=6a70c9bdd56ca223f7f610c05b155ccd5a840dfa73bf6ae91f978554e30711c2
2026-12-03 14:31:48 UTC  CROP  P03 P03_c04.jpg scan_box=97,697,301,798 size=700x347
2026-12-03 14:31:48 UTC  CROP  P07 P07_c04.jpg scan_box=707,1233,817,1308 size=700x477
2026-12-03 14:31:48 UTC  CROP  P08 P08_c03.jpg scan_box=1178,1424,1268,1482 size=700x451
2026-12-03 14:31:48 UTC  CROP  P15 P15_c02.jpg scan_box=1431,1985,1491,2042 size=700x665
2026-12-03 14:31:48 UTC  CROP  P17 P17_c01.jpg scan_box=813,1468,999,1552 size=700x316 on=G04
2026-12-03 14:33:54 UTC  APPLY  places=17 changed=5 page_sha256=082be4c93e68230bfb7bb25230febac714390ee368aecb61c0975d267e2b07b5 answers_sha256=930b8e4c51bf5acc553a287a86728acf694070d9bebc5f16efa5a6eb1c9850f2 unknown_commands=0
2026-12-03 14:33:54 UTC  DONE  all conditions hold
2026-12-03 14:49:42 UTC  DONE  all conditions hold
```
