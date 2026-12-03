# How the run worked: Q8_86_8_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_86_8_018

Page: cote 8, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 08:34:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 6 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:28:13 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=22
2026-12-03 08:29:21 UTC  CROP  P01 P01_c01.jpg scan_box=571,77,685,165 size=700x540
2026-12-03 08:29:21 UTC  CROP  P04 P04_c01.jpg scan_box=354,197,411,265 size=587x700
2026-12-03 08:29:21 UTC  CROP  P05 P05_c01.jpg scan_box=757,183,1226,264 size=700x121
2026-12-03 08:29:22 UTC  CROP  P08 P08_c01.jpg scan_box=670,419,825,519 size=700x452
2026-12-03 08:29:22 UTC  CROP  P08 P08_c02.jpg scan_box=864,419,1439,522 size=700x125
2026-12-03 08:29:22 UTC  CROP  P08 P08_c03.jpg scan_box=990,271,1273,377 size=700x262
2026-12-03 08:29:22 UTC  CROP  P09 P09_c01.jpg scan_box=457,548,678,615 size=700x212
2026-12-03 08:29:22 UTC  CROP  P10 P10_c01.jpg scan_box=656,550,776,620 size=700x408
2026-12-03 08:29:22 UTC  CROP  P11 P11_c01.jpg scan_box=820,527,1138,608 size=700x178
2026-12-03 08:29:23 UTC  CROP  P15 P15_c01.jpg scan_box=943,814,1620,937 size=700x127
2026-12-03 08:29:23 UTC  CROP  P20 P20_c01.jpg scan_box=306,1491,849,1759 size=700x345
2026-12-03 08:29:23 UTC  CROP  P20 P20_c02.jpg scan_box=376,1783,766,1912 size=700x232
2026-12-03 08:29:23 UTC  CROP  P21 P21_c01.jpg scan_box=914,1543,1508,1880 size=700x397
2026-12-03 08:29:23 UTC  CROP  P21 P21_c02.jpg scan_box=1118,1791,1319,1867 size=700x265
2026-12-03 08:29:23 UTC  CROP  P22 P22_c01.jpg scan_box=848,1967,1043,2091 size=700x445
2026-12-03 08:29:24 UTC  CROP  P22 P22_c02.jpg scan_box=1042,1876,1202,1943 size=700x293
2026-12-03 08:29:24 UTC  CROP  P23 P23_c01.jpg scan_box=1399,176,1563,248 size=700x307 on=G01
2026-12-03 08:29:24 UTC  CROP  P24 P24_c01.jpg scan_box=1343,254,1666,396 size=700x308 on=G01
2026-12-03 08:29:24 UTC  CROP  P25 P25_c01.jpg scan_box=627,1431,975,1555 size=700x249 on=G04
2026-12-03 08:30:20 UTC  READINGS  places=20 letters=39 seen_sha256=582369fd3aba9e2e0f8e9e53b29057a3aaa08cf985ccc1811083fa0e405d481d
2026-12-03 08:31:14 UTC  CROP  P08 P08_c04.jpg scan_box=928,452,1025,510 size=700x419
2026-12-03 08:31:14 UTC  CROP  P15 P15_c02.jpg scan_box=1397,841,1531,908 size=700x350
2026-12-03 08:31:14 UTC  CROP  P24 P24_c02.jpg scan_box=560,1498,910,1604 size=700x212 on=G04
2026-12-03 08:31:14 UTC  CROP  P25 P25_c02.jpg scan_box=381,1777,775,1909 size=700x235 on=G04
2026-12-03 08:31:14 UTC  CROP  X01 X01_c01.jpg scan_box=723,1485,1368,1571 size=700x93 on=G04
2026-12-03 08:31:15 UTC  CROP  P22 P22_c03.jpg scan_box=378,1815,475,1867 size=700x375 on=G05
2026-12-03 08:32:46 UTC  CROP  P23 P23_c02.jpg scan_box=1428,345,1559,398 size=700x283 on=G01
2026-12-03 08:32:46 UTC  CROP  P07 P07_c01.jpg scan_box=450,283,635,384 size=700x382
2026-12-03 08:32:46 UTC  CROP  P08 P08_c05.jpg scan_box=988,300,1076,365 size=700x517
2026-12-03 08:34:09 UTC  APPLY  places=20 changed=11 page_sha256=212f9affbc26def63b3b16c5efa184efca791d39339847cbb203733f070788ff answers_sha256=11b2b8db397d05d6b14337af47e46c4aebd87c0e8aec716efaa732b50236ac0c unknown_commands=0
2026-12-03 08:34:09 UTC  DONE  all conditions hold
```
