# How the run worked: Q157x2_15_157-2_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_15_157-2_075

Page: cote 157-2, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:44 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-03 15:46:49 UTC  CROP  P01 P01_c01.jpg scan_box=524,115,761,221 size=700x313
2026-12-03 15:46:50 UTC  CROP  P02 P02_c01.jpg scan_box=1420,148,1622,222 size=700x256
2026-12-03 15:46:50 UTC  CROP  P03 P03_c01.jpg scan_box=667,274,747,357 size=675x700
2026-12-03 15:46:50 UTC  CROP  P03 P03_c02.jpg scan_box=655,471,745,536 size=700x506
2026-12-03 15:46:50 UTC  CROP  P06 P06_c01.jpg scan_box=917,1012,1073,1089 size=700x346
2026-12-03 15:46:51 UTC  CROP  P07 P07_c01.jpg scan_box=1221,996,1447,1092 size=700x297
2026-12-03 15:46:51 UTC  CROP  P09 P09_c01.jpg scan_box=1210,1094,1542,1234 size=700x295
2026-12-03 15:46:51 UTC  CROP  P10 P10_c01.jpg scan_box=226,1250,792,1430 size=700x223
2026-12-03 15:46:51 UTC  CROP  P12 P12_c01.jpg scan_box=1429,1882,1561,1985 size=700x546
2026-12-03 15:46:52 UTC  CROP  P13 P13_c01.jpg scan_box=249,2007,561,2079 size=700x162
2026-12-03 15:48:17 UTC  READINGS  places=9 letters=9 seen_sha256=761bb3ce69c56e62dd769fe99aec218d1d59196e0a1a8bd689a62608b9ab57e8
2026-12-03 15:50:23 UTC  CROP  X01 X01_c01.jpg scan_box=1008,1883,1349,1976 size=700x191 on=G05
2026-12-03 15:50:23 UTC  CROP  X02 X02_c01.jpg scan_box=250,1991,536,2077 size=700x210 on=G05
2026-12-03 15:52:50 UTC  APPLY  places=9 changed=9 page_sha256=48be74382d9fef9207e7732b307280888a4e21a7094991e1e8f8fddc38918f4b answers_sha256=44b061a54c02f8bc2c7d5856a3e5809f7d978fe00a76a3cd0ac84228e92bbd29 unknown_commands=0
2026-12-03 15:52:50 UTC  DONE  all conditions hold
```
