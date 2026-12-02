# How the run worked: Q126_05_126_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_05_126_024

Page: cote 126, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:17 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=28
2026-12-02 08:34:59 UTC  CROP  P01 P01_c01.jpg scan_box=1239,93,1544,178 size=700x195
2026-12-02 08:34:59 UTC  CROP  P03 P03_c01.jpg scan_box=546,473,631,556 size=700x684
2026-12-02 08:34:59 UTC  CROP  P04 P04_c01.jpg scan_box=865,599,947,655 size=700x478
2026-12-02 08:34:59 UTC  CROP  P07 P07_c01.jpg scan_box=895,665,1120,741 size=700x236
2026-12-02 08:34:59 UTC  CROP  P08 P08_c01.jpg scan_box=1307,659,1429,735 size=700x436
2026-12-02 08:35:00 UTC  CROP  P10 P10_c01.jpg scan_box=175,747,550,878 size=700x245 on=page.jpg
2026-12-02 08:35:00 UTC  CROP  P11 P11_c01.jpg scan_box=350,863,488,942 size=700x401
2026-12-02 08:35:00 UTC  CROP  P11 P11_c02.jpg scan_box=518,854,609,945 size=700x700
2026-12-02 08:35:00 UTC  CROP  P14 P14_c01.jpg scan_box=1047,959,1214,1023 size=700x268
2026-12-02 08:35:00 UTC  CROP  P15 P15_c01.jpg scan_box=1354,1041,1444,1113 size=700x560
2026-12-02 08:35:01 UTC  CROP  P18 P18_c01.jpg scan_box=1007,1383,1164,1451 size=700x303
2026-12-02 08:35:01 UTC  CROP  P19 P19_c01.jpg scan_box=651,1496,814,1553 size=700x245
2026-12-02 08:35:01 UTC  CROP  P20 P20_c01.jpg scan_box=876,1483,1319,1550 size=700x106
2026-12-02 08:35:01 UTC  CROP  P21 P21_c01.jpg scan_box=582,1672,748,1783 size=700x468
2026-12-02 08:35:01 UTC  CROP  P22 P22_c01.jpg scan_box=895,1780,1050,1857 size=700x348
2026-12-02 08:35:01 UTC  CROP  P23 P23_c01.jpg scan_box=1074,1767,1223,1827 size=700x282
2026-12-02 08:35:01 UTC  CROP  P24 P24_c01.jpg scan_box=1287,1822,1483,1902 size=700x286
2026-12-02 08:35:02 UTC  CROP  P25 P25_c01.jpg scan_box=468,1936,720,2012 size=700x211
2026-12-02 08:35:02 UTC  CROP  P26 P26_c01.jpg scan_box=1247,1894,1355,1988 size=700x609 on=G05
2026-12-02 08:35:02 UTC  CROP  P27 P27_c01.jpg scan_box=1461,1932,1576,1995 size=700x383 on=G05
2026-12-02 08:35:02 UTC  CROP  P28 P28_c01.jpg scan_box=33,2059,109,2130 size=700x654
2026-12-02 08:36:29 UTC  REFUSED  readings.py: out/seen.tsv has no full row (what the ink shows, and your reading) for: P10. Write those rows, then run this again.
2026-12-02 08:36:48 UTC  READINGS  places=19 letters=38 seen_sha256=254e0e0eb22b062a505f254da527448e279bcbedc1856fa08cf284034b5fe42a
2026-12-02 08:39:48 UTC  APPLY  places=19 changed=9 page_sha256=9a2aaf29b086d72a359104cfeb18bb760fd3087d0e222002303b574d70a0e004 answers_sha256=f80efa4fc2abc498e173d127fa2c6795140a1954f6d251afeb1d213ac86d72ce unknown_commands=0
2026-12-02 08:39:48 UTC  DONE  all conditions hold
2026-12-02 09:16:49 UTC  DONE  all conditions hold
```
