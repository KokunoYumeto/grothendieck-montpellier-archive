# How the run worked: Q157x5a_01_157-5_533

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_01_157-5_533

Page: cote 157-5, scan 533. Written by tools/done.py from out/progress.log, 2026-12-03 17:50:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:44:19 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=39
2026-12-03 17:45:36 UTC  CROP  P01 P01_c01.jpg scan_box=1491,51,1578,152 size=603x700
2026-12-03 17:45:36 UTC  CROP  P01 P01_c02.jpg scan_box=236,169,303,266 size=484x700
2026-12-03 17:45:37 UTC  CROP  P02 P02_c01.jpg scan_box=392,132,885,255 size=700x175
2026-12-03 17:45:37 UTC  CROP  P20 P20_c01.jpg scan_box=1369,1231,1668,1357 size=700x295
2026-12-03 17:45:38 UTC  CROP  P33 P33_c01.jpg scan_box=539,2208,619,2301 size=602x700 on=G04
2026-12-03 17:45:38 UTC  CROP  P40 P40_c01.jpg scan_box=20,6,218,458 size=307x700 on=G01
2026-12-03 17:45:39 UTC  CROP  P41 P41_c01.jpg scan_box=15,974,262,1396 size=410x700 on=G02
2026-12-03 17:46:53 UTC  CROP  P40 P40_c02.jpg scan_box=86,8,141,115 size=360x700 on=G01
2026-12-03 17:47:09 UTC  READINGS  places=6 letters=6 seen_sha256=8e0eeef4053068d05be411288279425d2c1f6ebd31d95edd13da4d273a002245
2026-12-03 17:48:39 UTC  CROP  X01 X01_c01.jpg scan_box=588,694,783,771 size=700x276 on=G01
2026-12-03 17:48:40 UTC  CROP  X02 X02_c01.jpg scan_box=492,853,623,1001 size=620x700 on=G02
2026-12-03 17:50:23 UTC  APPLY  places=6 changed=5 page_sha256=3b31d84bbcef71c313f3644dbb4d556ce4b240196c7ea78383677c3113f57641 answers_sha256=34667f55ff2601c59fddbc8c6b35796c2cb743cf056a20ed2f0a608ed83c9873 unknown_commands=0
2026-12-03 17:50:23 UTC  DONE  all conditions hold
```
