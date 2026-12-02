# How the run worked: Q158_02_158_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_02_158_008

Page: cote 158, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:52 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=10
2026-12-02 11:37:07 UTC  CROP  P01 P01_c01.jpg scan_box=760,2192,1056,2287 size=700x225 on=G03
2026-12-02 11:37:07 UTC  CROP  P01 P01_c02.jpg scan_box=614,2210,717,2279 size=700x469 on=G03
2026-12-02 11:37:07 UTC  CROP  P02 P02_c01.jpg scan_box=786,1979,1133,2075 size=700x194 on=G03
2026-12-02 11:37:07 UTC  CROP  P03 P03_c01.jpg scan_box=357,1846,641,2110 size=700x651 on=G03
2026-12-02 11:37:08 UTC  CROP  P04 P04_c01.jpg scan_box=1344,1744,1519,1880 size=700x544 on=G02
2026-12-02 11:37:08 UTC  CROP  P05 P05_c01.jpg scan_box=1065,1696,1285,1840 size=700x458 on=G02
2026-12-02 11:37:08 UTC  CROP  P05 P05_c02.jpg scan_box=803,1580,1360,1704 size=700x156 on=G02
2026-12-02 11:37:08 UTC  CROP  P06 P06_c01.jpg scan_box=1056,1410,1295,1502 size=700x269 on=G01
2026-12-02 11:37:08 UTC  CROP  P06 P06_c02.jpg scan_box=684,1151,1167,1390 size=700x346 on=G01
2026-12-02 11:37:08 UTC  CROP  P07 P07_c01.jpg scan_box=1206,910,1366,1032 size=700x534 on=G01
2026-12-02 11:37:09 UTC  CROP  P07 P07_c02.jpg scan_box=532,901,957,1049 size=700x244 on=G01
2026-12-02 11:37:09 UTC  CROP  P08 P08_c01.jpg scan_box=673,510,1212,702 size=700x249 on=page.jpg
2026-12-02 11:37:09 UTC  CROP  P09 P09_c01.jpg scan_box=506,319,905,518 size=700x349 on=page.jpg
2026-12-02 11:37:09 UTC  CROP  P10 P10_c01.jpg scan_box=614,151,981,327 size=700x336 on=page.jpg
2026-12-02 11:37:09 UTC  CROP  P10 P10_c02.jpg scan_box=171,163,610,339 size=700x281 on=page.jpg
2026-12-02 11:37:10 UTC  CROP  P11 P11_c01.jpg scan_box=15,933,554,1236 size=700x394 on=page.jpg
2026-12-02 11:38:24 UTC  CROP  X01 X01_c01.jpg scan_box=31,689,650,849 size=700x181 on=page.jpg
2026-12-02 11:38:24 UTC  READINGS  places=11 letters=21 seen_sha256=ef62ab629fa8a99b75e4d2207a5ef322a5156efccb637e5820521729422f30e3
2026-12-02 11:43:23 UTC  APPLY  places=11 changed=7 page_sha256=e45244839e55188f4cf680582f47292a625f60fae25b8212b7d5eedb88ddc425 answers_sha256=270f689c46f7eb05c58e7a2141108d9c29a15508483bca31601f2868ec3ef2df unknown_commands=0
2026-12-02 11:43:23 UTC  DONE  all conditions hold
2026-12-02 12:15:33 UTC  DONE  all conditions hold
```
