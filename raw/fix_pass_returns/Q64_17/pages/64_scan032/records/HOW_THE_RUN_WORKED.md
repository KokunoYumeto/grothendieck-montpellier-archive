# How the run worked: Q64_17_64_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_17_64_032

Page: cote 64, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:26 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=9
2026-12-03 15:21:00 UTC  CROP  P01 P01_c01.jpg scan_box=760,389,1073,522 size=700x297
2026-12-03 15:21:00 UTC  CROP  P01 P01_c02.jpg scan_box=351,834,1259,1254 size=700x324 on=page.jpg
2026-12-03 15:21:01 UTC  CROP  P02 P02_c01.jpg scan_box=289,1419,573,1532 size=700x279 on=G02
2026-12-03 15:21:01 UTC  CROP  P03 P03_c01.jpg scan_box=1440,1614,1593,1716 size=700x467
2026-12-03 15:21:01 UTC  CROP  P04 P04_c01.jpg scan_box=1147,1698,1637,1810 size=700x160
2026-12-03 15:21:02 UTC  CROP  P05 P05_c01.jpg scan_box=823,1805,1015,1902 size=700x354
2026-12-03 15:21:02 UTC  CROP  P06 P06_c01.jpg scan_box=799,1897,1021,1997 size=700x315
2026-12-03 15:21:02 UTC  CROP  P08 P08_c01.jpg scan_box=815,2105,1037,2261 size=700x492
2026-12-03 15:21:02 UTC  CROP  P08 P08_c02.jpg scan_box=1309,2081,1662,2233 size=700x301
2026-12-03 15:21:02 UTC  CROP  P09 P09_c01.jpg scan_box=401,2301,579,2358 size=700x224
2026-12-03 15:21:03 UTC  CROP  P10 P10_c01.jpg scan_box=138,23,740,257 size=700x272 on=G01
2026-12-03 15:21:03 UTC  CROP  P11 P11_c01.jpg scan_box=1219,31,1668,236 size=700x320 on=G01
2026-12-03 15:22:28 UTC  CROP  P10 P10_c02.jpg scan_box=719,35,1208,225 size=700x272 on=G01
2026-12-03 15:23:34 UTC  READINGS  places=10 letters=20 seen_sha256=aec5bad87595f169fde204027e79155273bc4104091886543a31a815fa4074a7
2026-12-03 15:24:53 UTC  CROP  P10 P10_c03.jpg scan_box=199,252,348,340 size=700x413 on=G01
2026-12-03 15:24:53 UTC  CROP  P11 P11_c02.jpg scan_box=1389,174,1629,238 size=700x187 on=G01
2026-12-03 15:24:53 UTC  CROP  X01 X01_c01.jpg scan_box=813,2056,1007,2108 size=700x188 on=G03
2026-12-03 15:28:36 UTC  APPLY  places=10 changed=8 page_sha256=63cc7d26c82536815e41143447b1092bb00d0a75d3363aaa9dcbfdf200a75145 answers_sha256=14e72e8c37d6dccd47ea55f54796ccbab08a95160868632ea93084a535abb6f7 unknown_commands=0
2026-12-03 15:28:36 UTC  DONE  all conditions hold
```
