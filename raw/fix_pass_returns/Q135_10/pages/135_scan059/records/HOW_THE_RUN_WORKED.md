# How the run worked: Q135_10_135_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_10_135_059

Page: cote 135, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:47 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=12
2026-12-02 19:31:41 UTC  CROP  P01 P01_c01.jpg scan_box=267,249,380,314 size=700x403
2026-12-02 19:31:41 UTC  CROP  P02 P02_c01.jpg scan_box=1562,685,1664,748 size=700x432
2026-12-02 19:31:43 UTC  CROP  P04 P04_c01.jpg scan_box=1092,761,1201,846 size=700x546
2026-12-02 19:31:44 UTC  CROP  P05 P05_c01.jpg scan_box=873,932,1076,1012 size=700x276
2026-12-02 19:31:45 UTC  CROP  P06 P06_c01.jpg scan_box=1556,1094,1634,1158 size=700x574
2026-12-02 19:31:46 UTC  CROP  P07 P07_c01.jpg scan_box=666,1255,788,1321 size=700x379
2026-12-02 19:31:47 UTC  CROP  P08 P08_c01.jpg scan_box=233,1338,433,1413 size=700x262
2026-12-02 19:31:47 UTC  CROP  P09 P09_c01.jpg scan_box=863,1417,1012,1488 size=700x334
2026-12-02 19:31:48 UTC  CROP  P11 P11_c01.jpg scan_box=1486,1679,1642,1753 size=700x332
2026-12-02 19:32:53 UTC  CROP  P09 P09_c02.jpg scan_box=423,1340,513,1417 size=700x599 on=G05
2026-12-02 19:33:36 UTC  READINGS  places=9 letters=17 seen_sha256=64278c6825a7253c32439a7c26e89e6a0c3fc9a60b6412f5c98a77f9c0123178
2026-12-02 19:34:59 UTC  CROP  X01 X01_c01.jpg scan_box=601,27,841,116 size=700x260 on=page.jpg
2026-12-02 19:36:13 UTC  APPLY  places=9 changed=4 page_sha256=9ef2e7d3384d5dd2c7a32c7ffe60c1baf90c07b49954ec9549c17a37333e791c answers_sha256=27eca5e66c1e5e7fff081db7b3a66c2eff3903448c816c7c7041a70509a089c9 unknown_commands=0
2026-12-02 19:36:14 UTC  DONE  all conditions hold
2026-12-02 19:36:55 UTC  DONE  all conditions hold
```
