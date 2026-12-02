# How the run worked: Q76_02_76_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_02_76_012

Page: cote 76, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:37 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=26
2026-12-02 11:46:45 UTC  CROP  P01 P01_c01.jpg scan_box=803,46,972,126 size=700x331
2026-12-02 11:46:45 UTC  CROP  P03 P03_c01.jpg scan_box=437,121,608,280 size=700x651
2026-12-02 11:46:45 UTC  CROP  P06 P06_c01.jpg scan_box=762,448,1116,611 size=700x322
2026-12-02 11:46:45 UTC  CROP  P07 P07_c01.jpg scan_box=437,550,681,754 size=700x585
2026-12-02 11:46:45 UTC  CROP  P08 P08_c01.jpg scan_box=827,597,1221,843 size=700x437
2026-12-02 11:46:46 UTC  CROP  P09 P09_c01.jpg scan_box=1230,599,1642,699 size=700x170
2026-12-02 11:46:46 UTC  CROP  P10 P10_c01.jpg scan_box=1339,689,1663,849 size=700x346
2026-12-02 11:46:46 UTC  CROP  P12 P12_c01.jpg scan_box=698,971,1123,1225 size=700x418
2026-12-02 11:46:46 UTC  CROP  P12 P12_c02.jpg scan_box=595,1170,1170,1461 size=700x354 on=G04
2026-12-02 11:46:46 UTC  CROP  P13 P13_c01.jpg scan_box=1193,939,1472,1226 size=680x700
2026-12-02 11:46:47 UTC  CROP  P14 P14_c01.jpg scan_box=99,1229,416,1451 size=700x490
2026-12-02 11:46:47 UTC  CROP  P15 P15_c01.jpg scan_box=1255,1295,1631,1442 size=700x274
2026-12-02 11:46:47 UTC  CROP  P15 P15_c02.jpg scan_box=958,1370,1164,1499 size=700x438
2026-12-02 11:46:47 UTC  CROP  P16 P16_c01.jpg scan_box=292,1462,665,1774 size=700x586
2026-12-02 11:46:48 UTC  CROP  P17 P17_c01.jpg scan_box=1140,1490,1509,1605 size=700x218
2026-12-02 11:46:48 UTC  CROP  P20 P20_c01.jpg scan_box=1261,1772,1358,1836 size=700x462
2026-12-02 11:46:48 UTC  CROP  P22 P22_c01.jpg scan_box=1326,1841,1454,1899 size=700x317
2026-12-02 11:46:48 UTC  CROP  P24 P24_c01.jpg scan_box=828,1532,905,1609 size=700x700 on=G04
2026-12-02 11:46:49 UTC  CROP  P25 P25_c01.jpg scan_box=738,1634,1198,1891 size=700x391 on=G05
2026-12-02 11:46:49 UTC  CROP  P25 P25_c02.jpg scan_box=313,1800,888,2054 size=700x309
2026-12-02 11:46:49 UTC  CROP  P25 P25_c03.jpg scan_box=725,1679,1192,2049 size=700x555
2026-12-02 11:46:49 UTC  CROP  P26 P26_c01.jpg scan_box=147,2061,411,2315 size=700x673
2026-12-02 11:46:50 UTC  CROP  P26 P26_c02.jpg scan_box=424,2062,761,2310 size=700x515
2026-12-02 11:46:50 UTC  CROP  P27 P27_c01.jpg scan_box=1167,1909,1357,2011 size=700x376 on=G06
2026-12-02 11:46:50 UTC  CROP  P28 P28_c01.jpg scan_box=964,2075,1193,2148 size=700x223
2026-12-02 11:46:50 UTC  CROP  P29 P29_c01.jpg scan_box=1019,2141,1148,2237 size=700x521
2026-12-02 11:46:51 UTC  CROP  P30 P30_c01.jpg scan_box=972,2242,1310,2334 size=700x191
2026-12-02 11:46:51 UTC  CROP  P30 P30_c02.jpg scan_box=1239,2121,1598,2269 size=700x289
2026-12-02 11:48:50 UTC  READINGS  places=22 letters=44 seen_sha256=5b51905668b8435e4bfc99ea1e1d3ac2b9e9d78da58a1e02ca244ee33009924d
2026-12-02 11:50:15 UTC  CROP  P08 P08_c02.jpg scan_box=1027,688,1206,832 size=700x563
2026-12-02 11:50:15 UTC  CROP  P12 P12_c03.jpg scan_box=944,1314,1173,1431 size=700x358 on=G04
2026-12-02 11:50:15 UTC  CROP  P15 P15_c03.jpg scan_box=1323,1370,1417,1451 size=700x603
2026-12-02 11:50:15 UTC  CROP  P28 P28_c02.jpg scan_box=1029,2140,1110,2198 size=700x501
2026-12-02 11:50:16 UTC  CROP  P25 P25_c04.jpg scan_box=523,1809,788,1880 size=700x188
2026-12-02 11:52:50 UTC  APPLY  places=22 changed=8 page_sha256=ab0c7b544e02ef8e3a42b3be15ff983823a112184df6703d8b2335067a979576 answers_sha256=3a93038db3c9b6085cbc5b718af49b11afedb80ca40b4cae9a5bab21fce399e1 unknown_commands=0
2026-12-02 11:52:51 UTC  DONE  all conditions hold
2026-12-02 12:02:33 UTC  DONE  all conditions hold
```
