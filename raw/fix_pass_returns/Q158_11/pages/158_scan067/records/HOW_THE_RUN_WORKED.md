# How the run worked: Q158_11_158_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_11_158_067

Page: cote 158, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:02 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-02 13:07:20 UTC  CROP  P01 P01_c01.jpg scan_box=1053,43,1169,177 size=606x700
2026-12-02 13:07:21 UTC  CROP  P02 P02_c01.jpg scan_box=295,434,659,591 size=700x302
2026-12-02 13:07:22 UTC  CROP  P02 P02_c02.jpg scan_box=247,656,395,792 size=700x643
2026-12-02 13:07:22 UTC  CROP  P02 P02_c03.jpg scan_box=430,937,598,1034 size=700x404
2026-12-02 13:07:23 UTC  CROP  P03 P03_c01.jpg scan_box=1110,456,1348,640 size=700x541
2026-12-02 13:07:23 UTC  CROP  P04 P04_c01.jpg scan_box=1077,689,1434,929 size=700x471
2026-12-02 13:07:24 UTC  CROP  P05 P05_c01.jpg scan_box=976,1026,1273,1170 size=700x339 on=G03
2026-12-02 13:07:25 UTC  CROP  P06 P06_c01.jpg scan_box=1240,1106,1491,1298 size=700x535 on=G03
2026-12-02 13:07:25 UTC  CROP  P07 P07_c01.jpg scan_box=1063,1295,1487,1558 size=700x434
2026-12-02 13:07:26 UTC  CROP  P08 P08_c01.jpg scan_box=349,1437,864,1733 size=700x402
2026-12-02 13:07:27 UTC  CROP  P08 P08_c02.jpg scan_box=305,2145,911,2239 size=700x109 on=G05
2026-12-02 13:07:27 UTC  CROP  P09 P09_c01.jpg scan_box=1161,1620,1481,1809 size=700x413
2026-12-02 13:07:28 UTC  CROP  P10 P10_c01.jpg scan_box=867,1795,1256,1894 size=700x178
2026-12-02 13:07:28 UTC  CROP  P10 P10_c02.jpg scan_box=1006,1911,1366,2011 size=700x194
2026-12-02 13:07:29 UTC  CROP  P11 P11_c01.jpg scan_box=818,2061,1071,2318 size=689x700
2026-12-02 13:07:29 UTC  CROP  P11 P11_c02.jpg scan_box=1135,2143,1413,2222 size=700x199
2026-12-02 13:08:59 UTC  READINGS  places=11 letters=22 seen_sha256=4d25d28797d2b2cc57bfd03380ac5b3c6efc68d3052f2960ae58bc6cf5abe843
2026-12-02 13:10:57 UTC  CROP  P08 P08_c03.jpg scan_box=496,1449,704,1531 size=700x276 on=G04
2026-12-02 13:12:35 UTC  APPLY  places=11 changed=8 page_sha256=1cf977dfed67b9277c4eaec5db7cadf69b08a09487d1a6ef0a3795b585644fd7 answers_sha256=0f78f27645d7a8e503abfee7b60ae07790d9ea9d3d20266bbabbf14d5bd69725 unknown_commands=0
2026-12-02 13:12:35 UTC  DONE  all conditions hold
2026-12-02 13:30:51 UTC  DONE  all conditions hold
```
