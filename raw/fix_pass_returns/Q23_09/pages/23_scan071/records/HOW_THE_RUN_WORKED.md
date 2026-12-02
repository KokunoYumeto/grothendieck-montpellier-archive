# How the run worked: Q23_09_23_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_09_23_071

Page: cote 23, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:24:11 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=9
2026-12-02 13:25:20 UTC  CROP  P01 P01_c01.jpg scan_box=311,316,452,424 size=700x536
2026-12-02 13:25:20 UTC  CROP  P01 P01_c02.jpg scan_box=407,322,559,423 size=700x465
2026-12-02 13:25:20 UTC  CROP  P03 P03_c01.jpg scan_box=1083,341,1172,406 size=700x511
2026-12-02 13:25:20 UTC  CROP  P05 P05_c01.jpg scan_box=309,443,390,505 size=700x536
2026-12-02 13:25:20 UTC  CROP  P06 P06_c01.jpg scan_box=595,404,700,482 size=700x520
2026-12-02 13:25:21 UTC  CROP  P07 P07_c01.jpg scan_box=812,382,939,442 size=700x331
2026-12-02 13:25:21 UTC  CROP  P08 P08_c01.jpg scan_box=1264,480,1469,560 size=700x273
2026-12-02 13:25:21 UTC  CROP  P09 P09_c01.jpg scan_box=1521,653,1679,756 size=700x456 on=page.jpg
2026-12-02 13:26:14 UTC  CROP  P09 P09_c02.jpg scan_box=1602,676,1675,733 size=700x547 on=page.jpg
2026-12-02 13:26:34 UTC  READINGS  places=7 letters=14 seen_sha256=73ec107224b8a0ba48b9dd8fccc3e0e3191b34600a679f4a824bfb7bf4bcd2a4
2026-12-02 13:28:16 UTC  APPLY  places=7 changed=2 page_sha256=4d310c7d0bb3f3690499779cebb016cadfb921a9ac8a965af22a8b173fc7d682 answers_sha256=565aca82ec3b5c1347dccb07595bece4d22d10825ea3abfa557af28ddbbd1f0b unknown_commands=0
2026-12-02 13:28:16 UTC  DONE  all conditions hold
2026-12-02 13:44:43 UTC  DONE  all conditions hold
```
