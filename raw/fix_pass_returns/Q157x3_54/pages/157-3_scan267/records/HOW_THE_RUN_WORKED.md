# How the run worked: Q157x3_54_157-3_267

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_54_157-3_267

Page: cote 157-3, scan 267. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:24 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=15
2026-12-03 15:55:06 UTC  CROP  P01 P01_c01.jpg scan_box=496,107,598,197 size=700x618
2026-12-03 15:55:06 UTC  CROP  P02 P02_c01.jpg scan_box=250,246,349,344 size=700x693
2026-12-03 15:55:06 UTC  CROP  P03 P03_c01.jpg scan_box=462,230,624,338 size=700x467
2026-12-03 15:55:07 UTC  CROP  P04 P04_c01.jpg scan_box=1344,198,1542,306 size=700x382
2026-12-03 15:55:07 UTC  CROP  P05 P05_c01.jpg scan_box=469,341,751,460 size=700x295
2026-12-03 15:55:07 UTC  CROP  P06 P06_c01.jpg scan_box=771,462,865,547 size=700x633
2026-12-03 15:55:07 UTC  CROP  P11 P11_c01.jpg scan_box=1388,845,1663,967 size=700x311
2026-12-03 15:55:07 UTC  CROP  P12 P12_c01.jpg scan_box=528,1129,787,1254 size=700x338
2026-12-03 15:55:08 UTC  CROP  P12 P12_c02.jpg scan_box=925,1114,1168,1223 size=700x314
2026-12-03 15:55:08 UTC  CROP  P12 P12_c03.jpg scan_box=1303,1093,1542,1215 size=700x357
2026-12-03 15:55:08 UTC  CROP  P12 P12_c04.jpg scan_box=1307,1204,1547,1385 size=700x528
2026-12-03 15:55:08 UTC  CROP  P14 P14_c01.jpg scan_box=941,1445,1314,1537 size=700x173
2026-12-03 15:55:08 UTC  CROP  P15 P15_c01.jpg scan_box=930,1923,1106,2031 size=700x430
2026-12-03 15:57:05 UTC  READINGS  places=10 letters=10 seen_sha256=2a115ea0c240cf34865835df40d0d1bb48e734ae540d7084366ab3d10a3a1c40
2026-12-03 15:58:37 UTC  CROP  X01 X01_c01.jpg scan_box=1273,1807,1385,1907 size=700x625 on=G04
2026-12-03 16:00:03 UTC  APPLY  places=10 changed=9 page_sha256=74b1bb89a51daad7bdf75fb31ad967fb0d6d31a161df51a6d6c5c6b5875080e4 answers_sha256=069aec2f3d2cbce8aa8fb07659cfd784593e0388ac03704fb082cafc91ff00b8 unknown_commands=0
2026-12-03 16:00:03 UTC  DONE  all conditions hold
```
