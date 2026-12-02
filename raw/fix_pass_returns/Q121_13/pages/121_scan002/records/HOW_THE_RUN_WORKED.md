# How the run worked: Q121_13_121_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_13_121_002

Page: cote 121, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:27 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=11
2026-12-02 11:41:51 UTC  CROP  P01 P01_c01.jpg scan_box=279,1301,775,1713 size=700x581 on=page.jpg
2026-12-02 11:41:52 UTC  CROP  P03 P03_c01.jpg scan_box=617,1312,1071,1692 size=700x586
2026-12-02 11:41:52 UTC  CROP  P04 P04_c01.jpg scan_box=1394,1303,1709,1643 size=649x700 on=G01
2026-12-02 11:41:52 UTC  CROP  P04 P04_c02.jpg scan_box=1672,1324,1899,1614 size=548x700 on=G01
2026-12-02 11:41:52 UTC  CROP  P05 P05_c01.jpg scan_box=408,1797,744,1960 size=700x340
2026-12-02 11:41:53 UTC  CROP  P06 P06_c01.jpg scan_box=374,1956,426,2022 size=552x700
2026-12-02 11:41:53 UTC  CROP  P07 P07_c01.jpg scan_box=369,2007,719,2211 size=700x408
2026-12-02 11:41:53 UTC  CROP  P08 P08_c01.jpg scan_box=901,2027,1153,2214 size=700x519
2026-12-02 11:41:53 UTC  CROP  P09 P09_c01.jpg scan_box=346,2284,920,2487 size=700x248
2026-12-02 11:41:53 UTC  CROP  P10 P10_c01.jpg scan_box=1234,2236,1596,2337 size=700x195
2026-12-02 11:41:54 UTC  CROP  P11 P11_c01.jpg scan_box=1252,2378,1515,2472 size=700x250
2026-12-02 11:41:54 UTC  CROP  P12 P12_c01.jpg scan_box=1397,1861,1837,2073 size=700x337 on=G02
2026-12-02 11:43:08 UTC  CROP  P01 P01_c02.jpg scan_box=460,1301,775,1558 size=700x571 on=page.jpg
2026-12-02 11:43:08 UTC  CROP  P02 P02_c01.jpg scan_box=283,1584,505,1709 size=700x394 on=page.jpg
2026-12-02 11:43:09 UTC  CROP  P03 P03_c02.jpg scan_box=744,1642,979,1824 size=700x542 on=page.jpg
2026-12-02 11:43:10 UTC  CROP  P04 P04_c03.jpg scan_box=938,1576,1339,1829 size=700x442
2026-12-02 11:43:10 UTC  CROP  P05 P05_c02.jpg scan_box=203,1820,411,1913 size=700x313
2026-12-02 11:43:10 UTC  CROP  P07 P07_c02.jpg scan_box=165,2038,386,2116 size=700x247
2026-12-02 11:44:07 UTC  CROP  P12 P12_c02.jpg scan_box=44,2412,159,2523 size=700x676 on=page.jpg
2026-12-02 11:45:17 UTC  READINGS  places=12 letters=23 seen_sha256=920686f927d9382ace132a4054d8cb654de9f6efa8f0d51494d6b4add1142e56
2026-12-02 11:48:31 UTC  CROP  X01 X01_c01.jpg scan_box=460,1631,541,1706 size=700x648 on=G02
2026-12-02 11:48:31 UTC  CROP  X02 X02_c01.jpg scan_box=301,1478,532,1572 size=700x285 on=page.jpg
2026-12-02 11:52:19 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 11:54:37 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 11:55:00 UTC  APPLY  places=12 changed=13 page_sha256=8a9dcd9a0be3f5b31b876a689afde0efc9fd93a1b1af30a2d43f43e218e5ca8c answers_sha256=d40a683c1f93bb228ea2292f13eb27feb209ab70aa8a661a02e7793d929e84cb unknown_commands=0
2026-12-02 11:55:00 UTC  DONE  all conditions hold
2026-12-02 12:15:54 UTC  DONE  all conditions hold
```
