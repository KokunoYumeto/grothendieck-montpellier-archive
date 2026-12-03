# How the run worked: Q157x1_30_157-1_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_30_157-1_152

Page: cote 157-1, scan 152. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:59:45 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=12
2026-12-03 15:00:30 UTC  CROP  P01 P01_c01.jpg scan_box=355,35,875,188 size=700x206 on=page.jpg
2026-12-03 15:00:30 UTC  CROP  P01 P01_c02.jpg scan_box=831,39,1535,176 size=700x136 on=page.jpg
2026-12-03 15:00:30 UTC  CROP  P04 P04_c01.jpg scan_box=944,304,1035,383 size=700x608
2026-12-03 15:00:30 UTC  CROP  P06 P06_c01.jpg scan_box=442,394,571,460 size=700x358
2026-12-03 15:00:30 UTC  CROP  P09 P09_c01.jpg scan_box=1467,531,1589,618 size=700x499
2026-12-03 15:00:31 UTC  CROP  P11 P11_c01.jpg scan_box=657,753,817,852 size=700x433
2026-12-03 15:00:31 UTC  CROP  P11 P11_c02.jpg scan_box=1031,745,1297,837 size=700x242
2026-12-03 15:00:31 UTC  CROP  P12 P12_c01.jpg scan_box=694,858,1052,981 size=700x241
2026-12-03 15:00:31 UTC  CROP  P13 P13_c01.jpg scan_box=1364,949,1512,1022 size=700x345
2026-12-03 15:01:36 UTC  CROP  P01 P01_c03.jpg scan_box=1203,55,1423,140 size=700x270 on=page.jpg
2026-12-03 15:02:14 UTC  READINGS  places=7 letters=7 seen_sha256=29b1203dc4aa798c43b0263aa4d9af5b6c6f2e5eeb9497009cb85c8157c00eda
2026-12-03 15:03:17 UTC  CROP  P12 P12_c02.jpg scan_box=1463,830,1576,932 size=700x632
2026-12-03 15:04:32 UTC  APPLY  places=7 changed=5 page_sha256=dc438672824bbf9d243aa80fcd15fd05de91ee695c0c404006834545e8f2bda7 answers_sha256=75eb1f916a354a80fedfccff530c4ace5b1d472307aba95f430e3c4737bfad72 unknown_commands=0
2026-12-03 15:04:32 UTC  DONE  all conditions hold
```
