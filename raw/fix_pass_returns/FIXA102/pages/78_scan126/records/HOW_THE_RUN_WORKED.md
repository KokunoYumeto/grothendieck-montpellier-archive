# How the run worked: FIXA102_78_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA102_78_126

Page: cote 78, scan 126. Written by tools/done.py from out/progress.log, 2026-12-01 11:28:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 10:55:56 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=0
2026-12-01 10:56:52 UTC  CROP  P01 P01_c01.jpg scan_box=106,40,210,234 size=375x700
2026-12-01 10:56:53 UTC  CROP  P01 P01_c02.jpg scan_box=398,50,571,143 size=700x376
2026-12-01 10:56:53 UTC  CROP  P01 P01_c03.jpg scan_box=417,138,567,239 size=700x471
2026-12-01 10:56:53 UTC  CROP  P02 P02_c01.jpg scan_box=887,260,994,341 size=700x530
2026-12-01 10:56:53 UTC  CROP  P03 P03_c01.jpg scan_box=316,329,665,411 size=700x164
2026-12-01 10:56:53 UTC  CROP  P04 P04_c01.jpg scan_box=1040,332,1201,405 size=700x317
2026-12-01 10:56:53 UTC  CROP  P05 P05_c01.jpg scan_box=1126,415,1438,491 size=700x171
2026-12-01 10:56:53 UTC  CROP  P06 P06_c01.jpg scan_box=289,534,413,627 size=700x525
2026-12-01 10:56:53 UTC  CROP  P06 P06_c02.jpg scan_box=839,535,1109,629 size=700x244
2026-12-01 10:57:19 UTC  CROP  P07 P07_c01.jpg scan_box=227,611,580,739 size=700x254 on=page.jpg
2026-12-01 10:57:19 UTC  CROP  P07 P07_c02.jpg scan_box=419,623,760,759 size=700x279 on=page.jpg
2026-12-01 10:57:19 UTC  CROP  P07 P07_c03.jpg scan_box=751,623,1055,759 size=700x313 on=page.jpg
2026-12-01 10:57:19 UTC  CROP  P07 P07_c04.jpg scan_box=1027,619,1275,747 size=700x361 on=page.jpg
2026-12-01 10:57:20 UTC  CROP  P08 P08_c01.jpg scan_box=223,743,536,855 size=700x250 on=page.jpg
2026-12-01 10:57:20 UTC  CROP  P08 P08_c02.jpg scan_box=503,743,879,851 size=700x201 on=page.jpg
2026-12-01 10:57:20 UTC  CROP  P09 P09_c01.jpg scan_box=199,835,596,951 size=700x205 on=page.jpg
2026-12-01 10:57:20 UTC  CROP  P09 P09_c02.jpg scan_box=539,831,847,939 size=700x245 on=page.jpg
2026-12-01 10:57:20 UTC  CROP  P09 P09_c03.jpg scan_box=503,919,983,1051 size=700x192 on=page.jpg
2026-12-01 10:57:20 UTC  CROP  P09 P09_c04.jpg scan_box=979,911,1107,1027 size=700x634 on=page.jpg
2026-12-01 10:57:20 UTC  CROP  P09 P09_c05.jpg scan_box=1127,895,1575,1055 size=700x250 on=page.jpg
2026-12-01 10:57:41 UTC  CROP  P09 P09_c06.jpg scan_box=359,931,564,1035 size=700x355 on=page.jpg
2026-12-01 10:57:41 UTC  CROP  P09 P09_c07.jpg scan_box=847,899,991,1003 size=700x506 on=page.jpg
2026-12-01 10:57:41 UTC  CROP  P10 P10_c01.jpg scan_box=459,1155,840,1307 size=700x279 on=page.jpg
2026-12-01 10:57:41 UTC  CROP  P11 P11_c01.jpg scan_box=483,1348,591,1445 size=700x629
2026-12-01 10:57:41 UTC  CROP  P11 P11_c02.jpg scan_box=649,1391,754,1496 size=700x700
2026-12-01 10:57:41 UTC  CROP  P11 P11_c03.jpg scan_box=858,1340,998,1448 size=700x540
2026-12-01 10:57:42 UTC  CROP  P11 P11_c04.jpg scan_box=508,1489,668,1626 size=700x599
2026-12-01 10:57:42 UTC  CROP  P11 P11_c05.jpg scan_box=782,1501,1085,1601 size=700x231
2026-12-01 10:57:42 UTC  CROP  P11 P11_c06.jpg scan_box=1144,1509,1294,1607 size=700x457
2026-12-01 10:57:42 UTC  CROP  P11 P11_c07.jpg scan_box=556,1644,660,1727 size=700x559
2026-12-01 10:57:56 UTC  CROP  P12 P12_c01.jpg scan_box=506,1792,645,1878 size=700x433
2026-12-01 10:57:56 UTC  CROP  P12 P12_c02.jpg scan_box=825,1790,1060,1865 size=700x223
2026-12-01 10:57:56 UTC  CROP  P13 P13_c01.jpg scan_box=902,1912,1072,2000 size=700x362
2026-12-01 10:57:56 UTC  CROP  P14 P14_c01.jpg scan_box=751,2018,925,2140 size=700x491
2026-12-01 10:57:56 UTC  CROP  P14 P14_c02.jpg scan_box=937,2033,1093,2082 size=700x220
2026-12-01 10:57:56 UTC  CROP  P14 P14_c03.jpg scan_box=1148,1999,1216,2088 size=535x700
2026-12-01 10:57:56 UTC  CROP  P14 P14_c04.jpg scan_box=1317,1999,1479,2079 size=700x346
2026-12-01 10:57:56 UTC  CROP  P14 P14_c05.jpg scan_box=1525,2001,1621,2078 size=700x561
2026-12-01 10:57:56 UTC  CROP  P14 P14_c06.jpg scan_box=1148,2099,1253,2174 size=700x500
2026-12-01 10:59:17 UTC  READINGS  places=14 letters=25 seen_sha256=d24f358f49cd06997964a6cd85f06496dc3ef1a0a5459e606d36f9500142a503
2026-12-01 10:59:58 UTC  CROP  P01 P01_c04.jpg scan_box=254,40,487,140 size=700x300
2026-12-01 10:59:58 UTC  CROP  P07 P07_c05.jpg scan_box=771,635,1027,739 size=700x284 on=page.jpg
2026-12-01 10:59:58 UTC  CROP  P09 P09_c08.jpg scan_box=363,931,580,1035 size=700x335 on=page.jpg
2026-12-01 11:02:38 UTC  READINGS  places=14 letters=25 seen_sha256=dcca9e6a059b53a00b98161c36470c9d28281c6f51a1422ff6ead3abebcfeba6
2026-12-01 11:02:40 UTC  APPLY  places=14 changed=8 page_sha256=25a63e7856b4a9dbb6e685aa70fb69ab40eb6b4252131051550a7f4481224d22 answers_sha256=190e8f53ac1e7cdbcb71df065543d39b103c208ff68dfa7259024e2adcf248cf unknown_commands=0
2026-12-01 11:03:26 UTC  DONE  all conditions hold
2026-12-01 11:28:56 UTC  DONE  all conditions hold
```
