# How the run worked: P78_02_78_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_02_78_011

Page: cote 78, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: X01 (none (G06 x1.00)), X02 (none (G06 x1.00)).

## The log

```
2026-12-02 08:05:01 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=24
2026-12-02 08:06:10 UTC  CROP  P02 P02_c01.jpg scan_box=799,185,1044,289 size=700x297
2026-12-02 08:06:10 UTC  CROP  P04 P04_c01.jpg scan_box=1453,402,1537,465 size=700x525
2026-12-02 08:06:10 UTC  CROP  P06 P06_c01.jpg scan_box=911,574,1297,667 size=700x169
2026-12-02 08:06:11 UTC  CROP  P09 P09_c01.jpg scan_box=735,767,1039,837 size=700x161
2026-12-02 08:06:11 UTC  CROP  P11 P11_c01.jpg scan_box=1066,860,1340,969 size=700x278
2026-12-02 08:06:11 UTC  CROP  P12 P12_c01.jpg scan_box=959,1003,1471,1108 size=700x144
2026-12-02 08:06:11 UTC  CROP  P13 P13_c01.jpg scan_box=317,1331,448,1434 size=700x550
2026-12-02 08:06:11 UTC  CROP  P15 P15_c01.jpg scan_box=1326,1310,1544,1416 size=700x340
2026-12-02 08:06:11 UTC  CROP  P18 P18_c01.jpg scan_box=678,1667,922,1759 size=700x264
2026-12-02 08:06:12 UTC  CROP  P18 P18_c02.jpg scan_box=1236,1664,1417,1765 size=700x391
2026-12-02 08:06:12 UTC  CROP  P18 P18_c03.jpg scan_box=1089,1777,1228,1850 size=700x368
2026-12-02 08:06:12 UTC  CROP  P19 P19_c01.jpg scan_box=859,1857,922,1924 size=658x700 on=G05
2026-12-02 08:06:12 UTC  CROP  P20 P20_c01.jpg scan_box=627,2131,1293,2208 size=700x81
2026-12-02 08:06:12 UTC  CROP  P21 P21_c01.jpg scan_box=1057,2164,1326,2229 size=700x169
2026-12-02 08:06:12 UTC  CROP  P22 P22_c01.jpg scan_box=711,2289,788,2334 size=700x409
2026-12-02 08:06:13 UTC  CROP  P23 P23_c01.jpg scan_box=913,2284,1061,2337 size=700x251
2026-12-02 08:06:13 UTC  CROP  P02 P02_c02.jpg scan_box=107,22,268,180 size=700x687
2026-12-02 08:06:54 UTC  READINGS  places=14 letters=28 seen_sha256=bc106af28220b36f15f91ed582a306274bcf7137da12fb95b9c93fc465d45275
2026-12-02 08:09:22 UTC  APPLY  places=14 changed=7 page_sha256=2e4e9cbbb28bf207c6da9e4cd3dbeda368ea1cf5d1eb1e739b3ffcdad9ee4a44 answers_sha256=d01ce21d2d48192707cbd6f2fe26ff7394f817cb5c16069cbd18c6bfbd82b70c unknown_commands=0
2026-12-02 08:09:22 UTC  DONE  all conditions hold
2026-12-02 08:30:35 UTC  DONE  all conditions hold
```
