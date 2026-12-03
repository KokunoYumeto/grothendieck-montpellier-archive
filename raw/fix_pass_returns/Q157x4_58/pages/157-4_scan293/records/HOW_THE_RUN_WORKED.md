# How the run worked: Q157x4_58_157-4_293

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_58_157-4_293

Page: cote 157-4, scan 293. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:12:02 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-03 16:12:49 UTC  CROP  P01 P01_c01.jpg scan_box=212,74,326,208 size=596x700
2026-12-03 16:12:49 UTC  CROP  P02 P02_c01.jpg scan_box=514,236,612,303 size=700x479
2026-12-03 16:12:50 UTC  CROP  P04 P04_c01.jpg scan_box=1255,295,1358,363 size=700x462
2026-12-03 16:12:50 UTC  CROP  P05 P05_c01.jpg scan_box=250,611,685,742 size=700x211
2026-12-03 16:12:50 UTC  CROP  P05 P05_c02.jpg scan_box=720,568,1158,720 size=700x243
2026-12-03 16:12:50 UTC  CROP  P07 P07_c01.jpg scan_box=448,1197,785,1299 size=700x212
2026-12-03 16:12:50 UTC  CROP  P08 P08_c01.jpg scan_box=388,1641,495,1724 size=700x543
2026-12-03 16:12:51 UTC  CROP  P11 P11_c01.jpg scan_box=775,1984,856,2045 size=700x527
2026-12-03 16:12:51 UTC  CROP  P13 P13_c01.jpg scan_box=14,14,336,620 size=372x700 on=G01
2026-12-03 16:13:54 UTC  CROP  P13 P13_c02.jpg scan_box=162,18,297,137 size=700x617 on=G01
2026-12-03 16:14:45 UTC  READINGS  places=8 letters=8 seen_sha256=6bd23418372ddb645f00cae3e8b6fa4edd6b4efdc03daebd87e52841e40e6045
2026-12-03 16:16:40 UTC  CROP  P13 P13_c03.jpg scan_box=18,163,177,458 size=377x700 on=G01
2026-12-03 16:16:40 UTC  CROP  X01 X01_c01.jpg scan_box=1504,764,1639,848 size=700x436 on=G02
2026-12-03 16:20:15 UTC  CROP  X02 X02_c01.jpg scan_box=444,941,636,1059 size=700x430 on=G02
2026-12-03 16:21:51 UTC  APPLY  places=8 changed=7 page_sha256=8887ed5d31934ebfcc5638076941dfa29a4dbde5f4970c5a43fa7ed5a136bfe1 answers_sha256=45e2fef126493ab0d49fe5b5ad81521a47ba9bbb2ccca7deec1b982426fef6e8 unknown_commands=0
2026-12-03 16:21:51 UTC  DONE  all conditions hold
2026-12-03 16:29:30 UTC  DONE  all conditions hold
```
