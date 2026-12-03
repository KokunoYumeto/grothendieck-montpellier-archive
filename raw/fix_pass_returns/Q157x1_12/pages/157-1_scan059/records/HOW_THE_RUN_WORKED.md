# How the run worked: Q157x1_12_157-1_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_12_157-1_059

Page: cote 157-1, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| open | 8 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:17 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=12
2026-12-03 15:30:53 UTC  CROP  P02 P02_c01.jpg scan_box=591,148,1090,210 size=700x87
2026-12-03 15:30:53 UTC  CROP  P05 P05_c01.jpg scan_box=450,465,642,556 size=700x332
2026-12-03 15:30:53 UTC  CROP  P06 P06_c01.jpg scan_box=1290,615,1663,690 size=700x141
2026-12-03 15:30:53 UTC  CROP  P06 P06_c02.jpg scan_box=666,788,1135,925 size=700x204
2026-12-03 15:30:54 UTC  CROP  P07 P07_c01.jpg scan_box=1014,1333,1188,1427 size=700x378
2026-12-03 15:30:54 UTC  CROP  P09 P09_c01.jpg scan_box=902,1389,1577,1562 size=700x179
2026-12-03 15:30:54 UTC  CROP  P12 P12_c01.jpg scan_box=419,2127,794,2242 size=700x215
2026-12-03 15:30:54 UTC  CROP  P13 P13_c01.jpg scan_box=0,0,496,603 size=576x700 on=page.jpg
2026-12-03 15:30:54 UTC  CROP  P14 P14_c01.jpg scan_box=13,861,327,1065 size=700x455
2026-12-03 15:30:55 UTC  CROP  X01 X01_c01.jpg scan_box=499,1400,966,1537 size=700x205 on=G04
2026-12-03 15:33:09 UTC  READINGS  places=8 letters=8 seen_sha256=f0794202f98dc8038df2684b6802ceb36c6fd5405197b8f8a8e437dc5ae75317
2026-12-03 15:33:40 UTC  CROP  P08 P08_c01.jpg scan_box=510,1336,947,1539 size=700x325
2026-12-03 15:33:40 UTC  CROP  X02 X02_c01.jpg scan_box=560,399,917,558 size=700x312 on=G02
2026-12-03 15:39:13 UTC  APPLY  places=8 changed=7 page_sha256=74fe00107606cfb3bbf13272da2d267732414f969d56ea576541c233eaf4716e answers_sha256=864e164347058844386451f8ccd36d449ecbc8682f56401cbe6af929b700e247 unknown_commands=0
2026-12-03 15:39:14 UTC  DONE  all conditions hold
2026-12-03 15:58:42 UTC  APPLY  places=8 changed=7 page_sha256=74fe00107606cfb3bbf13272da2d267732414f969d56ea576541c233eaf4716e answers_sha256=9ecac9d223a5d18a0c726029c1f006f95fee1bf0e6a210bbd420e85cafc78efd unknown_commands=0
2026-12-03 15:58:42 UTC  DONE  all conditions hold
2026-12-03 16:01:19 UTC  DONE  all conditions hold
```
