# How the run worked: Q9_21_9_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_21_9_026

Page: cote 9, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 08:52:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:43:48 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=1
2026-12-03 08:45:22 UTC  CROP  P01 P01_c01.jpg scan_box=585,335,1197,452 size=700x134
2026-12-03 08:45:22 UTC  CROP  P01 P01_c02.jpg scan_box=362,553,907,765 size=700x272
2026-12-03 08:45:22 UTC  CROP  P02 P02_c01.jpg scan_box=1037,521,1626,756 size=700x279 on=G01
2026-12-03 08:45:22 UTC  CROP  P01 P01_c03.jpg scan_box=970,732,1527,1003 size=700x341
2026-12-03 08:46:15 UTC  READINGS  places=3 letters=5 seen_sha256=2704c2a45e5919ce0c83df59157d274e253f174b815b9efd9f3370d63d721683
2026-12-03 08:47:04 UTC  CROP  P02 P02_c02.jpg scan_box=1255,417,1368,498 size=700x502 on=G01
2026-12-03 08:47:04 UTC  CROP  P03 P03_c01.jpg scan_box=941,534,1624,739 size=700x210 on=G01
2026-12-03 08:50:09 UTC  APPLY-STOPPED  rows P01 and P02 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:51:21 UTC  APPLY  places=3 changed=1 page_sha256=30be4d8b904cedc288d2d2f1abc1b25fac655e3ed87733fa7dc39dd0fec85f1c answers_sha256=ba66c9ecadcf6061f42e10c4a68fdf32ac2bd4e0dcb222d408cef1eda7b99d0c unknown_commands=0
2026-12-03 08:51:21 UTC  DONE  all conditions hold
2026-12-03 08:52:02 UTC  DONE  all conditions hold
```
