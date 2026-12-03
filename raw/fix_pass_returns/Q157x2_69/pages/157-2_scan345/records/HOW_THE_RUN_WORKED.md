# How the run worked: Q157x2_69_157-2_345

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_69_157-2_345

Page: cote 157-2, scan 345. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:18 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=33
2026-12-03 15:38:31 UTC  CROP  P01 P01_c01.jpg scan_box=663,61,1052,159 size=700x176
2026-12-03 15:38:31 UTC  CROP  P01 P01_c02.jpg scan_box=1244,58,1388,147 size=700x433
2026-12-03 15:38:31 UTC  CROP  P05 P05_c01.jpg scan_box=1445,428,1648,515 size=700x300
2026-12-03 15:38:31 UTC  CROP  P06 P06_c01.jpg scan_box=219,620,524,701 size=700x186
2026-12-03 15:38:32 UTC  CROP  P07 P07_c01.jpg scan_box=1433,613,1575,695 size=700x404
2026-12-03 15:38:32 UTC  CROP  P08 P08_c01.jpg scan_box=472,707,604,792 size=700x451
2026-12-03 15:38:32 UTC  CROP  P09 P09_c01.jpg scan_box=1011,732,1569,837 size=700x132
2026-12-03 15:38:34 UTC  CROP  P11 P11_c01.jpg scan_box=234,985,418,1076 size=700x346
2026-12-03 15:38:34 UTC  CROP  P14 P14_c01.jpg scan_box=929,1203,1009,1303 size=560x700
2026-12-03 15:38:35 UTC  CROP  P18 P18_c01.jpg scan_box=1453,1474,1637,1576 size=700x388
2026-12-03 15:38:35 UTC  CROP  P19 P19_c01.jpg scan_box=831,1577,1032,1631 size=700x188
2026-12-03 15:38:35 UTC  CROP  P21 P21_c01.jpg scan_box=1364,1626,1530,1697 size=700x299
2026-12-03 15:38:36 UTC  CROP  P23 P23_c01.jpg scan_box=1030,1708,1139,1781 size=700x469
2026-12-03 15:38:36 UTC  CROP  P25 P25_c01.jpg scan_box=1047,1766,1105,1851 size=478x700
2026-12-03 15:38:36 UTC  CROP  P26 P26_c01.jpg scan_box=1125,1760,1259,1835 size=700x392
2026-12-03 15:38:36 UTC  CROP  P29 P29_c01.jpg scan_box=578,1953,726,2033 size=700x378
2026-12-03 15:38:37 UTC  CROP  P30 P30_c01.jpg scan_box=1259,1950,1474,2033 size=700x270
2026-12-03 15:40:28 UTC  READINGS  places=16 letters=16 seen_sha256=83b4eab6c858e0b422770e6541ee37d53790f9b27df326ffc2c0ec068aacaa5c
2026-12-03 15:42:04 UTC  CROP  X01 X01_c01.jpg scan_box=1133,1490,1208,1555 size=700x607 on=G04
2026-12-03 15:42:04 UTC  CROP  X02 X02_c01.jpg scan_box=864,1958,951,2027 size=700x555 on=G05
2026-12-03 15:42:58 UTC  CROP  X03 X03_c01.jpg scan_box=156,2101,459,2210 size=700x252 on=G06
2026-12-03 15:44:00 UTC  APPLY  places=16 changed=15 page_sha256=1790ba0ca2c4bb0f1efb2e7b6b568a55c5727fec92c858386b033bc2815b2a10 answers_sha256=6d128044547ba38097d1a590b07d7070ef074472f5c8375e1b6f3ad529abcf6a unknown_commands=0
2026-12-03 15:44:00 UTC  DONE  all conditions hold
2026-12-03 15:59:44 UTC  DONE  all conditions hold
```
