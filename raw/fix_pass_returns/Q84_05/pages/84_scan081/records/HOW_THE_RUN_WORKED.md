# How the run worked: Q84_05_84_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_05_84_081

Page: cote 84, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 13:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:10:43 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=16
2026-12-02 13:12:28 UTC  CROP  P01 P01_c01.jpg scan_box=497,489,871,598 size=700x204
2026-12-02 13:12:28 UTC  CROP  P01 P01_c02.jpg scan_box=1332,456,1677,644 size=700x381
2026-12-02 13:12:28 UTC  CROP  P02 P02_c01.jpg scan_box=840,648,998,775 size=700x563
2026-12-02 13:12:29 UTC  CROP  P03 P03_c01.jpg scan_box=1010,764,1406,848 size=700x148
2026-12-02 13:12:29 UTC  CROP  P04 P04_c01.jpg scan_box=637,878,742,938 size=700x400
2026-12-02 13:12:29 UTC  CROP  P06 P06_c01.jpg scan_box=612,1134,724,1195 size=700x381
2026-12-02 13:12:29 UTC  CROP  P09 P09_c01.jpg scan_box=647,1292,916,1390 size=700x255
2026-12-02 13:12:29 UTC  CROP  P09 P09_c02.jpg scan_box=1177,1288,1574,1377 size=700x157
2026-12-02 13:12:30 UTC  CROP  P10 P10_c01.jpg scan_box=868,1596,997,1751 size=583x700 on=G04
2026-12-02 13:12:30 UTC  CROP  P11 P11_c01.jpg scan_box=544,1795,836,1956 size=700x386
2026-12-02 13:12:30 UTC  CROP  P11 P11_c02.jpg scan_box=818,1852,1333,2067 size=700x292 on=G05
2026-12-02 13:12:30 UTC  CROP  P11 P11_c03.jpg scan_box=1283,1728,1662,1867 size=700x257 on=G05
2026-12-02 13:12:31 UTC  CROP  P12 P12_c01.jpg scan_box=223,1946,756,2022 size=700x100 on=G05
2026-12-02 13:12:31 UTC  CROP  P13 P13_c01.jpg scan_box=255,2018,377,2098 size=700x459 on=G05
2026-12-02 13:12:31 UTC  CROP  P14 P14_c01.jpg scan_box=576,2065,810,2158 size=700x278
2026-12-02 13:12:31 UTC  CROP  P15 P15_c01.jpg scan_box=562,2183,977,2284 size=700x170
2026-12-02 13:12:31 UTC  CROP  P16 P16_c01.jpg scan_box=505,2255,964,2352 size=700x148
2026-12-02 13:12:32 UTC  CROP  P17 P17_c01.jpg scan_box=1227,1441,1625,1749 size=700x542 on=G04
2026-12-02 13:12:32 UTC  CROP  X01 X01_c01.jpg scan_box=549,108,1224,213 size=700x109 on=page.jpg
2026-12-02 13:14:02 UTC  READINGS  places=14 letters=28 seen_sha256=ecdd60a8ebfd77a4ff4446e186c2c2f4e34978fa92b8fde832599a5b59e7f25e
2026-12-02 13:15:01 UTC  CROP  P10 P10_c02.jpg scan_box=552,1604,702,1699 size=700x443 on=G04
2026-12-02 13:15:01 UTC  CROP  X01 X01_c02.jpg scan_box=561,152,842,209 size=700x142 on=page.jpg
2026-12-02 13:15:02 UTC  CROP  X01 X01_c03.jpg scan_box=838,124,1220,209 size=700x156 on=page.jpg
2026-12-02 13:17:49 UTC  APPLY  places=14 changed=6 page_sha256=789df4c9e06b693027e81f3b46d88f346c0c77ab62b048ed29c7ab15cba2df1c answers_sha256=a78b4464d41d71db0a2bb190c76b5d323ee986ed68de32f5b52e9d126d1ac748 unknown_commands=0
2026-12-02 13:17:50 UTC  DONE  all conditions hold
2026-12-02 13:19:56 UTC  DONE  all conditions hold
```
