# How the run worked: Q41_01_41_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_01_41_005

Page: cote 41, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:27:37 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=31
2026-12-02 08:27:58 UTC  CROP  P01 P01_c01.jpg scan_box=330,47,1107,138 size=700x82
2026-12-02 08:27:58 UTC  CROP  P02 P02_c01.jpg scan_box=1123,149,1185,202 size=700x598
2026-12-02 08:27:59 UTC  CROP  P03 P03_c01.jpg scan_box=1357,146,1604,214 size=700x193
2026-12-02 08:27:59 UTC  CROP  P04 P04_c01.jpg scan_box=992,224,1089,282 size=700x419
2026-12-02 08:28:00 UTC  CROP  P07 P07_c01.jpg scan_box=955,301,1168,355 size=700x177
2026-12-02 08:28:00 UTC  CROP  P08 P08_c01.jpg scan_box=442,395,544,454 size=700x405
2026-12-02 08:28:00 UTC  CROP  P10 P10_c01.jpg scan_box=995,382,1088,451 size=700x519
2026-12-02 08:28:01 UTC  CROP  P12 P12_c01.jpg scan_box=663,471,776,543 size=700x446
2026-12-02 08:28:01 UTC  CROP  P13 P13_c01.jpg scan_box=546,482,583,536 size=480x700
2026-12-02 08:28:01 UTC  CROP  P14 P14_c01.jpg scan_box=1045,467,1332,535 size=700x166
2026-12-02 08:28:02 UTC  CROP  P15 P15_c01.jpg scan_box=585,550,925,620 size=700x144
2026-12-02 08:28:02 UTC  CROP  P16 P16_c01.jpg scan_box=1179,540,1414,602 size=700x185
2026-12-02 08:28:03 UTC  CROP  P17 P17_c01.jpg scan_box=399,627,1167,702 size=700x68
2026-12-02 08:28:03 UTC  CROP  P18 P18_c01.jpg scan_box=409,895,851,961 size=700x105
2026-12-02 08:28:03 UTC  CROP  P19 P19_c01.jpg scan_box=1400,891,1653,975 size=700x232
2026-12-02 08:28:04 UTC  CROP  P21 P21_c01.jpg scan_box=777,1103,1065,1195 size=700x224
2026-12-02 08:28:04 UTC  CROP  P22 P22_c01.jpg scan_box=1068,1067,1380,1141 size=700x166
2026-12-02 08:28:05 UTC  CROP  P23 P23_c01.jpg scan_box=1142,1118,1470,1168 size=700x107
2026-12-02 08:28:05 UTC  CROP  P24 P24_c01.jpg scan_box=811,1207,939,1277 size=700x383
2026-12-02 08:28:05 UTC  CROP  P25 P25_c01.jpg scan_box=1344,1413,1475,1471 size=700x310
2026-12-02 08:28:06 UTC  CROP  P27 P27_c01.jpg scan_box=1164,1336,1651,1441 size=700x151
2026-12-02 08:28:06 UTC  CROP  P28 P28_c01.jpg scan_box=422,1578,589,1657 size=700x331
2026-12-02 08:28:07 UTC  CROP  P30 P30_c01.jpg scan_box=1455,1756,1608,1850 size=700x430
2026-12-02 08:28:07 UTC  CROP  P31 P31_c01.jpg scan_box=783,1932,887,1995 size=700x424
2026-12-02 08:28:07 UTC  CROP  P32 P32_c01.jpg scan_box=68,1611,402,1858 size=700x518
2026-12-02 08:29:11 UTC  CROP  P13 P13_c02.jpg scan_box=774,468,879,525 size=700x380
2026-12-02 08:29:11 UTC  CROP  P27 P27_c02.jpg scan_box=1145,1305,1678,1458 size=700x201 on=page.jpg
2026-12-02 08:30:05 UTC  READINGS  places=26 letters=51 seen_sha256=f81356c59de0371efb8eab377c6d4dd7e6b5ce2284dbbf2242da8884b4c548e1
2026-12-02 08:31:14 UTC  CROP  X01 X01_c01.jpg scan_box=734,1774,830,1839 size=700x474 on=G04
2026-12-02 08:32:32 UTC  APPLY  places=26 changed=7 page_sha256=32b02b2cb1b306a8ad8612d158031a57116dd157ac0eab46c6482ad36813972d answers_sha256=e3f9c57e883c1e9d52cbce97aecc61301338ee4362d8fd04feabb818862caed7 unknown_commands=0
2026-12-02 08:32:32 UTC  DONE  all conditions hold
2026-12-02 09:03:55 UTC  DONE  all conditions hold
```
