# How the run worked: Q138_02_138_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_02_138_012

Page: cote 138, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:54 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=23
2026-12-02 13:06:41 UTC  CROP  P01 P01_c01.jpg scan_box=1361,47,1579,135 size=700x283
2026-12-02 13:06:41 UTC  CROP  P04 P04_c01.jpg scan_box=1171,130,1409,216 size=700x253
2026-12-02 13:06:41 UTC  CROP  P04 P04_c02.jpg scan_box=1479,131,1666,248 size=700x438
2026-12-02 13:06:41 UTC  CROP  P07 P07_c01.jpg scan_box=484,424,780,525 size=700x239
2026-12-02 13:06:41 UTC  CROP  P07 P07_c02.jpg scan_box=789,423,1158,522 size=700x188
2026-12-02 13:06:42 UTC  CROP  P08 P08_c01.jpg scan_box=889,539,1048,657 size=700x519
2026-12-02 13:06:42 UTC  CROP  P09 P09_c01.jpg scan_box=1156,671,1614,749 size=700x119
2026-12-02 13:06:42 UTC  CROP  P10 P10_c01.jpg scan_box=519,789,754,869 size=700x238
2026-12-02 13:06:42 UTC  CROP  P16 P16_c01.jpg scan_box=279,1500,595,1601 size=700x224
2026-12-02 13:06:42 UTC  CROP  P17 P17_c01.jpg scan_box=1220,1470,1364,1585 size=700x559
2026-12-02 13:06:42 UTC  CROP  P18 P18_c01.jpg scan_box=1370,1506,1471,1558 size=700x360
2026-12-02 13:06:43 UTC  CROP  P20 P20_c01.jpg scan_box=773,1731,870,1804 size=700x527
2026-12-02 13:06:43 UTC  CROP  P21 P21_c01.jpg scan_box=909,1723,1178,1846 size=700x320
2026-12-02 13:06:43 UTC  CROP  P22 P22_c01.jpg scan_box=901,1851,1366,1924 size=700x110
2026-12-02 13:06:43 UTC  CROP  P23 P23_c01.jpg scan_box=699,2172,1073,2318 size=700x273
2026-12-02 13:06:43 UTC  CROP  P23 P23_c02.jpg scan_box=1078,2175,1231,2277 size=700x467
2026-12-02 13:06:44 UTC  CROP  X01 X01_c01.jpg scan_box=1135,774,1301,863 size=700x375 on=G02
2026-12-02 13:09:15 UTC  READINGS  places=14 letters=26 seen_sha256=9ab2c9f057a132c3571f57ffbe27b08095df30c9cfc2c72f8e8cf82e2af5645c
2026-12-02 13:11:36 UTC  CROP  P05 P05_c01.jpg scan_box=538,259,627,317 size=700x456
2026-12-02 13:11:36 UTC  CROP  P23 P23_c03.jpg scan_box=946,2196,1046,2313 size=598x700
2026-12-02 13:13:27 UTC  APPLY  places=14 changed=11 page_sha256=18f19070a107d2fe8ed1fbba3ebabd7a5ea4ee5db62e3ccce4bac1c9f38ebce1 answers_sha256=d6a6e3294c5d9fd56545343850e2d20156e7a99416c14f41bdcc5c0a148f8ccf unknown_commands=0
2026-12-02 13:13:27 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  DONE  all conditions hold
2026-12-02 13:29:00 UTC  DONE  all conditions hold
```
