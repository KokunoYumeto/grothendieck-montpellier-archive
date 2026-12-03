# How the run worked: Q157x5_71_157-5_358

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_71_157-5_358

Page: cote 157-5, scan 358. Written by tools/done.py from out/progress.log, 2026-12-03 18:27:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: P11 (none (G02 x0.67)), P28 (none (G03 x0.62)).

## The log

```
2026-12-03 18:21:46 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=29
2026-12-03 18:22:59 UTC  CROP  P02 P02_c01.jpg scan_box=1520,82,1673,174 size=700x421
2026-12-03 18:23:00 UTC  CROP  P03 P03_c01.jpg scan_box=264,189,439,303 size=700x456
2026-12-03 18:23:00 UTC  CROP  P06 P06_c01.jpg scan_box=1121,237,1635,346 size=700x148
2026-12-03 18:23:00 UTC  CROP  P06 P06_c02.jpg scan_box=571,338,1029,443 size=700x160
2026-12-03 18:23:00 UTC  CROP  P09 P09_c01.jpg scan_box=688,940,878,1032 size=700x339
2026-12-03 18:23:00 UTC  CROP  P10 P10_c01.jpg scan_box=1100,904,1257,1015 size=700x495
2026-12-03 18:23:01 UTC  CROP  P18 P18_c01.jpg scan_box=965,1481,1076,1584 size=700x650 on=G03
2026-12-03 18:23:01 UTC  CROP  P27 P27_c01.jpg scan_box=1409,2092,1595,2206 size=700x429 on=G03
2026-12-03 18:23:01 UTC  CROP  P21 P21_c01.jpg scan_box=984,1667,1508,1820 size=700x204
2026-12-03 18:23:01 UTC  CROP  P29 P29_c01.jpg scan_box=947,2236,1071,2341 size=700x593
2026-12-03 18:24:03 UTC  CROP  P06 P06_c03.jpg scan_box=1003,332,1667,431 size=700x104
2026-12-03 18:24:30 UTC  READINGS  places=9 letters=9 seen_sha256=14b7790f5f29995781b989cd7a02572a3ed26a16c1b85ddd4313e2f08c114683
2026-12-03 18:25:42 UTC  CROP  X01 X01_c01.jpg scan_box=221,398,604,465 size=700x122 on=G01
2026-12-03 18:27:53 UTC  APPLY  places=9 changed=7 page_sha256=7049820e20d3e9b6b7fc8092cf80a4221fa39b38528da1038fb10be4f465467d answers_sha256=c3c190c41ce023b9cf38c1d8dcaab61a849f6746a5d149e01fa52f55cded0a0c unknown_commands=0
2026-12-03 18:27:53 UTC  DONE  all conditions hold
```
