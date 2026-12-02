# How the run worked: Q14_17_14_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_17_14_118

Page: cote 14, scan 118. Written by tools/done.py from out/progress.log, 2026-12-02 13:47:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:29 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=8
2026-12-02 13:07:14 UTC  CROP  P01 P01_c01.jpg scan_box=1432,268,1549,349 size=700x485
2026-12-02 13:07:14 UTC  CROP  P02 P02_c01.jpg scan_box=1031,487,1188,543 size=700x250
2026-12-02 13:07:14 UTC  CROP  P02 P02_c02.jpg scan_box=1241,449,1660,520 size=700x119
2026-12-02 13:07:14 UTC  CROP  P03 P03_c01.jpg scan_box=936,536,1117,609 size=700x282
2026-12-02 13:07:15 UTC  CROP  P05 P05_c01.jpg scan_box=935,764,1312,844 size=700x149
2026-12-02 13:07:15 UTC  CROP  P05 P05_c02.jpg scan_box=1119,837,1398,910 size=700x183
2026-12-02 13:07:15 UTC  CROP  P06 P06_c01.jpg scan_box=430,945,619,1023 size=700x289
2026-12-02 13:07:15 UTC  CROP  P07 P07_c01.jpg scan_box=739,939,925,1030 size=700x342
2026-12-02 13:07:15 UTC  CROP  P08 P08_c01.jpg scan_box=932,1033,1077,1103 size=700x338
2026-12-02 13:07:16 UTC  CROP  P08 P08_c02.jpg scan_box=1251,1017,1444,1096 size=700x287
2026-12-02 13:08:03 UTC  READINGS  places=7 letters=14 seen_sha256=e6040acf833c870c454c027d935dd624fae795362e58f73b2d5c7b8486b9cfdc
2026-12-02 13:09:19 UTC  CROP  P05 P05_c03.jpg scan_box=945,843,1033,911 size=700x541
2026-12-02 13:10:48 UTC  APPLY  places=7 changed=5 page_sha256=d24e619ab769e0610dbb049f62ca4b19b3c434f3ae57a246abb4daeb579ff7b5 answers_sha256=4058f5ebe5ea3b2039cdfb8d729941fe42a3de9d2585888f3267215ca7eabf7e unknown_commands=0
2026-12-02 13:10:48 UTC  DONE  all conditions hold
2026-12-02 13:47:56 UTC  DONE  all conditions hold
```
