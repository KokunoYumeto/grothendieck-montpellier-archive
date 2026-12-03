# How the run worked: Q157x4_34_157-4_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_34_157-4_170

Page: cote 157-4, scan 170. Written by tools/done.py from out/progress.log, 2026-12-03 17:22:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:18:29 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=13
2026-12-03 17:19:29 UTC  CROP  P01 P01_c01.jpg scan_box=291,55,364,122 size=700x642
2026-12-03 17:19:29 UTC  CROP  P02 P02_c01.jpg scan_box=423,207,1120,293 size=700x86
2026-12-03 17:19:29 UTC  CROP  P03 P03_c01.jpg scan_box=982,266,1074,350 size=700x639
2026-12-03 17:19:29 UTC  CROP  P03 P03_c02.jpg scan_box=1062,276,1235,373 size=700x392
2026-12-03 17:19:30 UTC  CROP  P04 P04_c01.jpg scan_box=355,473,440,537 size=700x527
2026-12-03 17:19:30 UTC  CROP  P09 P09_c01.jpg scan_box=822,817,981,902 size=700x374
2026-12-03 17:19:30 UTC  CROP  P09 P09_c02.jpg scan_box=990,803,1187,912 size=700x387
2026-12-03 17:19:30 UTC  CROP  P10 P10_c01.jpg scan_box=1127,1415,1187,1498 size=506x700
2026-12-03 17:19:30 UTC  CROP  P13 P13_c01.jpg scan_box=817,2062,978,2128 size=700x287
2026-12-03 17:20:37 UTC  READINGS  places=7 letters=7 seen_sha256=e86f791df774a522842a6e90eb2389d2c59e8cbec1cfb977fb5834d6027d9952
2026-12-03 17:21:37 UTC  CROP  X01 X01_c01.jpg scan_box=744,724,810,832 size=428x700 on=G02
2026-12-03 17:21:37 UTC  CROP  X02 X02_c01.jpg scan_box=807,746,991,838 size=700x350 on=G02
2026-12-03 17:22:14 UTC  APPLY  places=7 changed=6 page_sha256=5c09bb0b16b4d4d00f2b6483b5d02eea2c19a9cf9475e991b5c2f097b28b1745 answers_sha256=e12a4ff4f6a344cce03ff3d6cc494509e1d2d44115df69faafcb866f8bf10707 unknown_commands=0
2026-12-03 17:22:15 UTC  DONE  all conditions hold
```
