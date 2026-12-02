# How the run worked: Q23_05_23_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_05_23_046

Page: cote 23, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:49 UTC  PLACES  places=13 pictures=8 his=0 placed_by_map=30
2026-12-02 19:33:23 UTC  CROP  P01 P01_c01.jpg scan_box=399,45,561,111 size=700x285
2026-12-02 19:33:23 UTC  CROP  P09 P09_c01.jpg scan_box=381,848,602,919 size=700x225
2026-12-02 19:33:25 UTC  CROP  P10 P10_c01.jpg scan_box=893,843,985,913 size=700x533
2026-12-02 19:33:26 UTC  CROP  P13 P13_c01.jpg scan_box=862,960,1052,1024 size=700x236
2026-12-02 19:33:27 UTC  CROP  P15 P15_c01.jpg scan_box=887,1018,1022,1090 size=700x373
2026-12-02 19:33:28 UTC  CROP  P16 P16_c01.jpg scan_box=434,1149,610,1216 size=700x266
2026-12-02 19:33:29 UTC  CROP  P20 P20_c01.jpg scan_box=513,1558,649,1608 size=700x257
2026-12-02 19:33:31 UTC  CROP  P21 P21_c01.jpg scan_box=1456,1524,1672,1606 size=700x266
2026-12-02 19:33:32 UTC  CROP  P22 P22_c01.jpg scan_box=617,1608,728,1675 size=700x423
2026-12-02 19:33:32 UTC  CROP  P25 P25_c01.jpg scan_box=1367,1659,1597,1722 size=700x192
2026-12-02 19:33:33 UTC  CROP  P26 P26_c01.jpg scan_box=420,1741,539,1798 size=700x335
2026-12-02 19:33:34 UTC  CROP  P29 P29_c01.jpg scan_box=749,1844,859,1906 size=700x395
2026-12-02 19:33:35 UTC  CROP  P30 P30_c01.jpg scan_box=815,1912,1134,1972 size=700x132
2026-12-02 19:34:24 UTC  READINGS  places=13 letters=26 seen_sha256=7c431748f3def7725ba81bb43674e71391c839c4f3b0760a2e2a091d42edd8d5
2026-12-02 19:34:38 UTC  CROP  P30 P30_c02.jpg scan_box=348,1920,602,2001 size=700x223
2026-12-02 19:34:39 UTC  CROP  X01 X01_c01.jpg scan_box=488,43,562,111 size=700x643 on=G01
2026-12-02 19:35:50 UTC  APPLY  places=13 changed=2 page_sha256=0620aee887ba7b8631ed4ac1ab44585a96caa4ca0b3e298a24b2067e850507d4 answers_sha256=96c21c11f0212fd1b3075d45e2ff2575a7b4b409d932e19bb1d868751193014c unknown_commands=0
2026-12-02 19:35:50 UTC  DONE  all conditions hold
2026-12-02 19:37:50 UTC  DONE  all conditions hold
```
