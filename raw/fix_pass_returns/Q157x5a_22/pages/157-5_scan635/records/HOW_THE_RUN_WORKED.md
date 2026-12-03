# How the run worked: Q157x5a_22_157-5_635

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_22_157-5_635

Page: cote 157-5, scan 635. Written by tools/done.py from out/progress.log, 2026-12-03 15:43:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:06 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=23
2026-12-03 15:39:55 UTC  CROP  P01 P01_c01.jpg scan_box=1216,149,1384,241 size=700x383
2026-12-03 15:39:55 UTC  CROP  P02 P02_c01.jpg scan_box=223,275,324,352 size=700x534
2026-12-03 15:39:56 UTC  CROP  P04 P04_c01.jpg scan_box=1226,307,1567,391 size=700x172
2026-12-03 15:39:56 UTC  CROP  P05 P05_c01.jpg scan_box=749,939,933,1026 size=700x331
2026-12-03 15:39:57 UTC  CROP  P06 P06_c01.jpg scan_box=621,1142,1030,1301 size=700x272
2026-12-03 15:39:57 UTC  CROP  P07 P07_c01.jpg scan_box=1179,1205,1283,1291 size=700x579
2026-12-03 15:39:57 UTC  CROP  P10 P10_c01.jpg scan_box=757,1294,1049,1418 size=700x297
2026-12-03 15:39:57 UTC  CROP  P14 P14_c01.jpg scan_box=661,1604,1033,1706 size=700x192 on=G03
2026-12-03 15:39:58 UTC  CROP  P17 P17_c01.jpg scan_box=261,1759,391,1838 size=700x425 on=G03
2026-12-03 15:39:58 UTC  CROP  P18 P18_c01.jpg scan_box=690,1789,875,1879 size=700x341 on=G03
2026-12-03 15:39:58 UTC  CROP  P20 P20_c01.jpg scan_box=1013,1931,1174,2015 size=700x365
2026-12-03 15:39:59 UTC  CROP  P21 P21_c01.jpg scan_box=400,2178,542,2259 size=700x399
2026-12-03 15:41:22 UTC  READINGS  places=12 letters=12 seen_sha256=f5acd89ab7efa71419e22fdbf8639f9acc5ca4f85fdc325723f47aa7aa183561
2026-12-03 15:42:20 UTC  CROP  P18 P18_c02.jpg scan_box=842,1781,1003,1866 size=700x370 on=G03
2026-12-03 15:42:20 UTC  CROP  X01 X01_c01.jpg scan_box=365,535,471,610 size=700x495 on=G01
2026-12-03 15:42:21 UTC  CROP  X02 X02_c01.jpg scan_box=692,1889,816,1955 size=700x373 on=G03
2026-12-03 15:43:54 UTC  APPLY  places=12 changed=12 page_sha256=7c64364e6a12a9b2c8180c11b37f43955b2512459b15d4fc8427ab4a7e102560 answers_sha256=a0cae9699fe257cedae20762228bc10d2276e013c28c385c181476746b5863f8 unknown_commands=0
2026-12-03 15:43:55 UTC  DONE  all conditions hold
```
