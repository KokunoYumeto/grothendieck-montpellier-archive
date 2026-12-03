# How the run worked: Q25_11_25_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_11_25_048

Page: cote 25, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 2 |

Changed without a close-up: X05 (none (G01 x1.00)), P04 (none (G02 x1.00)).

## The log

```
2026-12-03 15:42:50 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=17
2026-12-03 15:44:30 UTC  CROP  P01 P01_c01.jpg scan_box=11,3,305,115 size=700x267 on=page.jpg
2026-12-03 15:44:30 UTC  CROP  P06 P06_c01.jpg scan_box=1437,417,1677,473 size=700x163
2026-12-03 15:44:30 UTC  CROP  P10 P10_c01.jpg scan_box=929,1189,1029,1247 size=700x406
2026-12-03 15:44:30 UTC  CROP  P11 P11_c01.jpg scan_box=1448,1332,1539,1390 size=700x446
2026-12-03 15:44:31 UTC  CROP  P13 P13_c01.jpg scan_box=237,1824,518,1897 size=700x182
2026-12-03 15:44:31 UTC  CROP  P13 P13_c02.jpg scan_box=1262,1439,1663,1548 size=700x190
2026-12-03 15:44:31 UTC  CROP  P18 P18_c01.jpg scan_box=635,42,1055,93 size=700x85 on=G01
2026-12-03 15:44:31 UTC  CROP  P19 P19_c01.jpg scan_box=0,817,340,1299 size=494x700
2026-12-03 15:44:32 UTC  CROP  P20 P20_c01.jpg scan_box=129,1145,248,1543 size=209x700
2026-12-03 15:44:32 UTC  CROP  X01 X01_c01.jpg scan_box=1387,1968,1488,2048 size=700x554 on=G07
2026-12-03 15:45:56 UTC  READINGS  places=8 letters=8 seen_sha256=402579b006d7c4b85b9bc4eb6e47b5f0f019384e3dd9977886416972e213dd4b
2026-12-03 15:47:36 UTC  CROP  X02 X02_c01.jpg scan_box=1618,49,1683,145 size=474x700 on=page.jpg
2026-12-03 15:47:36 UTC  CROP  X03 X03_c01.jpg scan_box=477,1498,593,1553 size=700x332 on=G06
2026-12-03 15:49:34 UTC  APPLY  places=8 changed=13 page_sha256=b49933e2e8b525933dce70e0184bcc27089a6300388852e238a102d16a81aa00 answers_sha256=4d6a13c1a6d09f617fa5bd875f201f4b99d6f33a58185204fca6fd1fafe08de1 unknown_commands=0
2026-12-03 15:49:35 UTC  DONE  all conditions hold
```
