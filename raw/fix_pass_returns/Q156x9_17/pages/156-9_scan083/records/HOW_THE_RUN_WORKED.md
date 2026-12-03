# How the run worked: Q156x9_17_156-9_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_17_156-9_083

Page: cote 156-9, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 14:25:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:18:12 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=34
2026-12-03 14:19:35 UTC  CROP  P02 P02_c01.jpg scan_box=539,217,929,330 size=700x203
2026-12-03 14:19:35 UTC  CROP  P03 P03_c01.jpg scan_box=591,447,881,554 size=700x258
2026-12-03 14:19:35 UTC  CROP  P04 P04_c01.jpg scan_box=288,649,365,727 size=691x700
2026-12-03 14:19:36 UTC  CROP  P05 P05_c01.jpg scan_box=370,651,441,715 size=700x631
2026-12-03 14:19:36 UTC  CROP  P06 P06_c01.jpg scan_box=506,770,918,905 size=700x229
2026-12-03 14:19:36 UTC  CROP  P06 P06_c02.jpg scan_box=832,805,926,880 size=700x559
2026-12-03 14:19:36 UTC  CROP  P07 P07_c01.jpg scan_box=293,978,1149,1093 size=700x94
2026-12-03 14:19:36 UTC  CROP  P08 P08_c01.jpg scan_box=1212,1040,1293,1117 size=700x665
2026-12-03 14:19:36 UTC  CROP  P09 P09_c01.jpg scan_box=743,1152,986,1252 size=700x288
2026-12-03 14:19:37 UTC  CROP  P10 P10_c01.jpg scan_box=1055,1152,1515,1245 size=700x142
2026-12-03 14:19:37 UTC  CROP  P14 P14_c01.jpg scan_box=602,1334,927,1448 size=700x246
2026-12-03 14:19:37 UTC  CROP  P15 P15_c01.jpg scan_box=287,1465,470,1555 size=700x344
2026-12-03 14:19:37 UTC  CROP  P17 P17_c01.jpg scan_box=911,1382,1159,1495 size=700x319
2026-12-03 14:19:37 UTC  CROP  P18 P18_c01.jpg scan_box=1142,1401,1444,1484 size=700x192
2026-12-03 14:19:37 UTC  CROP  P19 P19_c01.jpg scan_box=258,1489,1345,1654 size=700x106
2026-12-03 14:19:37 UTC  CROP  P21 P21_c01.jpg scan_box=259,1683,425,1752 size=700x291
2026-12-03 14:19:38 UTC  CROP  P23 P23_c01.jpg scan_box=284,1819,796,2010 size=700x261
2026-12-03 14:19:38 UTC  CROP  P25 P25_c01.jpg scan_box=912,2048,1077,2125 size=700x327
2026-12-03 14:19:38 UTC  CROP  P27 P27_c01.jpg scan_box=1200,2033,1577,2119 size=700x160
2026-12-03 14:19:38 UTC  CROP  P29 P29_c01.jpg scan_box=1118,2113,1331,2209 size=700x315
2026-12-03 14:19:38 UTC  CROP  P33 P33_c01.jpg scan_box=644,2313,999,2354 size=700x81
2026-12-03 14:19:38 UTC  CROP  P34 P34_c01.jpg scan_box=1277,2290,1474,2354 size=700x227
2026-12-03 14:20:59 UTC  CROP  P10 P10_c02.jpg scan_box=1422,1153,1515,1227 size=700x557
2026-12-03 14:20:59 UTC  CROP  P25 P25_c02.jpg scan_box=902,2051,1064,2128 size=700x333
2026-12-03 14:21:46 UTC  READINGS  places=20 letters=34 seen_sha256=fd147876b2142f5315152c43642b2182a8148acdf5751c29630581f8e4580d3d
2026-12-03 14:23:46 UTC  CROP  X01 X01_c01.jpg scan_box=651,1334,799,1397 size=700x298 on=G03
2026-12-03 14:24:00 UTC  CROP  X02 X02_c01.jpg scan_box=865,1701,1034,1809 size=700x447 on=G04
2026-12-03 14:25:19 UTC  APPLY  places=20 changed=17 page_sha256=0a584f1d043b654bdd9d5d14bc8953b50345e9a1fe443f3d2c248e95e424fd03 answers_sha256=7bb81fdf8eeef6fd4ef73d77505892077047c838d93e53858c05aa76603d2a37 unknown_commands=0
2026-12-03 14:25:19 UTC  DONE  all conditions hold
```
