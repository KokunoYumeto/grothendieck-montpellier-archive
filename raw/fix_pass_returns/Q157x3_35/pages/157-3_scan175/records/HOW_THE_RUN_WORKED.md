# How the run worked: Q157x3_35_157-3_175

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_35_157-3_175

Page: cote 157-3, scan 175. Written by tools/done.py from out/progress.log, 2026-12-03 18:26:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:22:05 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-03 18:23:20 UTC  CROP  P01 P01_c01.jpg scan_box=768,111,867,192 size=700x573
2026-12-03 18:23:20 UTC  CROP  P03 P03_c01.jpg scan_box=597,202,753,431 size=477x700
2026-12-03 18:23:20 UTC  CROP  P04 P04_c01.jpg scan_box=773,494,915,610 size=700x572
2026-12-03 18:23:20 UTC  CROP  P05 P05_c01.jpg scan_box=503,704,778,882 size=700x453
2026-12-03 18:23:20 UTC  CROP  P05 P05_c02.jpg scan_box=912,690,1060,879 size=548x700
2026-12-03 18:23:20 UTC  CROP  P08 P08_c01.jpg scan_box=236,1243,384,1320 size=700x364
2026-12-03 18:23:21 UTC  CROP  P09 P09_c01.jpg scan_box=236,1483,356,1556 size=700x426
2026-12-03 18:23:21 UTC  CROP  P09 P09_c02.jpg scan_box=702,1317,949,1398 size=700x230
2026-12-03 18:23:21 UTC  CROP  P10 P10_c01.jpg scan_box=1423,1682,1541,1756 size=700x439
2026-12-03 18:23:21 UTC  CROP  P13 P13_c01.jpg scan_box=660,2160,913,2281 size=700x335
2026-12-03 18:23:21 UTC  CROP  P14 P14_c01.jpg scan_box=1476,2237,1648,2325 size=700x358
2026-12-03 18:25:02 UTC  READINGS  places=9 letters=9 seen_sha256=b871f93becb797c6bf5b0dd616654ee33d4ec24202d6a559daeaf0d5a9e73ed6
2026-12-03 18:26:50 UTC  APPLY  places=9 changed=7 page_sha256=d4c69b3eca39ad49f9403bc41b09f8e2016819b56ed81c67b787dfd50e872634 answers_sha256=77dd8571ded90f41c98ba6e159113d5406f8acc7d0c818d6c8b64d8c2a8b114c unknown_commands=0
2026-12-03 18:26:50 UTC  DONE  all conditions hold
```
