# How the run worked: FIXB04_70_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB04_70_037

Page: cote 70, scan 37. Written by tools/done.py from out/progress.log, 2026-12-01 15:49:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:07:10 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=0
2026-12-01 11:08:34 UTC  CROP  P01 P01_c01.jpg scan_box=47,39,662,220 size=700x206 on=page.jpg
2026-12-01 11:08:42 UTC  CROP  P01 P01_c02.jpg scan_box=654,55,1273,180 size=700x141 on=page.jpg
2026-12-01 11:08:44 UTC  CROP  P01 P01_c03.jpg scan_box=47,147,650,263 size=700x135 on=page.jpg
2026-12-01 11:08:45 UTC  CROP  P01 P01_c04.jpg scan_box=646,167,1077,287 size=700x195 on=page.jpg
2026-12-01 11:08:52 UTC  CROP  P01 P01_c05.jpg scan_box=1053,167,1640,295 size=700x153 on=page.jpg
2026-12-01 11:08:53 UTC  CROP  P01 P01_c06.jpg scan_box=838,259,1265,375 size=700x190 on=page.jpg
2026-12-01 11:08:55 UTC  CROP  P01 P01_c07.jpg scan_box=259,339,690,439 size=700x162 on=page.jpg
2026-12-01 11:08:56 UTC  CROP  P01 P01_c08.jpg scan_box=658,335,1042,463 size=700x233 on=page.jpg
2026-12-01 11:08:57 UTC  CROP  P01 P01_c09.jpg scan_box=1013,339,1449,463 size=700x199 on=page.jpg
2026-12-01 15:06:32 UTC  PLACES  places=6 pictures=1 his=0 placed_by_map=6
2026-12-01 15:07:32 UTC  CROP  P01 P01_c10.jpg scan_box=270,362,384,435 size=700x448
2026-12-01 15:07:33 UTC  CROP  P01 P01_c11.jpg scan_box=1004,379,1161,444 size=700x290
2026-12-01 15:07:36 UTC  CROP  P02 P02_c01.jpg scan_box=639,550,718,633 size=666x700
2026-12-01 15:07:37 UTC  CROP  P03 P03_c01.jpg scan_box=794,619,903,717 size=700x629
2026-12-01 15:07:39 UTC  CROP  P03 P03_c02.jpg scan_box=1242,574,1368,639 size=700x361
2026-12-01 15:07:42 UTC  CROP  P04 P04_c01.jpg scan_box=426,721,561,844 size=700x638
2026-12-01 15:07:44 UTC  CROP  P05 P05_c01.jpg scan_box=784,736,987,853 size=700x403
2026-12-01 15:07:46 UTC  CROP  P06 P06_c01.jpg scan_box=1125,767,1312,841 size=700x277
2026-12-01 15:08:10 UTC  CROP  P01 P01_c12.jpg scan_box=559,361,668,431 size=700x450
2026-12-01 15:08:11 UTC  CROP  P01 P01_c13.jpg scan_box=666,78,921,144 size=700x181
2026-12-01 15:08:12 UTC  CROP  P01 P01_c14.jpg scan_box=64,148,224,224 size=700x332
2026-12-01 15:08:27 UTC  READINGS  places=6 letters=9 seen_sha256=9238c3207d9bcb0e00e1b59e3fa05710ae5074d62d2595c5c2c4255db1328d4f
2026-12-01 15:09:07 UTC  APPLY  places=6 changed=1 page_sha256=6596fc18e94821261955284c8994f96e23ef1bd77afbd5a03d5d83ef2b94e2c1 answers_sha256=771acdd959c0ef19216012f4cb5cd0775f6a5a734164ddaba1969125486d4c38 unknown_commands=0
2026-12-01 15:09:25 UTC  DONE  all conditions hold
2026-12-01 15:49:19 UTC  DONE  all conditions hold
```
