# How the run worked: Q69_02_69_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_02_69_050

Page: cote 69, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:53 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=27
2026-12-02 08:33:25 UTC  CROP  P01 P01_c01.jpg scan_box=214,69,455,118 size=700x142
2026-12-02 08:33:25 UTC  CROP  P02 P02_c01.jpg scan_box=548,65,779,130 size=700x197
2026-12-02 08:33:25 UTC  CROP  P03 P03_c01.jpg scan_box=145,179,651,257 size=700x108
2026-12-02 08:33:25 UTC  CROP  P06 P06_c01.jpg scan_box=189,429,383,536 size=700x386
2026-12-02 08:33:25 UTC  CROP  P06 P06_c02.jpg scan_box=984,424,1130,529 size=700x503
2026-12-02 08:33:26 UTC  CROP  P09 P09_c01.jpg scan_box=217,724,850,800 size=700x84
2026-12-02 08:33:26 UTC  CROP  P09 P09_c02.jpg scan_box=294,791,672,856 size=700x120
2026-12-02 08:33:26 UTC  CROP  P12 P12_c01.jpg scan_box=629,957,1395,1067 size=700x101
2026-12-02 08:33:26 UTC  CROP  P13 P13_c01.jpg scan_box=693,1036,969,1084 size=700x122
2026-12-02 08:33:26 UTC  CROP  P14 P14_c01.jpg scan_box=1305,1012,1485,1089 size=700x299
2026-12-02 08:33:26 UTC  CROP  P16 P16_c01.jpg scan_box=795,1123,1038,1233 size=700x317
2026-12-02 08:33:27 UTC  CROP  P18 P18_c01.jpg scan_box=265,1241,592,1314 size=700x156
2026-12-02 08:33:27 UTC  CROP  P19 P19_c01.jpg scan_box=248,1319,768,1448 size=700x174
2026-12-02 08:33:27 UTC  CROP  P19 P19_c02.jpg scan_box=1017,1370,1503,1454 size=700x121
2026-12-02 08:33:27 UTC  CROP  P20 P20_c01.jpg scan_box=243,1498,371,1565 size=700x366 on=G05
2026-12-02 08:33:27 UTC  CROP  P21 P21_c01.jpg scan_box=220,1595,819,1733 size=700x161
2026-12-02 08:33:27 UTC  CROP  P21 P21_c02.jpg scan_box=840,1581,1320,1724 size=700x209
2026-12-02 08:33:27 UTC  CROP  P21 P21_c03.jpg scan_box=204,1774,673,2024 size=700x373 on=G06
2026-12-02 08:33:28 UTC  CROP  P21 P21_c04.jpg scan_box=991,1741,1509,1900 size=700x215
2026-12-02 08:33:28 UTC  CROP  P21 P21_c05.jpg scan_box=1036,1904,1496,2078 size=700x265 on=G06
2026-12-02 08:33:28 UTC  CROP  P22 P22_c01.jpg scan_box=934,2075,1204,2138 size=700x163
2026-12-02 08:33:28 UTC  CROP  P23 P23_c01.jpg scan_box=1299,2087,1395,2142 size=700x401
2026-12-02 08:33:28 UTC  CROP  P26 P26_c01.jpg scan_box=453,2099,775,2164 size=700x141
2026-12-02 08:34:51 UTC  CROP  P24 P24_c01.jpg scan_box=996,2157,1146,2213 size=700x261
2026-12-02 08:34:51 UTC  CROP  P25 P25_c01.jpg scan_box=1353,2153,1495,2212 size=700x291
2026-12-02 08:36:30 UTC  READINGS  places=19 letters=38 seen_sha256=6a0118e1acad8bfc854c704f73cb0bd2fe65f2213d90c7327401f3d2c8dcb2a6
2026-12-02 08:38:54 UTC  CROP  X01 X01_c01.jpg scan_box=478,68,522,116 size=642x700 on=G01
2026-12-02 08:38:54 UTC  CROP  X02 X02_c01.jpg scan_box=997,423,1138,523 size=700x496 on=G01
2026-12-02 08:38:54 UTC  CROP  X03 X03_c01.jpg scan_box=361,1094,679,1166 size=700x158 on=G03
2026-12-02 08:41:24 UTC  CROP  X04 X04_c01.jpg scan_box=1150,2157,1366,2213 size=700x181 on=G06
2026-12-02 08:43:33 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:43:56 UTC  APPLY  places=19 changed=16 page_sha256=fd804b7ee96fb73c989f1f968779ea772264ab3254428890c236b91a313b58e0 answers_sha256=3c2f6233ff0a4a334432bba4ed9b4f858a3ca18c5c2355064980652901562052 unknown_commands=0
2026-12-02 08:43:57 UTC  DONE  all conditions hold
2026-12-02 09:06:01 UTC  DONE  all conditions hold
2026-12-02 09:07:01 UTC  DONE  all conditions hold
```
