# How the run worked: FIXS10_34_068

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS10_34_068

Page: cote 34, scan 68. Written by tools/done.py from out/progress.log, 2026-12-01 15:21:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| PLAIN | 4 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:46:51 UTC  PLACES  places=32 pictures=5 his=0 placed_by_map=0
2026-12-01 10:47:51 UTC  CROP  P01 P01_c01.jpg scan_box=261,30,537,133 size=700x261
2026-12-01 10:47:51 UTC  CROP  P02 P02_c01.jpg scan_box=525,54,723,138 size=700x297
2026-12-01 10:47:52 UTC  CROP  P03 P03_c01.jpg scan_box=783,82,1034,158 size=700x212
2026-12-01 10:47:52 UTC  CROP  P04 P04_c01.jpg scan_box=1146,84,1574,157 size=700x119
2026-12-01 10:47:52 UTC  CROP  P05 P05_c01.jpg scan_box=513,205,692,267 size=700x242
2026-12-01 10:47:52 UTC  CROP  P06 P06_c01.jpg scan_box=669,192,730,246 size=700x620
2026-12-01 10:47:53 UTC  CROP  P07 P07_c01.jpg scan_box=936,157,1456,219 size=700x83
2026-12-01 10:47:53 UTC  CROP  P07 P07_c02.jpg scan_box=1213,157,1419,213 size=700x190
2026-12-01 10:47:53 UTC  CROP  P08 P08_c01.jpg scan_box=465,287,553,337 size=700x398
2026-12-01 10:47:53 UTC  CROP  P09 P09_c01.jpg scan_box=877,347,1103,436 size=700x276
2026-12-01 10:47:54 UTC  CROP  P09 P09_c02.jpg scan_box=1099,355,1323,435 size=700x250
2026-12-01 10:47:54 UTC  CROP  P09 P09_c03.jpg scan_box=1163,360,1291,416 size=700x306
2026-12-01 10:47:54 UTC  CROP  P10 P10_c01.jpg scan_box=734,422,1052,509 size=700x192
2026-12-01 10:47:54 UTC  CROP  P10 P10_c02.jpg scan_box=1018,405,1391,481 size=700x143
2026-12-01 10:47:55 UTC  CROP  P11 P11_c01.jpg scan_box=488,515,721,602 size=700x261
2026-12-01 10:47:55 UTC  CROP  P12 P12_c01.jpg scan_box=1486,627,1606,699 size=700x420
2026-12-01 10:47:55 UTC  CROP  P13 P13_c01.jpg scan_box=592,795,880,877 size=700x199
2026-12-01 10:47:56 UTC  CROP  P14 P14_c01.jpg scan_box=885,795,1153,888 size=700x243
2026-12-01 10:47:56 UTC  CROP  P15 P15_c01.jpg scan_box=283,1080,699,1164 size=700x141
2026-12-01 10:47:56 UTC  CROP  P16 P16_c01.jpg scan_box=1038,1157,1241,1232 size=700x259
2026-12-01 10:47:57 UTC  CROP  P17 P17_c01.jpg scan_box=650,1202,1249,1300 size=700x115
2026-12-01 10:47:57 UTC  CROP  P18 P18_c01.jpg scan_box=372,1285,551,1382 size=700x379
2026-12-01 10:47:57 UTC  CROP  P19 P19_c01.jpg scan_box=498,1524,780,1623 size=700x246
2026-12-01 10:47:57 UTC  CROP  P20 P20_c01.jpg scan_box=1295,1505,1403,1593 size=700x570
2026-12-01 10:47:58 UTC  CROP  P21 P21_c01.jpg scan_box=293,1710,561,1791 size=700x212
2026-12-01 10:47:58 UTC  CROP  P21 P21_c02.jpg scan_box=407,1725,463,1788 size=622x700
2026-12-01 10:47:58 UTC  CROP  P22 P22_c01.jpg scan_box=853,1704,1047,1794 size=700x325
2026-12-01 10:47:58 UTC  CROP  P23 P23_c01.jpg scan_box=395,1817,605,1896 size=700x263
2026-12-01 10:47:59 UTC  CROP  P24 P24_c01.jpg scan_box=639,1732,839,1822 size=700x315
2026-12-01 10:47:59 UTC  CROP  P25 P25_c01.jpg scan_box=920,1758,1328,1851 size=700x160
2026-12-01 10:47:59 UTC  CROP  P26 P26_c01.jpg scan_box=669,1890,750,1950 size=700x519
2026-12-01 10:48:00 UTC  CROP  P27 P27_c01.jpg scan_box=296,1979,635,2054 size=700x155
2026-12-01 10:48:00 UTC  CROP  P28 P28_c01.jpg scan_box=743,1927,915,2023 size=700x391
2026-12-01 10:48:00 UTC  CROP  P29 P29_c01.jpg scan_box=1101,1904,1369,2002 size=700x256
2026-12-01 10:48:00 UTC  CROP  P29 P29_c02.jpg scan_box=1368,1880,1632,1991 size=700x294
2026-12-01 10:48:01 UTC  CROP  P30 P30_c01.jpg scan_box=1147,1952,1526,2019 size=700x124
2026-12-01 10:48:01 UTC  CROP  P31 P31_c01.jpg scan_box=1248,2031,1355,2083 size=700x340
2026-12-01 10:48:01 UTC  CROP  P32 P32_c01.jpg scan_box=1468,2019,1539,2071 size=700x513
2026-12-01 10:49:26 UTC  READINGS  places=32 letters=53 seen_sha256=091d7ed51bd55f0e58ae79ae3e836e481556fe1e1de3c87185b6997564fbc900
2026-12-01 10:50:34 UTC  CROP  P01 P01_c02.jpg scan_box=435,74,516,135 size=700x527
2026-12-01 10:50:36 UTC  CROP  P08 P08_c02.jpg scan_box=468,280,560,339 size=700x449
2026-12-01 10:50:37 UTC  CROP  P10 P10_c03.jpg scan_box=720,456,897,518 size=700x245
2026-12-01 10:50:38 UTC  CROP  P14 P14_c02.jpg scan_box=604,951,1231,1005 size=700x60
2026-12-01 10:50:39 UTC  CROP  P24 P24_c02.jpg scan_box=733,1748,815,1813 size=700x555
2026-12-01 10:50:40 UTC  CROP  P29 P29_c03.jpg scan_box=1311,1895,1525,1962 size=700x219
2026-12-01 10:52:03 UTC  APPLY  places=32 changed=12 page_sha256=a6b521337bfa77bf58e98c6578faff421660f8ecd185bea365d51319ba52dbad answers_sha256=858f057dbb52fcd569375bb45abd4dd29dbf89ebc14c814ca7e7663c9443523d unknown_commands=0
2026-12-01 10:52:49 UTC  APPLY  places=32 changed=12 page_sha256=482de33331482178d24e38b9247aaa1ad275680911ba40e1e92b40e382566547 answers_sha256=8a9a295fcfaef8dc323b617536da1d90e9aa853184c3a8205075490527c1425e unknown_commands=0
2026-12-01 10:52:54 UTC  DONE  all conditions hold
2026-12-01 15:21:29 UTC  DONE  all conditions hold
```
