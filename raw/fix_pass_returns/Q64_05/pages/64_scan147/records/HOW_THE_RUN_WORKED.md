# How the run worked: Q64_05_64_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_05_64_147

Page: cote 64, scan 147. Written by tools/done.py from out/progress.log, 2026-12-03 08:22:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:17:14 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=15
2026-12-03 08:18:20 UTC  CROP  P01 P01_c01.jpg scan_box=405,464,570,604 size=700x594
2026-12-03 08:18:20 UTC  CROP  P01 P01_c02.jpg scan_box=788,475,926,551 size=700x386
2026-12-03 08:18:21 UTC  CROP  P02 P02_c01.jpg scan_box=371,627,488,706 size=700x473
2026-12-03 08:18:21 UTC  CROP  P03 P03_c01.jpg scan_box=1228,565,1405,680 size=700x455
2026-12-03 08:18:21 UTC  CROP  P04 P04_c01.jpg scan_box=669,722,919,809 size=700x244
2026-12-03 08:18:21 UTC  CROP  P06 P06_c01.jpg scan_box=810,935,1065,1069 size=700x368
2026-12-03 08:18:21 UTC  CROP  P07 P07_c01.jpg scan_box=884,1352,1358,1479 size=700x188
2026-12-03 08:18:21 UTC  CROP  P08 P08_c01.jpg scan_box=1172,1470,1496,1587 size=700x253
2026-12-03 08:18:21 UTC  CROP  P10 P10_c01.jpg scan_box=814,1777,1020,1876 size=700x336
2026-12-03 08:18:22 UTC  CROP  P10 P10_c02.jpg scan_box=1322,1733,1485,1825 size=700x395
2026-12-03 08:18:22 UTC  CROP  P12 P12_c01.jpg scan_box=1044,2017,1159,2096 size=700x481
2026-12-03 08:18:22 UTC  CROP  P14 P14_c01.jpg scan_box=223,2127,630,2262 size=700x232
2026-12-03 08:18:22 UTC  CROP  P15 P15_c01.jpg scan_box=404,2235,570,2335 size=700x422
2026-12-03 08:18:22 UTC  CROP  P15 P15_c02.jpg scan_box=1077,2201,1259,2313 size=700x431
2026-12-03 08:18:22 UTC  CROP  P16 P16_c01.jpg scan_box=1431,2142,1661,2314 size=700x523 on=G04
2026-12-03 08:18:22 UTC  CROP  P16 P16_c02.jpg scan_box=444,1169,821,1428 size=700x481 on=G02
2026-12-03 08:19:34 UTC  READINGS  places=13 letters=25 seen_sha256=f5bbbd99a46a7e63137ed2832111da0fef748adeb2c04c23d250e226e93c81cd
2026-12-03 08:20:38 UTC  CROP  P16 P16_c03.jpg scan_box=214,1280,275,1431 size=283x700 on=G02
2026-12-03 08:22:56 UTC  APPLY  places=13 changed=6 page_sha256=75746caa6c13383a7507abbc33e3d759d6ddc215f5e5bf06c3a18f7a9db102de answers_sha256=baf2bd4874fbd27afcca6301f7e7ec06652f21348f33f59f0289635805298d4b unknown_commands=0
2026-12-03 08:22:56 UTC  DONE  all conditions hold
```
