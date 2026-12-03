# How the run worked: Q157x5_86_157-5_431

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_86_157-5_431

Page: cote 157-5, scan 431. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 8 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:51 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=30
2026-12-03 15:19:04 UTC  CROP  P01 P01_c01.jpg scan_box=862,117,971,190 size=700x469
2026-12-03 15:19:04 UTC  CROP  P02 P02_c01.jpg scan_box=1459,95,1604,192 size=700x468
2026-12-03 15:19:04 UTC  CROP  P03 P03_c01.jpg scan_box=862,200,959,263 size=700x455
2026-12-03 15:19:04 UTC  CROP  P07 P07_c01.jpg scan_box=364,453,551,545 size=700x344
2026-12-03 15:19:05 UTC  CROP  P11 P11_c01.jpg scan_box=1275,771,1479,877 size=700x364
2026-12-03 15:19:05 UTC  CROP  P14 P14_c01.jpg scan_box=1301,1002,1434,1105 size=700x542
2026-12-03 15:19:05 UTC  CROP  P15 P15_c01.jpg scan_box=498,1217,656,1300 size=700x368
2026-12-03 15:19:05 UTC  CROP  P20 P20_c01.jpg scan_box=1452,1339,1580,1434 size=700x520
2026-12-03 15:19:05 UTC  CROP  P21 P21_c01.jpg scan_box=266,1523,520,1643 size=700x331
2026-12-03 15:19:06 UTC  CROP  P22 P22_c01.jpg scan_box=543,1476,1010,1582 size=700x159
2026-12-03 15:19:06 UTC  CROP  P23 P23_c01.jpg scan_box=1052,1510,1515,1604 size=700x142
2026-12-03 15:19:06 UTC  CROP  P25 P25_c01.jpg scan_box=648,1988,851,2078 size=700x310
2026-12-03 15:19:06 UTC  CROP  P26 P26_c01.jpg scan_box=329,2183,407,2238 size=700x494
2026-12-03 15:19:06 UTC  CROP  P27 P27_c01.jpg scan_box=403,2149,728,2234 size=700x183
2026-12-03 15:19:07 UTC  CROP  P28 P28_c01.jpg scan_box=248,2236,448,2332 size=700x336
2026-12-03 15:19:07 UTC  CROP  P31 P31_c01.jpg scan_box=3,1486,455,2101 size=514x700 on=page.jpg
2026-12-03 15:19:07 UTC  CROP  P32 P32_c01.jpg scan_box=1370,1616,1676,1824 size=700x476 on=G03
2026-12-03 15:19:07 UTC  CROP  P34 P34_c01.jpg scan_box=17,2212,384,2354 size=700x271 on=G04
2026-12-03 15:21:03 UTC  READINGS  places=18 letters=18 seen_sha256=247d0b891d33b2f3d1bc24b438a086e9ed9ed3d2e7cf28f82f368c06257a6139
2026-12-03 15:23:04 UTC  CROP  P27 P27_c02.jpg scan_box=760,2133,1006,2211 size=700x222
2026-12-03 15:23:04 UTC  CROP  P34 P34_c02.jpg scan_box=325,2005,858,2359 size=700x465 on=G04
2026-12-03 15:25:36 UTC  CROP  X01 X01_c01.jpg scan_box=395,1668,493,1760 size=700x657 on=G04
2026-12-03 15:27:22 UTC  APPLY  places=18 changed=13 page_sha256=1f304f7b8b2c4d2fbb47241d13615b112769c1442dd3beb5012c3fc8f0c6eb0a answers_sha256=7ba65fa00efb67b70452c1ac2112b42c91704879c85895f51e1a2876e0c2d503 unknown_commands=0
2026-12-03 15:27:22 UTC  DONE  all conditions hold
```
