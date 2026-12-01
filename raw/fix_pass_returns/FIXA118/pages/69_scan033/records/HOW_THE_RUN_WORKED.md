# How the run worked: FIXA118_69_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA118_69_033

Page: cote 69, scan 33. Written by tools/done.py from out/progress.log, 2026-12-01 11:50:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:55:54 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=0
2026-12-01 10:57:18 UTC  CROP  P01 P01_c01.jpg scan_box=1028,14,1208,169 size=700x603 on=page.jpg
2026-12-01 10:57:18 UTC  CROP  P02 P02_c01.jpg scan_box=202,106,683,198 size=700x134 on=page.jpg
2026-12-01 10:57:18 UTC  CROP  P03 P03_c01.jpg scan_box=427,187,567,324 size=700x685 on=G01
2026-12-01 10:57:18 UTC  CROP  P04 P04_c01.jpg scan_box=593,316,790,387 size=700x252 on=G01
2026-12-01 10:57:18 UTC  CROP  P05 P05_c01.jpg scan_box=1104,362,1253,456 size=700x442 on=G01
2026-12-01 10:57:18 UTC  CROP  P06 P06_c01.jpg scan_box=1241,390,1357,470 size=700x483 on=G01
2026-12-01 10:57:18 UTC  CROP  P08 P08_c01.jpg scan_box=298,562,382,646 size=700x700 on=G02
2026-12-01 10:57:18 UTC  CROP  P09 P09_c01.jpg scan_box=1044,562,1151,631 size=700x451 on=G02
2026-12-01 10:57:19 UTC  CROP  P10 P10_c01.jpg scan_box=718,651,792,723 size=700x681
2026-12-01 10:57:19 UTC  CROP  P11 P11_c01.jpg scan_box=1288,723,1470,789 size=700x254
2026-12-01 10:57:19 UTC  CROP  P13 P13_c01.jpg scan_box=334,1136,459,1206 size=700x392
2026-12-01 10:57:19 UTC  CROP  P15 P15_c01.jpg scan_box=1210,1245,1351,1366 size=700x601
2026-12-01 10:57:19 UTC  CROP  P16 P16_c01.jpg scan_box=1297,1448,1384,1528 size=700x644
2026-12-01 10:57:19 UTC  CROP  P17 P17_c01.jpg scan_box=845,1519,1047,1576 size=700x198
2026-12-01 10:57:19 UTC  CROP  P20 P20_c01.jpg scan_box=756,1617,887,1685 size=700x363
2026-12-01 10:57:19 UTC  CROP  P21 P21_c01.jpg scan_box=1327,1648,1455,1717 size=700x377
2026-12-01 10:57:19 UTC  CROP  P22 P22_c01.jpg scan_box=709,1812,968,1907 size=700x257
2026-12-01 10:57:19 UTC  CROP  P24 P24_c01.jpg scan_box=798,2067,916,2153 size=700x510 on=G06
2026-12-01 10:57:19 UTC  CROP  P24 P24_c02.jpg scan_box=494,2134,706,2211 size=700x254 on=G06
2026-12-01 10:57:20 UTC  CROP  P25 P25_c01.jpg scan_box=18,1374,321,1817 size=479x700 on=G04
2026-12-01 11:00:00 UTC  CROP  P14 P14_c01.jpg scan_box=554,1212,732,1286 size=700x291
2026-12-01 11:00:00 UTC  CROP  P13 P13_c02.jpg scan_box=1032,249,1238,422 size=700x588 on=page.jpg
2026-12-01 11:00:00 UTC  CROP  P24 P24_c03.jpg scan_box=332,2093,530,2203 size=700x389 on=G06
2026-12-01 11:00:29 UTC  CROP  P13 P13_c03.jpg scan_box=326,1101,426,1208 size=654x700 on=page.jpg
2026-12-01 11:00:29 UTC  CROP  P02 P02_c02.jpg scan_box=264,135,687,187 size=700x86 on=page.jpg
2026-12-01 11:00:29 UTC  CROP  P25 P25_c02.jpg scan_box=25,734,790,1392 size=700x602
2026-12-01 11:00:29 UTC  CROP  P25 P25_c03.jpg scan_box=15,1571,295,1814 size=700x608 on=G04
2026-12-01 11:00:58 UTC  READINGS  places=25 letters=38 seen_sha256=869c16735870d66c6eff88903c916c1f774bc4992d9a5cd38298a413fdab6954
2026-12-01 11:01:17 UTC  CROP  P23 P23_c01.jpg scan_box=902,2003,1092,2060 size=700x210 on=G06
2026-12-01 11:01:17 UTC  CROP  P22 P22_c02.jpg scan_box=752,1814,977,1896 size=700x255 on=G04
2026-12-01 11:01:17 UTC  CROP  P25 P25_c04.jpg scan_box=23,1375,289,1581 size=700x542 on=G04
2026-12-01 11:01:17 UTC  CROP  P14 P14_c02.jpg scan_box=559,1217,741,1277 size=700x231 on=G04
2026-12-01 11:02:10 UTC  APPLY  places=25 changed=4 page_sha256=77cbb1d42c6e5a0f9b95d0def365e00418c034dab99e22a773a8629f37d94f11 answers_sha256=e63c2dbe85749150fc2b0b47bf50ea0a9c8d3a65c8458d6a47437bb026242afc unknown_commands=0
2026-12-01 11:02:23 UTC  DONE  all conditions hold
2026-12-01 11:47:55 UTC  CROP  P11 P11_c02.jpg scan_box=1296,727,1510,815 size=700x288 on=page.jpg
2026-12-01 11:49:07 UTC  DONE  all conditions hold
2026-12-01 11:50:22 UTC  DONE  all conditions hold
```
