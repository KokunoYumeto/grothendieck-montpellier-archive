# How the run worked: Q157x1_27_157-1_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_27_157-1_137

Page: cote 157-1, scan 137. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:07 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-03 20:43:16 UTC  CROP  P01 P01_c01.jpg scan_box=307,40,914,380 size=700x392
2026-12-03 20:43:16 UTC  CROP  P01 P01_c02.jpg scan_box=165,351,852,834 size=700x492
2026-12-03 20:43:16 UTC  CROP  P02 P02_c01.jpg scan_box=1137,458,1392,714 size=697x700
2026-12-03 20:43:16 UTC  CROP  P04 P04_c01.jpg scan_box=110,932,570,1118 size=700x283
2026-12-03 20:43:16 UTC  CROP  P05 P05_c01.jpg scan_box=116,1094,1034,1449 size=700x271
2026-12-03 20:43:17 UTC  CROP  P05 P05_c02.jpg scan_box=797,1371,1607,1552 size=700x156
2026-12-03 20:43:17 UTC  CROP  P06 P06_c01.jpg scan_box=670,1555,1153,1773 size=700x316
2026-12-03 20:43:17 UTC  CROP  P07 P07_c01.jpg scan_box=151,1722,382,1885 size=700x494
2026-12-03 20:43:17 UTC  CROP  P08 P08_c01.jpg scan_box=267,1754,457,1906 size=700x560
2026-12-03 20:43:17 UTC  CROP  P09 P09_c01.jpg scan_box=541,1745,784,1844 size=700x285
2026-12-03 20:43:17 UTC  CROP  P12 P12_c01.jpg scan_box=873,1811,1133,1948 size=700x369
2026-12-03 20:43:17 UTC  CROP  P14 P14_c01.jpg scan_box=93,2079,415,2340 size=700x567
2026-12-03 20:43:17 UTC  CROP  P15 P15_c01.jpg scan_box=843,2020,1208,2187 size=700x320
2026-12-03 20:43:17 UTC  CROP  P15 P15_c02.jpg scan_box=1208,1993,1485,2105 size=700x283
2026-12-03 20:44:55 UTC  CROP  P01 P01_c03.jpg scan_box=400,378,602,628 size=566x700
2026-12-03 20:45:14 UTC  READINGS  places=11 letters=11 seen_sha256=773b26e5fb52f0e0847e4cfdadbf6e36f919a53cfaf1985b9874d9866024dc84
2026-12-03 20:45:20 UTC  CROP-REFUSED  P08 used=15 cap=15
2026-12-03 20:46:21 UTC  APPLY  places=11 changed=7 page_sha256=edada15de1de002674f845194ba1fd04260aec1369b3bc5053bb6263fe6b5db1 answers_sha256=ff939598efa7520febfeeb0f64ebcb7001bd06cf25863823d4ef4910481f0983 unknown_commands=0
2026-12-03 20:46:21 UTC  DONE  all conditions hold
2026-12-03 20:47:31 UTC  DONE  all conditions hold
```
