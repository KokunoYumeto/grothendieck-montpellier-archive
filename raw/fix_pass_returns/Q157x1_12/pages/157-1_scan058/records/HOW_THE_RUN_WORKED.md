# How the run worked: Q157x1_12_157-1_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_12_157-1_058

Page: cote 157-1, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:50 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=25
2026-12-03 15:25:55 UTC  CROP  P01 P01_c01.jpg scan_box=262,36,345,105 size=700x582
2026-12-03 15:25:55 UTC  CROP  P02 P02_c01.jpg scan_box=606,46,714,120 size=700x480
2026-12-03 15:25:55 UTC  CROP  P04 P04_c01.jpg scan_box=1120,104,1621,194 size=700x126
2026-12-03 15:25:55 UTC  CROP  P05 P05_c01.jpg scan_box=1315,204,1372,272 size=587x700
2026-12-03 15:25:56 UTC  CROP  P06 P06_c01.jpg scan_box=653,281,741,352 size=700x565
2026-12-03 15:25:56 UTC  CROP  P08 P08_c01.jpg scan_box=752,380,938,446 size=700x248
2026-12-03 15:25:57 UTC  CROP  P09 P09_c01.jpg scan_box=687,442,849,535 size=700x402
2026-12-03 15:25:57 UTC  CROP  P09 P09_c02.jpg scan_box=862,427,1068,573 size=700x496
2026-12-03 15:25:57 UTC  CROP  P10 P10_c01.jpg scan_box=609,592,692,647 size=700x464
2026-12-03 15:25:57 UTC  CROP  P13 P13_c01.jpg scan_box=701,1059,774,1167 size=473x700
2026-12-03 15:25:58 UTC  CROP  P15 P15_c01.jpg scan_box=223,1240,514,1412 size=700x414 on=page.jpg
2026-12-03 15:25:58 UTC  CROP  P17 P17_c01.jpg scan_box=217,1486,360,1601 size=700x563
2026-12-03 15:25:58 UTC  CROP  P24 P24_c01.jpg scan_box=207,2065,602,2159 size=700x167
2026-12-03 15:25:59 UTC  CROP  P27 P27_c01.jpg scan_box=87,1284,267,1472 size=670x700 on=page.jpg
2026-12-03 15:25:59 UTC  CROP  P23 P23_c01.jpg scan_box=675,1896,805,2017 size=700x652
2026-12-03 15:27:01 UTC  READINGS  places=13 letters=13 seen_sha256=f7063dcaf811af871bf4cb9d2bcf23dc952b23f16b83adf193a2838f9eb19230
2026-12-03 15:28:25 UTC  CROP  P15 P15_c02.jpg scan_box=835,1244,1392,1339 size=700x119
2026-12-03 15:29:15 UTC  APPLY  places=13 changed=8 page_sha256=79b160615f7fecbd855ec67cb800bdb8032cfded37c00b1f0eeb5fd3b57e6ed8 answers_sha256=3927060a9694d838d28c6823d4fcc81bae3dc76c37c4197abd43f20a4e14b85b unknown_commands=0
2026-12-03 15:29:16 UTC  DONE  all conditions hold
```
