# How the run worked: N34_02_34_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_02_34_025

Page: cote 34, scan 25. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:41:14 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=9
2026-12-01 17:41:59 UTC  CROP  P02 P02_c01.jpg scan_box=1093,57,1285,139 size=700x299
2026-12-01 17:42:00 UTC  CROP  P03 P03_c01.jpg scan_box=704,218,835,294 size=700x406
2026-12-01 17:42:02 UTC  CROP  P03 P03_c02.jpg scan_box=1167,234,1275,290 size=700x363
2026-12-01 17:42:03 UTC  CROP  P04 P04_c01.jpg scan_box=345,308,412,369 size=700x637
2026-12-01 17:42:05 UTC  CROP  P06 P06_c01.jpg scan_box=1057,379,1362,453 size=700x170
2026-12-01 17:42:07 UTC  CROP  P07 P07_c01.jpg scan_box=419,458,514,532 size=700x545
2026-12-01 17:42:08 UTC  CROP  P08 P08_c01.jpg scan_box=821,613,958,682 size=700x353
2026-12-01 17:42:09 UTC  CROP  P11 P11_c01.jpg scan_box=395,927,610,1001 size=700x241
2026-12-01 17:42:42 UTC  CROP  P08 P08_c02.jpg scan_box=686,628,825,696 size=700x342
2026-12-01 17:42:42 UTC  CROP  P11 P11_c02.jpg scan_box=230,946,394,1086 size=700x598
2026-12-01 17:43:17 UTC  READINGS  places=8 letters=15 seen_sha256=19c63d52c73988a3dfe6b031ad7caa00aaaad9071c57bfd54fd781788015a1ee
2026-12-01 17:44:55 UTC  APPLY  places=8 changed=3 page_sha256=8732ba4560563b661d16fbc2a2c06842f95745ed2b1205b842a088f81b6b2d99 answers_sha256=1b004ebcba38f0e1b1aa4d5018645f9a75d7c1911f6e48e7b8dbed1db42600dd unknown_commands=0
2026-12-01 17:44:55 UTC  DONE  all conditions hold
2026-12-01 18:05:25 UTC  DONE  all conditions hold
```
