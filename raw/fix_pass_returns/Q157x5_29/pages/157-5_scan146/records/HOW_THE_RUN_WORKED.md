# How the run worked: Q157x5_29_157-5_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_29_157-5_146

Page: cote 157-5, scan 146. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:43 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=14
2026-12-03 15:36:35 UTC  CROP  P02 P02_c01.jpg scan_box=857,160,987,251 size=700x490
2026-12-03 15:36:35 UTC  CROP  P02 P02_c02.jpg scan_box=1419,131,1648,243 size=700x342
2026-12-03 15:36:36 UTC  CROP  P03 P03_c01.jpg scan_box=923,384,1189,486 size=700x268
2026-12-03 15:36:36 UTC  CROP  P04 P04_c01.jpg scan_box=989,480,1097,578 size=700x635
2026-12-03 15:36:37 UTC  CROP  P06 P06_c01.jpg scan_box=797,1064,903,1167 size=700x680
2026-12-03 15:36:37 UTC  CROP  P09 P09_c01.jpg scan_box=743,1402,989,1507 size=700x299
2026-12-03 15:36:38 UTC  CROP  P10 P10_c01.jpg scan_box=447,1584,662,1798 size=700x697
2026-12-03 15:36:39 UTC  CROP  P10 P10_c02.jpg scan_box=723,1690,820,1741 size=700x368 on=G03
2026-12-03 15:36:39 UTC  CROP  P11 P11_c01.jpg scan_box=521,1786,877,1882 size=700x189 on=G03
2026-12-03 15:36:40 UTC  CROP  P12 P12_c01.jpg scan_box=1366,1718,1668,1790 size=700x167 on=G03
2026-12-03 15:37:42 UTC  CROP  P02 P02_c03.jpg scan_box=423,173,575,279 size=700x488
2026-12-03 15:38:06 UTC  READINGS  places=8 letters=8 seen_sha256=e69671520cb08402dd0fff4b78a4a09afd38909ef82fc26d8b6e8703ec69a642
2026-12-03 15:40:06 UTC  CROP  P08 P08_c01.jpg scan_box=256,1445,541,1591 size=700x359
2026-12-03 15:40:49 UTC  APPLY  places=8 changed=6 page_sha256=b1624feb4fd6d042c0377a94104f81c78fd99c4c305ce7c7df0b247ed7cfb4cc answers_sha256=7ed36412c8759e6363df0acbb7bf383f4d51a4a2dbad92f31593a45caa5dc69e unknown_commands=0
2026-12-03 15:40:50 UTC  DONE  all conditions hold
2026-12-03 16:04:57 UTC  DONE  all conditions hold
```
