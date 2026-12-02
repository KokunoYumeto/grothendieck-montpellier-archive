# How the run worked: Q31_06_31_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_06_31_083

Page: cote 31, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:30 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=29
2026-12-02 12:28:11 UTC  CROP  P01 P01_c01.jpg scan_box=271,112,541,200 size=700x228
2026-12-02 12:28:11 UTC  CROP  P02 P02_c01.jpg scan_box=991,99,1445,233 size=700x207
2026-12-02 12:28:12 UTC  CROP  P03 P03_c01.jpg scan_box=616,219,739,311 size=700x524
2026-12-02 12:28:12 UTC  CROP  P06 P06_c01.jpg scan_box=875,291,1060,376 size=700x322
2026-12-02 12:28:12 UTC  CROP  P07 P07_c01.jpg scan_box=1040,290,1285,370 size=700x229
2026-12-02 12:28:12 UTC  CROP  P08 P08_c01.jpg scan_box=1278,310,1574,409 size=700x234
2026-12-02 12:28:13 UTC  CROP  P09 P09_c01.jpg scan_box=630,374,987,479 size=700x206
2026-12-02 12:28:13 UTC  CROP  P09 P09_c02.jpg scan_box=968,367,1304,474 size=700x223
2026-12-02 12:28:13 UTC  CROP  P10 P10_c01.jpg scan_box=659,520,954,653 size=700x316
2026-12-02 12:28:13 UTC  CROP  P10 P10_c02.jpg scan_box=1123,509,1389,604 size=700x250
2026-12-02 12:28:14 UTC  CROP  P11 P11_c01.jpg scan_box=660,660,900,789 size=700x376
2026-12-02 12:28:14 UTC  CROP  P15 P15_c01.jpg scan_box=1309,944,1538,1022 size=700x238
2026-12-02 12:28:14 UTC  CROP  P17 P17_c01.jpg scan_box=468,1124,704,1218 size=700x279
2026-12-02 12:28:14 UTC  CROP  P18 P18_c01.jpg scan_box=1011,1120,1402,1209 size=700x159
2026-12-02 12:28:15 UTC  CROP  P19 P19_c01.jpg scan_box=157,1247,347,1582 size=397x700
2026-12-02 12:28:15 UTC  CROP  P20 P20_c01.jpg scan_box=839,1393,1067,1489 size=700x295
2026-12-02 12:28:15 UTC  CROP  P20 P20_c02.jpg scan_box=1274,1463,1573,1539 size=700x178
2026-12-02 12:28:15 UTC  CROP  P21 P21_c01.jpg scan_box=765,1519,1060,1600 size=700x192
2026-12-02 12:28:15 UTC  CROP  P22 P22_c01.jpg scan_box=1452,1606,1573,1683 size=700x445
2026-12-02 12:28:16 UTC  CROP  P23 P23_c01.jpg scan_box=707,1695,772,1804 size=417x700
2026-12-02 12:28:16 UTC  CROP  P25 P25_c01.jpg scan_box=273,1918,418,2015 size=700x468
2026-12-02 12:28:16 UTC  CROP  P27 P27_c01.jpg scan_box=1310,1919,1431,2002 size=700x480
2026-12-02 12:28:16 UTC  CROP  P28 P28_c01.jpg scan_box=828,1964,960,2050 size=700x456
2026-12-02 12:28:17 UTC  CROP  P29 P29_c01.jpg scan_box=657,2045,881,2130 size=700x266
2026-12-02 12:28:17 UTC  CROP  P29 P29_c02.jpg scan_box=1152,2038,1342,2133 size=700x350
2026-12-02 12:30:46 UTC  READINGS  places=22 letters=44 seen_sha256=e6dcd94078091aacf0f0b61b9a817d9588711d4dd4fecb4efda7c3111610d46a
2026-12-02 12:32:24 UTC  CROP  P10 P10_c03.jpg scan_box=1466,485,1669,645 size=700x552 on=page.jpg
2026-12-02 12:34:31 UTC  APPLY  places=22 changed=12 page_sha256=4a268f2c7019f60ccfeebc8c916025633cd6b6f448b8c478acf0191c8cd3a36c answers_sha256=5874f252a19dcd5bb4eb2f9b51a8a08d706c50c0fcd20d1b5aac16658283cf64 unknown_commands=0
2026-12-02 12:34:31 UTC  DONE  all conditions hold
2026-12-02 13:03:30 UTC  DONE  all conditions hold
```
