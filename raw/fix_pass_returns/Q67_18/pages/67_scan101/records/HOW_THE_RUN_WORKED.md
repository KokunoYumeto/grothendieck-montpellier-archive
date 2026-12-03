# How the run worked: Q67_18_67_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_18_67_101

Page: cote 67, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 09:51:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:19:12 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=25
2026-12-03 09:21:08 UTC  CROP  P02 P02_c01.jpg scan_box=1439,248,1620,350 size=700x394
2026-12-03 09:21:09 UTC  CROP  P03 P03_c01.jpg scan_box=1076,471,1221,591 size=700x579
2026-12-03 09:21:09 UTC  CROP  P04 P04_c01.jpg scan_box=1698,451,2031,544 size=700x195
2026-12-03 09:21:09 UTC  CROP  P05 P05_c01.jpg scan_box=628,980,854,1093 size=700x350
2026-12-03 09:21:09 UTC  CROP  P06 P06_c01.jpg scan_box=865,968,1181,1086 size=700x261
2026-12-03 09:21:09 UTC  CROP  P10 P10_c01.jpg scan_box=1756,1273,1901,1383 size=700x531
2026-12-03 09:21:09 UTC  CROP  P11 P11_c01.jpg scan_box=327,1598,570,1736 size=700x398
2026-12-03 09:21:10 UTC  CROP  P16 P16_c01.jpg scan_box=716,1898,1359,2019 size=700x132
2026-12-03 09:21:10 UTC  CROP  P16 P16_c02.jpg scan_box=1698,1884,2163,2105 size=700x333
2026-12-03 09:21:10 UTC  CROP  P17 P17_c01.jpg scan_box=1686,1981,1840,2095 size=700x518 on=G04
2026-12-03 09:21:10 UTC  CROP  P21 P21_c01.jpg scan_box=348,2521,841,2690 size=700x240
2026-12-03 09:21:10 UTC  CROP  P23 P23_c01.jpg scan_box=362,2634,641,2749 size=700x289
2026-12-03 09:21:10 UTC  CROP  P27 P27_c01.jpg scan_box=67,859,176,958 size=700x636 on=G03
2026-12-03 09:22:43 UTC  READINGS  places=12 letters=24 seen_sha256=ab59a14d5d397d70351c5a071a32785d527220946a4516eeea463fb8af6df4bd
2026-12-03 09:26:47 UTC  CROP  P04 P04_c02.jpg scan_box=1751,450,1842,557 size=595x700
2026-12-03 09:26:47 UTC  CROP  P11 P11_c02.jpg scan_box=764,1520,1047,1630 size=700x272
2026-12-03 09:26:47 UTC  CROP  P17 P17_c02.jpg scan_box=529,2068,670,2181 size=700x561
2026-12-03 09:26:47 UTC  CROP  X01 X01_c01.jpg scan_box=695,124,768,210 size=594x700 on=G01
2026-12-03 09:26:47 UTC  CROP  X02 X02_c01.jpg scan_box=1443,1631,1804,1758 size=700x246 on=G04
2026-12-03 09:26:48 UTC  CROP  X03 X03_c01.jpg scan_box=1106,1754,1515,1870 size=700x199 on=G04
2026-12-03 09:26:48 UTC  CROP  X04 X04_c01.jpg scan_box=1728,1718,1980,1854 size=700x378 on=G04
2026-12-03 09:26:48 UTC  CROP  X05 X05_c01.jpg scan_box=1578,2450,1744,2610 size=700x675 on=G05
2026-12-03 09:26:48 UTC  CROP  X06 X06_c01.jpg scan_box=1159,2607,1331,2705 size=700x399 on=G06
2026-12-03 09:42:46 UTC  CROP  X07 X07_c01.jpg scan_box=257,98,394,233 size=700x690 on=G01
2026-12-03 09:42:46 UTC  CROP  X08 X08_c01.jpg scan_box=984,1186,1186,1292 size=700x367 on=G03
2026-12-03 09:51:17 UTC  APPLY  places=12 changed=15 page_sha256=24697dc8f0231a27156e09c5d1fdf30e9094fd83efaa606bc6c730f6592c98c0 answers_sha256=3a6dfd49e5751632b1f0b6dd6d1e6613ed58501d82a84f8887ec20dd99e470b9 unknown_commands=0
2026-12-03 09:51:17 UTC  DONE  all conditions hold
2026-12-03 09:51:51 UTC  DONE  all conditions hold
```
