# How the run worked: Q156x8_10_156-8_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_10_156-8_051

Page: cote 156-8, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 20:09:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:31:17 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=28
2026-12-03 19:32:18 UTC  CROP  P01 P01_c01.jpg scan_box=424,70,806,145 size=700x137
2026-12-03 19:32:18 UTC  CROP  P04 P04_c01.jpg scan_box=275,494,577,592 size=700x227
2026-12-03 19:32:18 UTC  CROP  P05 P05_c01.jpg scan_box=806,564,1004,625 size=700x216
2026-12-03 19:32:18 UTC  CROP  P07 P07_c01.jpg scan_box=499,641,778,762 size=700x304
2026-12-03 19:32:18 UTC  CROP  P09 P09_c01.jpg scan_box=282,1047,524,1145 size=700x283
2026-12-03 19:32:18 UTC  CROP  P11 P11_c01.jpg scan_box=286,1122,643,1195 size=700x143
2026-12-03 19:32:19 UTC  CROP  P12 P12_c01.jpg scan_box=1166,1262,1338,1374 size=700x456 on=G04
2026-12-03 19:32:19 UTC  CROP  P13 P13_c01.jpg scan_box=872,1310,1379,1433 size=700x170 on=G04
2026-12-03 19:32:19 UTC  CROP  P14 P14_c01.jpg scan_box=357,1465,426,1535 size=690x700 on=G04
2026-12-03 19:32:19 UTC  CROP  P15 P15_c01.jpg scan_box=1233,1370,1628,1453 size=700x147 on=G04
2026-12-03 19:32:19 UTC  CROP  P18 P18_c01.jpg scan_box=1316,1552,1626,1630 size=700x176
2026-12-03 19:32:19 UTC  CROP  P19 P19_c01.jpg scan_box=699,1640,1153,1722 size=700x126 on=G04
2026-12-03 19:32:19 UTC  CROP  P20 P20_c01.jpg scan_box=298,1818,484,1892 size=700x278 on=M01
2026-12-03 19:32:55 UTC  CROP  P18 P18_c02.jpg scan_box=1312,1519,1638,1603 size=700x180 on=G04
2026-12-03 19:32:55 UTC  CROP  P21 P21_c01.jpg scan_box=814,1736,1397,1836 size=700x120
2026-12-03 19:32:55 UTC  CROP  P22 P22_c01.jpg scan_box=301,1825,686,1952 size=700x231
2026-12-03 19:32:55 UTC  CROP  P23 P23_c01.jpg scan_box=839,1791,1348,1876 size=700x117
2026-12-03 19:32:55 UTC  CROP  P24 P24_c01.jpg scan_box=539,1869,1195,1993 size=700x132
2026-12-03 19:32:55 UTC  CROP  P25 P25_c01.jpg scan_box=877,1940,1431,2053 size=700x143
2026-12-03 19:32:55 UTC  CROP  P26 P26_c01.jpg scan_box=365,2046,827,2147 size=700x153
2026-12-03 19:32:56 UTC  CROP  P27 P27_c01.jpg scan_box=551,2094,1188,2199 size=700x115 on=M01
2026-12-03 19:32:56 UTC  CROP  P28 P28_c01.jpg scan_box=931,2152,1265,2324 size=700x360 on=M01
2026-12-03 19:32:56 UTC  CROP  P29 P29_c01.jpg scan_box=15,1453,342,1851 size=575x700 on=page.jpg
2026-12-03 19:32:56 UTC  CROP  P30 P30_c01.jpg scan_box=3,1807,414,2202 size=700x673 on=page.jpg
2026-12-03 19:33:11 UTC  CROP  P29 P29_c02.jpg scan_box=147,1234,330,1549 size=407x700 on=page.jpg
2026-12-03 19:33:11 UTC  CROP  P30 P30_c02.jpg scan_box=155,1688,410,1923 size=700x645 on=page.jpg
2026-12-03 19:33:11 UTC  CROP  X01 X01_c01.jpg scan_box=509,837,971,936 size=700x150 on=G02
2026-12-03 19:34:16 UTC  READINGS  places=23 letters=46 seen_sha256=90378111ab5236395024ea28c383963554e91594d74c0b498a4fe48a4ff5d8b8
2026-12-03 19:39:16 UTC  APPLY  places=23 changed=14 page_sha256=9c057bd68e678d5bd190d54c34eb013aea39a9c1dc77ec33efc75478b9c4887c answers_sha256=760a3e9333a9aca6f3e8cb04f493a5bc225fb8b4557abb62852554187e1ab55a unknown_commands=0
2026-12-03 19:39:17 UTC  DONE  all conditions hold
2026-12-03 19:58:23 UTC  APPLY  places=23 changed=14 page_sha256=8ff7ca6ba1f820ac0f1638cbb38076bf45565d0204da94999f30a1f0969c2cc7 answers_sha256=449add69af6fa8f09a720a3a12d78d8835fb07422730f4262432d86d8de66b9c unknown_commands=0
2026-12-03 19:58:23 UTC  DONE  all conditions hold
2026-12-03 20:00:59 UTC  DONE  all conditions hold
2026-12-03 20:09:09 UTC  DONE  all conditions hold
```
