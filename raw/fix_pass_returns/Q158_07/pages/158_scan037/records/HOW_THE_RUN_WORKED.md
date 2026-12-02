# How the run worked: Q158_07_158_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_07_158_037

Page: cote 158, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:16 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=33
2026-12-02 08:45:41 UTC  CROP  P01 P01_c01.jpg scan_box=866,43,1329,161 size=700x178
2026-12-02 08:45:41 UTC  CROP  P03 P03_c01.jpg scan_box=1197,151,1329,212 size=700x323
2026-12-02 08:45:41 UTC  CROP  P06 P06_c01.jpg scan_box=722,209,947,296 size=700x271
2026-12-02 08:45:42 UTC  CROP  P08 P08_c01.jpg scan_box=1241,386,1472,482 size=700x291
2026-12-02 08:45:42 UTC  CROP  P10 P10_c01.jpg scan_box=1213,660,1641,751 size=700x149
2026-12-02 08:45:42 UTC  CROP  P12 P12_c01.jpg scan_box=1312,740,1639,861 size=700x259
2026-12-02 08:45:42 UTC  CROP  P13 P13_c01.jpg scan_box=1160,828,1349,931 size=700x381
2026-12-02 08:45:42 UTC  CROP  P14 P14_c01.jpg scan_box=1365,818,1661,922 size=700x246
2026-12-02 08:45:42 UTC  CROP  P18 P18_c01.jpg scan_box=711,1495,965,1612 size=700x322
2026-12-02 08:45:43 UTC  CROP  P19 P19_c01.jpg scan_box=961,1550,1283,1655 size=700x228 on=G04
2026-12-02 08:45:43 UTC  CROP  P23 P23_c01.jpg scan_box=848,1792,1146,1886 size=700x221 on=G04
2026-12-02 08:45:43 UTC  CROP  P24 P24_c01.jpg scan_box=274,1923,416,2012 size=700x439 on=G04
2026-12-02 08:45:43 UTC  CROP  P26 P26_c01.jpg scan_box=514,1955,998,2076 size=700x175
2026-12-02 08:45:43 UTC  CROP  P27 P27_c01.jpg scan_box=403,2062,547,2154 size=700x447
2026-12-02 08:45:43 UTC  CROP  P29 P29_c01.jpg scan_box=404,2209,655,2306 size=700x271
2026-12-02 08:45:44 UTC  CROP  P30 P30_c01.jpg scan_box=653,2212,766,2291 size=700x489
2026-12-02 08:45:44 UTC  CROP  P31 P31_c01.jpg scan_box=774,2208,853,2307 size=559x700
2026-12-02 08:45:44 UTC  CROP  P33 P33_c01.jpg scan_box=999,2252,1441,2338 size=700x136
2026-12-02 08:47:50 UTC  CROP  P18 P18_c02.jpg scan_box=1039,1444,1479,1574 size=700x207
2026-12-02 08:47:50 UTC  CROP  X01 X01_c01.jpg scan_box=920,1852,1188,1932 size=700x209 on=G04
2026-12-02 08:49:03 UTC  READINGS  places=18 letters=36 seen_sha256=1e12cc8e3000193eed86876ce4308ea6fd37036ba1bd59745cfa5048217683c5
2026-12-02 08:51:13 UTC  CROP  P02 P02_c01.jpg scan_box=1005,129,1254,207 size=700x219
2026-12-02 08:53:15 UTC  APPLY  places=18 changed=6 page_sha256=30fb0ac6ba6b8b5adf9e1661c31b6bc4e1de8f2a8560c1b6a4d7724afb36aa68 answers_sha256=03aff7a4c6c5a0a88b6f2511e0c9ca931680474a28e4972e1db4172bba369572 unknown_commands=0
2026-12-02 08:53:16 UTC  DONE  all conditions hold
2026-12-02 09:17:27 UTC  DONE  all conditions hold
```
