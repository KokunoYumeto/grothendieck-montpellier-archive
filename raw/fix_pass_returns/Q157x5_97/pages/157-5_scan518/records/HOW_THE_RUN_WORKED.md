# How the run worked: Q157x5_97_157-5_518

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_97_157-5_518

Page: cote 157-5, scan 518. Written by tools/done.py from out/progress.log, 2026-12-03 16:18:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:16 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=23
2026-12-03 16:01:24 UTC  CROP  P01 P01_c01.jpg scan_box=867,75,1082,188 size=700x368
2026-12-03 16:01:25 UTC  CROP  P05 P05_c01.jpg scan_box=752,727,908,804 size=700x346
2026-12-03 16:01:25 UTC  CROP  P06 P06_c01.jpg scan_box=261,941,644,1044 size=700x188
2026-12-03 16:01:25 UTC  CROP  P08 P08_c01.jpg scan_box=419,1207,603,1296 size=700x339
2026-12-03 16:01:25 UTC  CROP  P12 P12_c01.jpg scan_box=982,1437,1207,1520 size=700x258
2026-12-03 16:01:25 UTC  CROP  P13 P13_c01.jpg scan_box=1108,1469,1362,1569 size=700x276
2026-12-03 16:01:26 UTC  CROP  P13 P13_c02.jpg scan_box=1351,1466,1652,1578 size=700x260
2026-12-03 16:01:26 UTC  CROP  P14 P14_c01.jpg scan_box=1453,1613,1598,1719 size=700x512
2026-12-03 16:01:26 UTC  CROP  P16 P16_c01.jpg scan_box=675,1910,759,1993 size=700x692 on=G04
2026-12-03 16:01:26 UTC  CROP  P18 P18_c01.jpg scan_box=531,2019,710,2108 size=700x348
2026-12-03 16:01:26 UTC  CROP  P20 P20_c01.jpg scan_box=1052,1943,1529,2024 size=700x119 on=G04
2026-12-03 16:01:27 UTC  CROP  P22 P22_c01.jpg scan_box=1400,1979,1656,2059 size=700x219 on=G04
2026-12-03 16:01:27 UTC  CROP  P23 P23_c01.jpg scan_box=478,2205,842,2305 size=700x192
2026-12-03 16:01:27 UTC  CROP  X01 X01_c01.jpg scan_box=211,1495,363,1587 size=700x424 on=page.jpg
2026-12-03 16:03:53 UTC  READINGS  places=12 letters=12 seen_sha256=39173d66c63568ba64df865167cd9f93f8466da39bf59662e723a9f4b3448576
2026-12-03 16:06:51 UTC  CROP  P12 P12_c02.jpg scan_box=811,1525,1070,1613 size=700x238
2026-12-03 16:06:51 UTC  CROP  X01 X01_c02.jpg scan_box=1261,1921,1548,2013 size=700x224 on=G04
2026-12-03 16:09:21 UTC  APPLY  places=12 changed=10 page_sha256=0f397628ccbfe7f140b4caaaedf8686981c353e92e059aebf17e3431f1859e70 answers_sha256=3c70dc243b5e2aaefdbe2b2d296b727395c51c6300ece00ed5329a81c2072dc6 unknown_commands=0
2026-12-03 16:09:21 UTC  DONE  all conditions hold
2026-12-03 16:16:03 UTC  DONE  all conditions hold
2026-12-03 16:18:32 UTC  DONE  all conditions hold
```
