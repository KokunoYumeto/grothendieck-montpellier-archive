# How the run worked: FIXA15_43_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA15_43_186

Page: cote 43, scan 186. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 13 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:59:33 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=22
2026-12-01 11:00:01 UTC  CROP  P01 P01_c01.jpg scan_box=212,32,398,163 size=700x493
2026-12-01 11:00:01 UTC  CROP  P03 P03_c01.jpg scan_box=1192,153,1653,336 size=700x278
2026-12-01 11:00:01 UTC  CROP  P05 P05_c01.jpg scan_box=1127,481,1524,563 size=700x145
2026-12-01 11:00:01 UTC  CROP  P07 P07_c01.jpg scan_box=807,559,895,623 size=700x509
2026-12-01 11:00:02 UTC  CROP  P08 P08_c01.jpg scan_box=916,557,1140,642 size=700x266
2026-12-01 11:00:02 UTC  CROP  P09 P09_c01.jpg scan_box=630,657,903,709 size=700x133
2026-12-01 11:00:11 UTC  CROP  P10 P10_c01.jpg scan_box=76,625,239,798 size=660x700
2026-12-01 11:00:11 UTC  CROP  P11 P11_c01.jpg scan_box=1118,813,1235,871 size=700x347
2026-12-01 11:00:11 UTC  CROP  P12 P12_c01.jpg scan_box=313,859,954,1040 size=700x198
2026-12-01 11:00:11 UTC  CROP  P14 P14_c01.jpg scan_box=1270,1113,1540,1217 size=700x270
2026-12-01 11:00:11 UTC  CROP  P15 P15_c01.jpg scan_box=1028,1338,1468,1426 size=700x140
2026-12-01 11:00:12 UTC  CROP  P18 P18_c01.jpg scan_box=1184,1874,1652,1961 size=700x130
2026-12-01 11:00:27 UTC  CROP  P23 P23_c01.jpg scan_box=920,134,1112,359 size=597x700 on=G01
2026-12-01 11:00:27 UTC  CROP  P24 P24_c01.jpg scan_box=287,632,488,694 size=700x216 on=G03
2026-12-01 11:00:27 UTC  CROP  P25 P25_c01.jpg scan_box=524,1080,1023,1367 size=700x403 on=G04
2026-12-01 11:00:27 UTC  CROP  P04 P04_c01.jpg scan_box=314,353,1504,422 size=700x41
2026-12-01 11:00:28 UTC  CROP  P04 P04_c02.jpg scan_box=326,431,556,501 size=700x213
2026-12-01 11:00:28 UTC  CROP  P02 P02_c01.jpg scan_box=558,66,949,161 size=700x170
2026-12-01 11:00:44 UTC  CROP  P18 P18_c02.jpg scan_box=387,1877,979,1966 size=700x105
2026-12-01 11:00:44 UTC  CROP  P19 P19_c01.jpg scan_box=1159,1972,1483,2063 size=700x197
2026-12-01 11:00:44 UTC  CROP  P20 P20_c01.jpg scan_box=1036,2051,1122,2111 size=700x488
2026-12-01 11:00:45 UTC  CROP  P21 P21_c01.jpg scan_box=500,2097,820,2148 size=700x112
2026-12-01 11:00:45 UTC  CROP  P22 P22_c01.jpg scan_box=846,2087,1137,2148 size=700x147
2026-12-01 11:00:45 UTC  CROP  P13 P13_c01.jpg scan_box=1071,965,1177,1023 size=700x383
2026-12-01 11:01:18 UTC  READINGS  places=25 letters=47 seen_sha256=9e36c57ef7025f96f2c810183c8426ec4b3e1255126e3429894723af79e62d4f
2026-12-01 11:01:42 UTC  CROP  P02 P02_c02.jpg scan_box=1034,74,1668,153 size=700x87
2026-12-01 11:01:42 UTC  CROP  P03 P03_c02.jpg scan_box=1203,147,1287,203 size=700x467
2026-12-01 11:01:43 UTC  CROP  P04 P04_c03.jpg scan_box=314,346,976,420 size=700x78
2026-12-01 11:01:43 UTC  CROP  P15 P15_c02.jpg scan_box=1093,1343,1514,1391 size=700x80
2026-12-01 11:01:43 UTC  CROP  P16 P16_c01.jpg scan_box=1432,1533,1533,1588 size=700x381
2026-12-01 11:01:43 UTC  CROP  P17 P17_c01.jpg scan_box=1507,1538,1587,1594 size=700x490
2026-12-01 11:01:59 UTC  CROP  P24 P24_c02.jpg scan_box=285,634,493,699 size=700x219 on=G03
2026-12-01 11:02:00 UTC  CROP  P10 P10_c02.jpg scan_box=96,691,233,791 size=700x511
2026-12-01 11:02:00 UTC  CROP  P21 P21_c02.jpg scan_box=492,2095,825,2145 size=700x105
2026-12-01 11:02:00 UTC  CROP  P01 P01_c02.jpg scan_box=212,32,396,92 size=700x228
2026-12-01 11:03:01 UTC  APPLY  places=25 changed=16 page_sha256=01cf0798ee5c8f308e26b17d9ed48796463529a93c61676698ef87d3d9bc82e8 answers_sha256=ef734c5180ff44833c064a7266219fc9f4c9c6b23c5552af1e9d828f128e8408 unknown_commands=0
2026-12-01 11:03:13 UTC  APPLY  places=25 changed=16 page_sha256=01cf0798ee5c8f308e26b17d9ed48796463529a93c61676698ef87d3d9bc82e8 answers_sha256=18052c79c96464fb3e5540e8c62c7c81a05a220e94e67a4ac2880e856239aca5 unknown_commands=0
2026-12-01 11:03:28 UTC  APPLY  places=25 changed=16 page_sha256=7c2633cb666dc2534cf2f6c55545b1aa1a85c1b0f3fb74d2695e2ca6643a3f2a answers_sha256=8d9dca546b08efa2be315770523f84dc5f248661d8bc4ddc44d3bbea4fbb081b unknown_commands=0
2026-12-01 11:03:28 UTC  DONE  all conditions hold
2026-12-01 11:20:11 UTC  DONE  all conditions hold
```
