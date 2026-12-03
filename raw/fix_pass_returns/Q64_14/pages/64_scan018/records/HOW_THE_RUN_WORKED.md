# How the run worked: Q64_14_64_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_14_64_018

Page: cote 64, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:30 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=23
2026-12-03 15:25:11 UTC  CROP  P04 P04_c01.jpg scan_box=732,218,974,275 size=700x165
2026-12-03 15:25:12 UTC  CROP  P08 P08_c01.jpg scan_box=417,404,489,464 size=700x583
2026-12-03 15:25:12 UTC  CROP  P13 P13_c01.jpg scan_box=261,708,391,772 size=700x345
2026-12-03 15:25:12 UTC  CROP  P14 P14_c01.jpg scan_box=574,673,945,749 size=700x143
2026-12-03 15:25:13 UTC  CROP  P15 P15_c01.jpg scan_box=325,866,614,967 size=700x245
2026-12-03 15:25:13 UTC  CROP  P17 P17_c01.jpg scan_box=901,1103,986,1164 size=700x502
2026-12-03 15:25:13 UTC  CROP  P18 P18_c01.jpg scan_box=614,1217,850,1295 size=700x231
2026-12-03 15:25:14 UTC  CROP  P19 P19_c01.jpg scan_box=245,1435,761,1512 size=700x104
2026-12-03 15:25:14 UTC  CROP  P20 P20_c01.jpg scan_box=1283,1377,1599,1449 size=700x159
2026-12-03 15:25:14 UTC  CROP  P21 P21_c01.jpg scan_box=493,1650,807,1719 size=700x154 on=G05
2026-12-03 15:25:15 UTC  CROP  P22 P22_c01.jpg scan_box=708,1779,1001,1923 size=700x344
2026-12-03 15:25:15 UTC  CROP  P24 P24_c01.jpg scan_box=185,1613,360,1773 size=700x640
2026-12-03 15:26:05 UTC  CROP  P23 P23_c01.jpg scan_box=570,1958,1065,2154 size=700x277 on=page.jpg
2026-12-03 15:26:06 UTC  CROP  P24 P24_c02.jpg scan_box=335,1308,682,1715 size=597x700 on=page.jpg
2026-12-03 15:26:06 UTC  CROP  X01 X01_c01.jpg scan_box=754,268,905,321 size=700x246 on=G01
2026-12-03 15:26:07 UTC  CROP  X02 X02_c01.jpg scan_box=347,133,440,218 size=700x640 on=G01
2026-12-03 15:27:00 UTC  READINGS  places=13 letters=25 seen_sha256=47d61523c9f228c407c875f7590e2852a658e53a5a44acd930abb1766e69f8a7
2026-12-03 15:28:56 UTC  APPLY  places=13 changed=5 page_sha256=67e118e64c2579d50f2884bd336947553cb54638c94696bfa66023080d41712b answers_sha256=a6993c0623a96ccf7148010f130d2b79ae423b3788833b2d1fc1fc46ba81c1dd unknown_commands=0
2026-12-03 15:28:56 UTC  DONE  all conditions hold
```
