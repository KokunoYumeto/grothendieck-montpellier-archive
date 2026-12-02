# How the run worked: Q134x2_06_134-2_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_06_134-2_065

Page: cote 134-2, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 13:45:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:24 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=32
2026-12-02 13:13:50 UTC  CROP  P01 P01_c01.jpg scan_box=755,124,919,208 size=700x359 on=page.jpg
2026-12-02 13:13:50 UTC  CROP  P08 P08_c01.jpg scan_box=1020,588,1231,669 size=700x269
2026-12-02 13:13:50 UTC  CROP  P17 P17_c01.jpg scan_box=1132,1402,1213,1465 size=700x544
2026-12-02 13:13:50 UTC  CROP  P18 P18_c01.jpg scan_box=1172,1405,1237,1462 size=700x614
2026-12-02 13:13:50 UTC  CROP  P22 P22_c01.jpg scan_box=281,1508,421,1605 size=700x485
2026-12-02 13:13:50 UTC  CROP  P23 P23_c01.jpg scan_box=667,1535,745,1596 size=700x547
2026-12-02 13:13:50 UTC  CROP  P24 P24_c01.jpg scan_box=673,1533,745,1599 size=700x642
2026-12-02 13:14:22 UTC  READINGS  places=7 letters=14 seen_sha256=33c54f96d215cfc4f64bd0afb0f7b217ad1dccf04f2ede18d65e5a4dda8e6dae
2026-12-02 13:15:08 UTC  CROP  X01 X01_c01.jpg scan_box=982,672,1108,732 size=700x333 on=G03
2026-12-02 13:15:08 UTC  CROP  X02 X02_c01.jpg scan_box=1138,1333,1269,1401 size=700x363 on=G05
2026-12-02 13:16:37 UTC  APPLY  places=7 changed=3 page_sha256=6f54825a6a26d3a86e35f299fb0b89aaa7f8b2fcfc3bcc49080e9d95aa912548 answers_sha256=f3a9e12ccd4acd4cc4ecaa4402a03c4cc484e00612876027ed26762aea279556 unknown_commands=0
2026-12-02 13:16:37 UTC  DONE  all conditions hold
2026-12-02 13:45:18 UTC  DONE  all conditions hold
```
