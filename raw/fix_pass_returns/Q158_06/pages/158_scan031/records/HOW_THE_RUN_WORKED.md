# How the run worked: Q158_06_158_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_06_158_031

Page: cote 158, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:05:20 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=6
2026-12-02 12:06:51 UTC  CROP  P01 P01_c01.jpg scan_box=235,55,455,451 size=389x700 on=page.jpg
2026-12-02 12:06:51 UTC  CROP  P01 P01_c02.jpg scan_box=457,60,809,230 size=700x338
2026-12-02 12:06:51 UTC  CROP  P01 P01_c03.jpg scan_box=1047,54,1321,218 size=700x419
2026-12-02 12:06:51 UTC  CROP  P01 P01_c04.jpg scan_box=1232,282,1448,465 size=700x593
2026-12-02 12:06:52 UTC  CROP  P02 P02_c01.jpg scan_box=1071,711,1280,824 size=700x378
2026-12-02 12:06:52 UTC  CROP  P03 P03_c01.jpg scan_box=433,969,862,1104 size=700x220
2026-12-02 12:06:52 UTC  CROP  P03 P03_c02.jpg scan_box=933,943,1328,1173 size=700x408
2026-12-02 12:06:52 UTC  CROP  P04 P04_c01.jpg scan_box=606,1292,910,1431 size=700x320
2026-12-02 12:07:45 UTC  READINGS  places=4 letters=8 seen_sha256=4f11c083cd44813c0d3208cf3d16de107e36853ba13cb783b65f7cde13c27110
2026-12-02 12:10:04 UTC  APPLY  places=4 changed=2 page_sha256=db1786a2c02ed07fee90265baf87f555d013b124c05e8861bd19772a9ed6deab answers_sha256=6b041a9e49dbdb408a866ddfb4e0b255cab9584cd2c6e58772c6e5b7fec406a1 unknown_commands=0
2026-12-02 12:10:04 UTC  DONE  all conditions hold
2026-12-02 12:35:08 UTC  DONE  all conditions hold
```
