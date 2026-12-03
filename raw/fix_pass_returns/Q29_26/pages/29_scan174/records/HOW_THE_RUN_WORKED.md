# How the run worked: Q29_26_29_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_26_29_174

Page: cote 29, scan 174. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:42 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=9
2026-12-03 15:55:41 UTC  CROP  P01 P01_c01.jpg scan_box=392,213,1031,289 size=700x83
2026-12-03 15:55:41 UTC  CROP  P01 P01_c02.jpg scan_box=1464,190,1599,265 size=700x389
2026-12-03 15:55:41 UTC  CROP  P04 P04_c01.jpg scan_box=388,887,496,957 size=700x454
2026-12-03 15:55:41 UTC  CROP  P05 P05_c01.jpg scan_box=1012,862,1318,945 size=700x190
2026-12-03 15:55:42 UTC  CROP  P05 P05_c02.jpg scan_box=1294,845,1518,929 size=700x262
2026-12-03 15:55:42 UTC  CROP  P06 P06_c01.jpg scan_box=403,1049,733,1126 size=700x163
2026-12-03 15:55:42 UTC  CROP  P07 P07_c01.jpg scan_box=1098,1034,1482,1119 size=700x155
2026-12-03 15:55:42 UTC  CROP  P08 P08_c01.jpg scan_box=423,1172,736,1265 size=700x208
2026-12-03 15:55:43 UTC  CROP  P09 P09_c01.jpg scan_box=402,1318,653,1402 size=700x234
2026-12-03 15:56:30 UTC  READINGS  places=9 letters=18 seen_sha256=7c8056182dd653202d885cdbd0bb59cb82175d58f3407c15eb4cede45e6f526c
2026-12-03 15:58:17 UTC  APPLY  places=9 changed=2 page_sha256=937852a14018625c6e2c3f4f25a899a82c90a7f9aa85a86472d6a2b24f5ac60e answers_sha256=a707b8d2d74dae8779ca11bfeb694d717574845f44d0b1ed7c89f75317620021 unknown_commands=0
2026-12-03 15:58:17 UTC  DONE  all conditions hold
```
