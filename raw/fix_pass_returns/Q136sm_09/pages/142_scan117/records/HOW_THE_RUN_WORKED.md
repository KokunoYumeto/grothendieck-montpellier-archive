# How the run worked: Q136sm_09_142_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q136sm_09_142_117

Page: cote 142, scan 117. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:59 UTC.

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
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:03 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=9
2026-12-02 15:58:43 UTC  CROP  P01 P01_c01.jpg scan_box=762,212,1100,297 size=700x176
2026-12-02 15:58:44 UTC  CROP  P04 P04_c01.jpg scan_box=321,517,454,592 size=700x395
2026-12-02 15:58:44 UTC  CROP  P09 P09_c01.jpg scan_box=1271,1207,1660,1300 size=700x167
2026-12-02 15:58:44 UTC  CROP  X01 X01_c01.jpg scan_box=677,1536,987,1705 size=700x382 on=G05
2026-12-02 15:58:44 UTC  CROP  X01 X01_c02.jpg scan_box=902,1531,1343,1693 size=700x257 on=G05
2026-12-02 15:58:44 UTC  CROP  P26 P26_c01.jpg scan_box=51,1921,236,2045 size=700x469 on=page.jpg
2026-12-02 15:58:44 UTC  CROP  P28 P28_c01.jpg scan_box=151,2047,255,2123 size=700x512
2026-12-02 15:58:45 UTC  CROP  P38 P38_c01.jpg scan_box=471,1710,594,1774 size=700x364 on=G05
2026-12-02 15:58:45 UTC  CROP  P42 P42_c01.jpg scan_box=462,1760,626,1841 size=700x346 on=G05
2026-12-02 15:59:49 UTC  CROP  X01 X01_c03.jpg scan_box=714,1566,834,1642 size=700x443 on=G05
2026-12-02 16:00:22 UTC  READINGS  places=7 letters=7 seen_sha256=7f697457415e031c09b1e5fc8051c993171768495b00820a4d3944f0c825b3c5
2026-12-02 16:01:34 UTC  CROP  P26 P26_c02.jpg scan_box=502,1926,573,1990 size=700x631
2026-12-02 16:02:59 UTC  APPLY  places=7 changed=4 page_sha256=04c3c542807f96f653a8ee9fd27e304cfb3fe22b7328c569c4fcf1632467dd2b answers_sha256=bcbb9ace083584d5ab4f0f714ce78c574c2fbba509d0cc09bcf06eaecc490f27 unknown_commands=0
2026-12-02 16:02:59 UTC  DONE  all conditions hold
```
