# How the run worked: Q157x2_26_157-2_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_26_157-2_130

Page: cote 157-2, scan 130. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:59 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=20
2026-12-03 15:50:10 UTC  CROP  P01 P01_c01.jpg scan_box=1481,149,1588,233 size=700x550
2026-12-03 15:50:10 UTC  CROP  P02 P02_c01.jpg scan_box=654,260,770,329 size=700x416
2026-12-03 15:50:11 UTC  CROP  P03 P03_c01.jpg scan_box=1318,221,1456,310 size=700x451
2026-12-03 15:50:12 UTC  CROP  P04 P04_c01.jpg scan_box=264,332,491,428 size=700x296
2026-12-03 15:50:12 UTC  CROP  P05 P05_c01.jpg scan_box=154,537,678,974 size=700x584
2026-12-03 15:50:13 UTC  CROP  P05 P05_c02.jpg scan_box=510,596,1098,1032 size=700x519
2026-12-03 15:50:13 UTC  CROP  P05 P05_c03.jpg scan_box=895,544,1493,1027 size=700x565
2026-12-03 15:50:14 UTC  CROP  P08 P08_c01.jpg scan_box=855,1092,1400,1195 size=700x132
2026-12-03 15:50:14 UTC  CROP  P09 P09_c01.jpg scan_box=772,1176,1105,1275 size=700x208
2026-12-03 15:50:15 UTC  CROP  P15 P15_c01.jpg scan_box=1212,1788,1439,1886 size=700x302
2026-12-03 15:50:15 UTC  CROP  P16 P16_c01.jpg scan_box=694,1937,939,2024 size=700x249
2026-12-03 15:50:16 UTC  CROP  P17 P17_c01.jpg scan_box=1395,1978,1666,2071 size=700x240
2026-12-03 15:50:17 UTC  CROP  P18 P18_c01.jpg scan_box=233,2064,633,2139 size=700x131
2026-12-03 15:50:17 UTC  CROP  P19 P19_c01.jpg scan_box=705,2153,1195,2233 size=700x114
2026-12-03 15:50:18 UTC  CROP  P20 P20_c01.jpg scan_box=621,2221,1082,2320 size=700x150
2026-12-03 15:50:18 UTC  CROP  P21 P21_c01.jpg scan_box=7,151,462,621 size=678x700
2026-12-03 15:50:19 UTC  CROP  P22 P22_c01.jpg scan_box=0,720,375,1179 size=572x700
2026-12-03 15:52:05 UTC  CROP  P18 P18_c02.jpg scan_box=307,2107,694,2182 size=700x136
2026-12-03 15:53:33 UTC  READINGS  places=15 letters=15 seen_sha256=c7aeffccd82743128ceee38f257790303d61b0cdf89f09b611db31dcc5acddf2
2026-12-03 15:57:30 UTC  APPLY  places=15 changed=10 page_sha256=098fe93f8c4c63b1e9b703d7375c5a361eb6fb924145bc1eabe73d20cd24fc31 answers_sha256=daccf347cb91f072f28c929a3ff6506cadc291d87129f384f7c15a240e6f2b87 unknown_commands=0
2026-12-03 15:57:30 UTC  DONE  all conditions hold
```
