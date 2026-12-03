# How the run worked: Q157x2_55_157-2_276

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_55_157-2_276

Page: cote 157-2, scan 276. Written by tools/done.py from out/progress.log, 2026-12-03 18:26:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:21:45 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=13
2026-12-03 18:22:27 UTC  CROP  P01 P01_c01.jpg scan_box=932,103,1061,181 size=700x423
2026-12-03 18:22:27 UTC  CROP  P04 P04_c01.jpg scan_box=606,270,727,345 size=700x434
2026-12-03 18:22:28 UTC  CROP  P06 P06_c01.jpg scan_box=662,868,992,968 size=700x212
2026-12-03 18:22:28 UTC  CROP  P07 P07_c01.jpg scan_box=323,1412,407,1485 size=700x608
2026-12-03 18:22:28 UTC  CROP  P08 P08_c01.jpg scan_box=817,1361,979,1413 size=700x225
2026-12-03 18:22:28 UTC  CROP  P09 P09_c01.jpg scan_box=259,1595,392,1666 size=700x374
2026-12-03 18:22:28 UTC  CROP  P10 P10_c01.jpg scan_box=389,1617,726,1760 size=700x297
2026-12-03 18:22:28 UTC  CROP  P11 P11_c01.jpg scan_box=1385,1588,1646,1673 size=700x228
2026-12-03 18:22:29 UTC  CROP  P12 P12_c01.jpg scan_box=528,1715,639,1803 size=700x555
2026-12-03 18:22:29 UTC  CROP  P13 P13_c01.jpg scan_box=810,1946,938,2073 size=700x695
2026-12-03 18:22:29 UTC  CROP  P13 P13_c02.jpg scan_box=876,2067,1021,2179 size=700x541
2026-12-03 18:23:38 UTC  READINGS  places=10 letters=10 seen_sha256=e248272571147d05d9b48e6b483e3f1c7411d1bbfeefa722c4eb1beb5867e475
2026-12-03 18:24:56 UTC  CROP  X01 X01_c01.jpg scan_box=585,1171,904,1262 size=700x200 on=G03
2026-12-03 18:24:56 UTC  CROP  X02 X02_c01.jpg scan_box=1037,590,1532,714 size=700x175 on=page.jpg
2026-12-03 18:26:25 UTC  APPLY  places=10 changed=9 page_sha256=e27cb2aecfbe5d5abf167a1251af70976d88d1c82f205892339bae6a7c2bee62 answers_sha256=114bfb20bfef212022c8d41073275527cd7558fe01456ccf9bdb13db648db0c4 unknown_commands=0
2026-12-03 18:26:25 UTC  DONE  all conditions hold
```
