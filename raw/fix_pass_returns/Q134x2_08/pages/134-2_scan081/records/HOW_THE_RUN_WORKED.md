# How the run worked: Q134x2_08_134-2_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_08_134-2_081

Page: cote 134-2, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P19 (none (G06 x1.00)).

## The log

```
2026-12-03 08:10:10 UTC  PLACES  places=10 pictures=9 his=0 placed_by_map=36
2026-12-03 08:10:49 UTC  CROP  P02 P02_c01.jpg scan_box=1087,142,1202,200 size=700x353
2026-12-03 08:10:50 UTC  CROP  P06 P06_c01.jpg scan_box=201,293,499,360 size=700x157
2026-12-03 08:10:50 UTC  CROP  P07 P07_c01.jpg scan_box=969,288,1118,362 size=700x348
2026-12-03 08:10:50 UTC  CROP  P09 P09_c01.jpg scan_box=478,459,568,519 size=700x467
2026-12-03 08:10:50 UTC  CROP  P11 P11_c01.jpg scan_box=853,574,948,631 size=700x420
2026-12-03 08:10:50 UTC  CROP  P13 P13_c01.jpg scan_box=1360,577,1639,631 size=700x135
2026-12-03 08:10:51 UTC  CROP  P14 P14_c01.jpg scan_box=298,726,385,784 size=700x467
2026-12-03 08:10:51 UTC  CROP  P27 P27_c01.jpg scan_box=281,1759,347,1813 size=700x573
2026-12-03 08:10:51 UTC  CROP  P31 P31_c01.jpg scan_box=1414,1913,1604,1995 size=700x302
2026-12-03 08:10:51 UTC  CROP  P34 P34_c01.jpg scan_box=775,2123,888,2187 size=700x396
2026-12-03 08:11:43 UTC  READINGS  places=10 letters=10 seen_sha256=185b8691f88d912e59f38e192622b529ecf48727460d799a8efa46e4c39ef923
2026-12-03 08:13:23 UTC  CROP  P13 P13_c02.jpg scan_box=1528,576,1683,631 size=700x248
2026-12-03 08:13:23 UTC  CROP  P34 P34_c02.jpg scan_box=725,94,797,149 size=700x535 on=G01
2026-12-03 08:20:40 UTC  APPLY  places=10 changed=11 page_sha256=2863b14663d3df289ded1906096469d8e06c2897140db2cc9512db100b177f27 answers_sha256=51255a93b0b63f3ec9477926d7d22c14405f7bd9347989ff27d91a280e413cc7 unknown_commands=0
2026-12-03 08:20:40 UTC  DONE  all conditions hold
2026-12-03 08:28:31 UTC  DONE  all conditions hold
```
