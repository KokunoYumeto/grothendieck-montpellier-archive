# How the run worked: Q157x2_55_157-2_275

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_55_157-2_275

Page: cote 157-2, scan 275. Written by tools/done.py from out/progress.log, 2026-12-03 18:21:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:17:55 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=22
2026-12-03 18:18:46 UTC  CROP  P02 P02_c01.jpg scan_box=712,153,889,211 size=700x229
2026-12-03 18:18:46 UTC  CROP  P02 P02_c02.jpg scan_box=879,152,1008,210 size=700x315
2026-12-03 18:18:46 UTC  CROP  P03 P03_c01.jpg scan_box=721,266,786,318 size=700x560
2026-12-03 18:18:46 UTC  CROP  P06 P06_c01.jpg scan_box=221,621,315,746 size=526x700
2026-12-03 18:18:47 UTC  CROP  P09 P09_c01.jpg scan_box=319,902,739,1024 size=700x203
2026-12-03 18:18:47 UTC  CROP  P09 P09_c02.jpg scan_box=1072,896,1214,1054 size=629x700
2026-12-03 18:18:47 UTC  CROP  P13 P13_c01.jpg scan_box=317,1466,428,1548 size=700x517
2026-12-03 18:18:47 UTC  CROP  P15 P15_c01.jpg scan_box=980,1452,1196,1505 size=700x172
2026-12-03 18:18:47 UTC  CROP  P21 P21_c01.jpg scan_box=1105,2006,1187,2070 size=700x546
2026-12-03 18:18:47 UTC  CROP  P22 P22_c01.jpg scan_box=890,2239,999,2305 size=700x424
2026-12-03 18:18:48 UTC  CROP  P22 P22_c02.jpg scan_box=1085,2263,1209,2328 size=700x367
2026-12-03 18:18:48 UTC  CROP  P10 P10_c01.jpg scan_box=311,1063,723,1168 size=700x178
2026-12-03 18:18:48 UTC  CROP  P20 P20_c01.jpg scan_box=1416,1926,1599,1993 size=700x256
2026-12-03 18:19:40 UTC  READINGS  places=8 letters=8 seen_sha256=af9ee329290fe340794b106378ba2236e4ecf3639b67ff391a3fd14601e2e93d
2026-12-03 18:21:00 UTC  CROP  X01 X01_c01.jpg scan_box=1231,1850,1318,1908 size=700x467 on=G04
2026-12-03 18:21:00 UTC  CROP  X02 X02_c01.jpg scan_box=273,1887,429,1987 size=700x449 on=G04
2026-12-03 18:21:44 UTC  APPLY  places=8 changed=7 page_sha256=a816c4b95c1ece3fca0be924fe4f16d3fc0ca32f4b326fdc9ac8aec1b922456e answers_sha256=607364933e9f90a92f8028bddc21beb03d1ca21abb994492b131c0d044027a3d unknown_commands=0
2026-12-03 18:21:44 UTC  DONE  all conditions hold
```
