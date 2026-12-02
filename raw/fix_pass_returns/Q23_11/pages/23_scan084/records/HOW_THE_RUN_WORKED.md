# How the run worked: Q23_11_23_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_11_23_084

Page: cote 23, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:01 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=35
2026-12-02 09:23:42 UTC  CROP  P03 P03_c01.jpg scan_box=1332,131,1549,227 size=700x310
2026-12-02 09:23:42 UTC  CROP  P07 P07_c01.jpg scan_box=805,233,1364,344 size=700x139
2026-12-02 09:23:43 UTC  CROP  P08 P08_c01.jpg scan_box=400,346,617,423 size=700x248
2026-12-02 09:23:43 UTC  CROP  P09 P09_c01.jpg scan_box=818,330,1001,414 size=700x321
2026-12-02 09:23:44 UTC  CROP  P10 P10_c01.jpg scan_box=1146,323,1408,410 size=700x232
2026-12-02 09:23:44 UTC  CROP  P11 P11_c01.jpg scan_box=647,459,1241,612 size=700x180 on=G01
2026-12-02 09:23:45 UTC  CROP  P13 P13_c01.jpg scan_box=1130,839,1315,928 size=700x337
2026-12-02 09:23:45 UTC  CROP  P14 P14_c01.jpg scan_box=767,923,1095,1059 size=700x290
2026-12-02 09:23:45 UTC  CROP  P15 P15_c01.jpg scan_box=1167,933,1284,1016 size=700x497
2026-12-02 09:23:46 UTC  CROP  P16 P16_c01.jpg scan_box=1323,935,1483,1016 size=700x354
2026-12-02 09:23:46 UTC  CROP  P17 P17_c01.jpg scan_box=352,1100,511,1181 size=700x357
2026-12-02 09:23:47 UTC  CROP  P18 P18_c01.jpg scan_box=644,1053,1023,1173 size=700x222
2026-12-02 09:23:47 UTC  CROP  P19 P19_c01.jpg scan_box=495,1198,654,1271 size=700x321 on=G02
2026-12-02 09:23:47 UTC  CROP  P21 P21_c01.jpg scan_box=1383,1185,1492,1277 size=700x591 on=G02
2026-12-02 09:23:48 UTC  CROP  P22 P22_c01.jpg scan_box=1032,1294,1654,1441 size=700x165 on=G02
2026-12-02 09:23:48 UTC  CROP  P24 P24_c01.jpg scan_box=278,1442,487,1575 size=700x445 on=G02
2026-12-02 09:23:48 UTC  CROP  P25 P25_c01.jpg scan_box=422,1501,809,1585 size=700x152
2026-12-02 09:23:49 UTC  CROP  P27 P27_c01.jpg scan_box=811,1558,985,1622 size=700x257
2026-12-02 09:23:49 UTC  CROP  P28 P28_c01.jpg scan_box=1009,1551,1094,1615 size=700x527
2026-12-02 09:23:50 UTC  CROP  P30 P30_c01.jpg scan_box=755,1704,920,1774 size=700x297 on=G03
2026-12-02 09:23:50 UTC  CROP  P34 P34_c01.jpg scan_box=660,1892,1039,1974 size=700x151
2026-12-02 09:23:50 UTC  CROP  P37 P37_c01.jpg scan_box=66,1104,194,1683 size=155x700 on=M01
2026-12-02 09:23:51 UTC  CROP  P37 P37_c02.jpg scan_box=238,909,348,1275 size=210x700 on=M01
2026-12-02 09:25:10 UTC  CROP  X01 X01_c01.jpg scan_box=741,1204,947,1278 size=700x251 on=G02
2026-12-02 09:25:10 UTC  CROP  X02 X02_c01.jpg scan_box=771,1804,955,1868 size=700x243 on=G04
2026-12-02 09:25:10 UTC  CROP  X03 X03_c01.jpg scan_box=1487,2010,1621,2099 size=700x465 on=G04
2026-12-02 09:26:19 UTC  READINGS  places=23 letters=46 seen_sha256=13e80c6fc9db600553f2768e10ddf454d388b5e0958150997e0065964428074b
2026-12-02 09:28:20 UTC  CROP  P13 P13_c02.jpg scan_box=873,866,1415,941 size=700x97
2026-12-02 09:30:33 UTC  APPLY  places=23 changed=7 page_sha256=420ce4bd950b0d74745f57a3730ee53245eb9fc288388651cd0b24edbc8d8b5c answers_sha256=a5d0e7d9481a126409ce70b4b0a82c00f97bb9c0fb1c399b08d42135b99731b6 unknown_commands=1
2026-12-02 09:30:33 UTC  DONE  all conditions hold
2026-12-02 09:32:25 UTC  DONE  all conditions hold
2026-12-02 09:33:58 UTC  DONE  all conditions hold
```
