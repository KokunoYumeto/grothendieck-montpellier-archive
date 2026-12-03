# How the run worked: Q157x4_03_157-4_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_03_157-4_015

Page: cote 157-4, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:45 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=32
2026-12-03 15:43:34 UTC  CROP  P04 P04_c01.jpg scan_box=454,415,592,488 size=700x370
2026-12-03 15:43:34 UTC  CROP  P07 P07_c01.jpg scan_box=590,577,676,649 size=700x586
2026-12-03 15:43:35 UTC  CROP  P08 P08_c01.jpg scan_box=1487,483,1654,591 size=700x453
2026-12-03 15:43:35 UTC  CROP  P12 P12_c01.jpg scan_box=431,885,811,989 size=700x192
2026-12-03 15:43:36 UTC  CROP  P12 P12_c02.jpg scan_box=945,834,1299,927 size=700x184
2026-12-03 15:43:37 UTC  CROP  P13 P13_c01.jpg scan_box=1336,926,1490,1010 size=700x382
2026-12-03 15:43:37 UTC  CROP  P15 P15_c01.jpg scan_box=463,1116,582,1213 size=700x571
2026-12-03 15:43:38 UTC  CROP  P17 P17_c01.jpg scan_box=848,1067,968,1145 size=700x455
2026-12-03 15:43:38 UTC  CROP  P21 P21_c01.jpg scan_box=827,1397,947,1464 size=700x391
2026-12-03 15:43:39 UTC  CROP  P21 P21_c02.jpg scan_box=854,1310,1197,1414 size=700x212
2026-12-03 15:43:39 UTC  CROP  P23 P23_c01.jpg scan_box=372,1601,743,1706 size=700x198
2026-12-03 15:43:40 UTC  CROP  P25 P25_c01.jpg scan_box=855,1823,1178,1941 size=700x256
2026-12-03 15:43:41 UTC  CROP  P27 P27_c01.jpg scan_box=1573,1765,1675,1840 size=700x515
2026-12-03 15:43:41 UTC  CROP  P28 P28_c01.jpg scan_box=1233,1869,1546,1957 size=700x197
2026-12-03 15:43:42 UTC  CROP  P29 P29_c01.jpg scan_box=1228,1933,1443,2014 size=700x264
2026-12-03 15:43:43 UTC  CROP  P29 P29_c02.jpg scan_box=1438,1926,1584,2012 size=700x412
2026-12-03 15:43:43 UTC  CROP  P30 P30_c01.jpg scan_box=947,2074,1279,2255 size=700x382
2026-12-03 15:43:44 UTC  CROP  P32 P32_c01.jpg scan_box=846,2215,1053,2341 size=700x426
2026-12-03 15:43:44 UTC  CROP  P32 P32_c02.jpg scan_box=1307,2191,1522,2303 size=700x365
2026-12-03 15:46:23 UTC  READINGS  places=15 letters=15 seen_sha256=c05e05e943029ccef015e45ed1b9cbcc2e8c64b6e96009e4b3cb32e9ee11e6f9
2026-12-03 15:51:02 UTC  APPLY  places=15 changed=12 page_sha256=8661835d26a142084842e6ae0b40cf33e8af6e8913bfc6d5a4bbf20d181a911d answers_sha256=a66711b2303523fcaa91f4b5e7dde884d3395cc58c3fc8a114c2495593a792b7 unknown_commands=0
2026-12-03 15:51:02 UTC  DONE  all conditions hold
2026-12-03 16:05:48 UTC  DONE  all conditions hold
```
