# How the run worked: Q29_13_29_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_13_29_076

Page: cote 29, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:07 UTC.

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
| a letter | 5 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: X01 (none (G02 x0.89)).

## The log

```
2026-12-03 15:39:59 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-03 15:41:10 UTC  CROP  P01 P01_c01.jpg scan_box=267,350,624,536 size=700x365
2026-12-03 15:41:11 UTC  CROP  P02 P02_c01.jpg scan_box=1100,534,1345,644 size=700x314
2026-12-03 15:41:11 UTC  CROP  P03 P03_c01.jpg scan_box=292,618,760,704 size=700x129
2026-12-03 15:41:12 UTC  CROP  P04 P04_c01.jpg scan_box=815,660,1004,726 size=700x244
2026-12-03 15:41:13 UTC  CROP  P05 P05_c01.jpg scan_box=1257,660,1560,758 size=700x226
2026-12-03 15:41:14 UTC  CROP  P07 P07_c01.jpg scan_box=1029,870,1501,986 size=700x172
2026-12-03 15:41:14 UTC  CROP  P08 P08_c01.jpg scan_box=638,1022,724,1094 size=700x586
2026-12-03 15:41:15 UTC  CROP  P12 P12_c01.jpg scan_box=800,1922,1244,2008 size=700x136
2026-12-03 15:41:16 UTC  CROP  P13 P13_c01.jpg scan_box=1120,2029,1256,2099 size=700x360
2026-12-03 15:43:06 UTC  READINGS  places=9 letters=18 seen_sha256=731bdecdd34c2b0efd6b3996dc66e39113dd4b534c8a9dfb61dd3e38b30b7aab
2026-12-03 15:44:09 UTC  CROP  P09 P09_c01.jpg scan_box=323,1241,665,1362 size=700x248 on=G03
2026-12-03 15:44:10 UTC  CROP  P09 P09_c02.jpg scan_box=812,1231,1583,1460 size=700x208 on=page.jpg
2026-12-03 15:45:24 UTC  APPLY  places=9 changed=4 page_sha256=f20340e7a5884ec0a0488995e45412e44dc78601701de5b8bf88ce5165cb98af answers_sha256=f8ab51de36dbd256d63a8bf2b922dd53a383a83f3d5be54d7292d13b26df0569 unknown_commands=0
2026-12-03 15:45:24 UTC  DONE  all conditions hold
2026-12-03 15:49:07 UTC  DONE  all conditions hold
```
