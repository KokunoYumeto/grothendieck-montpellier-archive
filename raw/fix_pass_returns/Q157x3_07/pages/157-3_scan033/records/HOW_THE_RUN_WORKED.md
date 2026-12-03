# How the run worked: Q157x3_07_157-3_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_07_157-3_033

Page: cote 157-3, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 18:19:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:16:35 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=11
2026-12-03 18:17:05 UTC  CROP  P01 P01_c01.jpg scan_box=1446,237,1669,347 size=700x345
2026-12-03 18:17:05 UTC  CROP  P02 P02_c01.jpg scan_box=1030,330,1226,408 size=700x279
2026-12-03 18:17:05 UTC  CROP  P03 P03_c01.jpg scan_box=372,527,576,613 size=700x295
2026-12-03 18:17:05 UTC  CROP  P04 P04_c01.jpg scan_box=680,486,992,605 size=700x267
2026-12-03 18:17:05 UTC  CROP  P05 P05_c01.jpg scan_box=552,609,890,708 size=700x205
2026-12-03 18:17:05 UTC  CROP  P06 P06_c01.jpg scan_box=573,711,760,793 size=700x307
2026-12-03 18:17:06 UTC  CROP  P07 P07_c01.jpg scan_box=1437,778,1655,876 size=700x315
2026-12-03 18:17:06 UTC  CROP  P08 P08_c01.jpg scan_box=597,921,951,1006 size=700x168
2026-12-03 18:17:06 UTC  CROP  P09 P09_c01.jpg scan_box=458,1002,634,1108 size=700x422
2026-12-03 18:17:50 UTC  READINGS  places=9 letters=9 seen_sha256=2038ff34c88b9c636d6f21c35f06d0c70bdb97b1b928588aea53c0764d9e896a
2026-12-03 18:18:47 UTC  CROP  P04 P04_c02.jpg scan_box=1007,497,1330,614 size=700x254
2026-12-03 18:18:47 UTC  CROP  X01 X01_c01.jpg scan_box=506,1437,868,1528 size=700x176 on=G03
2026-12-03 18:19:56 UTC  APPLY  places=9 changed=9 page_sha256=15f3ba6e5b46d4461699a76b5482bfacc465f50d11478169f950115e97458bf3 answers_sha256=a06f6e271fd8de8c8a92908fcfe90676606291bb0e3f2ecf25163293e900bd2c unknown_commands=0
2026-12-03 18:19:57 UTC  DONE  all conditions hold
```
