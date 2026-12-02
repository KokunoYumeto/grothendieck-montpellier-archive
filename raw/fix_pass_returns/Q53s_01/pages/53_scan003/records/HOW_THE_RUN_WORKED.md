# How the run worked: Q53s_01_53_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q53s_01_53_003

Page: cote 53, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:35:00 UTC  PLACES  places=24 pictures=7 his=0 placed_by_map=36
2026-12-02 15:36:18 UTC  CROP  P03 P03_c01.jpg scan_box=866,38,1201,147 size=700x228
2026-12-02 15:36:18 UTC  CROP  P05 P05_c01.jpg scan_box=1176,152,1671,216 size=700x91
2026-12-02 15:36:18 UTC  CROP  P06 P06_c01.jpg scan_box=420,294,658,367 size=700x215
2026-12-02 15:36:18 UTC  CROP  P07 P07_c01.jpg scan_box=733,340,1048,437 size=700x216
2026-12-02 15:36:18 UTC  CROP  P09 P09_c01.jpg scan_box=403,612,683,689 size=700x192
2026-12-02 15:36:18 UTC  CROP  P10 P10_c01.jpg scan_box=399,712,630,771 size=700x179
2026-12-02 15:36:18 UTC  CROP  P12 P12_c01.jpg scan_box=271,845,385,930 size=700x522
2026-12-02 15:36:19 UTC  CROP  P17 P17_c01.jpg scan_box=744,1007,989,1078 size=700x203
2026-12-02 15:36:19 UTC  CROP  P18 P18_c01.jpg scan_box=944,1252,1238,1322 size=700x167
2026-12-02 15:36:19 UTC  CROP  P19 P19_c01.jpg scan_box=1382,1321,1669,1390 size=700x168
2026-12-02 15:36:19 UTC  CROP  P23 P23_c01.jpg scan_box=897,1552,1176,1615 size=700x158
2026-12-02 15:36:19 UTC  CROP  P24 P24_c01.jpg scan_box=1107,1628,1276,1694 size=700x273
2026-12-02 15:36:20 UTC  CROP  P25 P25_c01.jpg scan_box=1185,1588,1656,1678 size=700x134
2026-12-02 15:36:20 UTC  CROP  P27 P27_c01.jpg scan_box=1435,1639,1659,1693 size=700x169
2026-12-02 15:36:20 UTC  CROP  P28 P28_c01.jpg scan_box=390,1711,463,1762 size=700x489
2026-12-02 15:36:21 UTC  CROP  P29 P29_c01.jpg scan_box=858,1695,1046,1766 size=700x264
2026-12-02 15:36:21 UTC  CROP  P30 P30_c01.jpg scan_box=1150,1713,1216,1765 size=700x552
2026-12-02 15:36:21 UTC  CROP  P31 P31_c01.jpg scan_box=1215,1715,1431,1767 size=700x169
2026-12-02 15:36:21 UTC  CROP  P32 P32_c01.jpg scan_box=638,1819,707,1869 size=700x507
2026-12-02 15:36:21 UTC  CROP  P33 P33_c01.jpg scan_box=906,1765,1548,1827 size=700x68
2026-12-02 15:36:21 UTC  CROP  P34 P34_c01.jpg scan_box=622,1869,949,1920 size=700x109
2026-12-02 15:36:22 UTC  CROP  P36 P36_c01.jpg scan_box=289,2080,441,2150 size=700x322
2026-12-02 15:36:22 UTC  CROP  P37 P37_c01.jpg scan_box=27,1525,311,1690 size=700x407 on=page.jpg
2026-12-02 15:36:22 UTC  CROP  P39 P39_c01.jpg scan_box=7,2048,98,2190 size=449x700 on=page.jpg
2026-12-02 15:36:59 UTC  CROP  X01 X01_c01.jpg scan_box=1418,1710,1701,1763 size=700x131 on=G06
2026-12-02 15:39:08 UTC  READINGS  places=24 letters=29 seen_sha256=0c9c8be2dd0cee769ca4a2590bd884d3bf6fb31b38e4494861969ee7305bbd9c
2026-12-02 15:43:19 UTC  APPLY  places=24 changed=11 page_sha256=84563cb77ab5059754580a5e10e21c5b531cfec328b0d394164ad848e021c86f answers_sha256=b8d204613cd6725593780b62c188613bc1dd2354a401a368243fcae5151b5ac6 unknown_commands=0
2026-12-02 15:43:19 UTC  DONE  all conditions hold
```
